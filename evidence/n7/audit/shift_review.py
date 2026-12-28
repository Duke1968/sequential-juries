"""Source-level screen of shift expressions, builtins and fixed-width unsigned declarations."""
from collections import Counter
import csv,re,subprocess
from bind import require,DIGEST
from replay import sha,extract,BASE
from pathlib import Path

HERE=Path(__file__).resolve().parent
SPOTS={'late_close/verify':[117],'late_dp/verify':[138],'late_lower/fifth':[28],
       'q2sixhigh/verify':[29],'q3mid/verify':[10],'r4last/sorting':[122],
       'six_all/verify':[15],'six_late/fifth':[177,178,179,188,189],
       'u3weak/high':[12],'u3weak/verify':[90],'u7xy/verify':[52],'v3late/verify':[103]}
CONTINUE={('n7/q2promote/probe.cpp',31),('n7/t4zc/probe.cpp',23),('n7/t4zc/probe.cpp',24)}
def check():
    require(sha(BASE)==DIGEST,'archive')
    with (HERE/'cpp_scope.tsv').open(newline='') as f:
        names={r['source']:r['sha256'] for r in csv.DictReader(f,delimiter='\t') if r['preprocessed_by']}
    require(len(names)==357,'scheduled C++ footprint')
    pattern=r'<<|>>|__builtin_|\bunsigned\b|\buint[0-9]+_t\b'
    with extract(BASE) as root:
        require(all(sha(root/src)==h for src,h in names.items()),'archive membership')
        result=subprocess.run(['rg','--no-config','-Hn','--no-heading','--color','never',
            pattern,*names],cwd=root,capture_output=True,text=True)
        require(result.returncode==0 and not result.stderr,'source scan')
    spots={(f'n7/{k}.cpp',n) for k,nn in SPOTS.items() for n in nn}
    fixed=Counter()
    streams=0
    seen=set()
    for line in result.stdout.splitlines():
        file,n,s=line.split(':',2)
        loc=(file,int(n))
        s=s.split('//')[0]
        if not re.search(pattern,s):continue
        s=re.sub(r'"(?:[^"\\]|\\.)*"|\'(?:[^\'\\]|\\.)*\'','_Q',s)
        s=''.join(s.split())
        require(not re.search(r'unsigned|uint[0-9]+_t',s),'unsigned declaration '+str(loc))
        if loc in spots:
            seen.add(loc)
            continue
        matches=re.findall(r'(1LL|I\(1\)|Z\(1\))<<(\d+)',s)
        if matches:
            require(len(matches)==1 and s.count('<<')==1 and '>>' not in s,'constant')
            t,d=matches[0]
            require(int(d)<=58 and (t=='1LL' or int(d)<=26),'constant range')
            fixed[int(d)]+=1
            continue
        require('__builtin_' not in s and (loc in CONTINUE or
                re.search('cin>>|cout<<|cerr<<',s)),str(loc))
        streams+=1
    require((sum(fixed.values()),streams,seen)==(59,128,spots),'operator coverage')
    require(all(32<<r<=512 for r in range(5)),'grid')
    require(all(0<(1<<24)>>(d+9) for d in range(7)),'steps')
    require(all((i>>2) in range(3) for i in range(12)),'roles')
    print('[PASS] 357 scheduled C++ inputs, 59 literal shifts, 128 I/O lines, 16 reviewed sites')
if __name__=='__main__':
    try:check()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,str(exc)[:145])
        raise SystemExit(1)
