"""Replay the high-middle proof with independently rounded 128-bit corner products."""
from hashlib import file_digest,sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import json, os, shutil, subprocess, sys
from zipfile import ZipFile
from replay import ROOT, WORK, BASE, sha
from bind import require, DIGEST

CORNER=r"""
using WideProduct=__int128;
long long larger_than_i64=0;
I rounded_product(WideProduct u,bool high){
    WideProduct v=u/S+(high?(u%S>0):-(u%S<0));
    check(v>=-(WideProduct(1)<<63)&&v<(WideProduct(1)<<63));
    return I(v);
}
R operator*(R a,R b){
    WideProduct x=WideProduct(a.l)*b.l, y=WideProduct(a.l)*b.h;
    WideProduct z=WideProduct(a.h)*b.l, w=WideProduct(a.h)*b.h;
    WideProduct l=min(min(x,y),min(z,w)),h=max(max(x,y),max(z,w));
    if(l<-(WideProduct(1)<<63)||h>=(WideProduct(1)<<63))++larger_than_i64;
    return R(rounded_product(l,false),rounded_product(h,true));
}
"""
def mirror(temp):
    require(sha(BASE)==DIGEST,'archive')
    src='n7/six_sec_order/verify.cpp'
    common='n7/five_positions/fifth.cpp'
    with ZipFile(BASE) as z:
        for name in (src,common,'n7/six_front/verify.cpp'):
            p=Path(z.extract(name,temp))
            require(sha(p)==sha(ROOT/name),name)
    old=temp/common
    require(sha(old)=='3e5bc03408303b10ebba7cd4fa3e0489b9014e09e32a07ca46abafa8073e5372','mul anchor')
    part=old.with_name('product.inc')
    part.write_text(CORNER)
    # Preserve all code except the overloaded product, lines 19-22.
    draft=old.with_suffix('.wide')
    with draft.open('xb') as f:
        subprocess.run(['sed','-e','18r product.inc','-e','19,22d',old.name],
                       cwd=old.parent,stdout=f,check=True)
    draft.replace(old)
    return (temp/src).parent

def grid():
    S=1<<24
    weights=(2,4,3,3,2,1)
    lens=[S,S//4,S,S//4,S,S]
    for k in range(76):
        if k==34:require(lens==[S>>6,S>>7,S>>7,S>>7,S>>6,S>>5],'observed mesh')
        require(lens[4]>=2048 and min(lens)>=1024,'guard mesh')
        j=max(range(6),key=lambda i:lens[i]*weights[i])
        require(not lens[j]%2,'integer halving')
        lens[j]//=2
    return 76

def compiler():
    cmd=[os.environ.get('CXX','c++'),'-std=c++17','-O3','-ftrapv']
    if sys.platform=='darwin' and shutil.which('xcrun'):
        sdk=subprocess.check_output(['xcrun','--show-sdk-path'],text=True).strip()
        cmd+=['-isystem',sdk+'/usr/include/c++/v1']
    return cmd

def verify():
    require(grid()==76,'boxes')
    root=WORK/'full01/six_sec_order--run'
    rec=json.loads((root/'result.json').read_bytes())
    require(rec['command']=='sh n7/six_sec_order/run.sh' and rec['exit_code']==0
            and rec['source_sha256']==DIGEST and rec['log_sha256']==sha(root/'replay.log'),'original')
    with (root/'replay.log').open() as stream:
        marks=[s.strip() for s in stream if s.startswith('[PASS]')]
    require(marks==rec['evidence'] and marks[-1]=='[PASS] two strong successors, 47132353 nodes, depth 34',
            'traversal')
    with TemporaryDirectory() as tmp:
        tree=mirror(Path(tmp))
        source=subprocess.check_output(['sed','-n','3,91p','verify.cpp'],cwd=tree,text=True)
        source+=r"""
int main(){
    R unit(0,S),high(3*S/4,S);
    search({unit,high,unit,high,unit,unit});
    printf("%lld %lld %lld\n",n,deep,larger_than_i64);
}
"""
        exe=tree/'sec'
        proc=subprocess.run(compiler()+['-x','c++','-','-o',str(exe)],input=source,
                            cwd=tree,capture_output=True,text=True)
        if proc.returncode:
            raise ValueError(next((s for s in proc.stderr.splitlines() if 'error:' in s),'build'))
        print('[PASS] frozen high-middle inputs, root and all 76 grid depths, wide build',flush=True)
        proc=subprocess.run([exe],cwd=tree,capture_output=True,text=True)
        require(proc.returncode==0 and not proc.stderr,'traversal failure '+str(proc.returncode))
        result=tuple(map(int,proc.stdout.split()))
        require(result==(47132353,34,0),'wide replay '+str(result))
    print('[PASS] 47132353 nodes, depth 34, no corner product outside signed 64 bits')

if __name__=='__main__':
    try:verify()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,str(exc)[:192])
        raise SystemExit(1)
