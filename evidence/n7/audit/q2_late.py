"""High voter sixth. Exact signed mass derivatives, sorting threshold and coverage."""
from fractions import Fraction as Q
from itertools import permutations,product
from subprocess import run
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import sys
from replay import BASE,sha

S=1<<26
def check(x,tag):
    if not x: raise ValueError(tag)

class D:
    def __init__(self,x,v=0):
        self.x,self.v=Q(x),Q(v)
    def __neg__(self): return D(-self.x,-self.v)
    def __add__(self,z):
        if not isinstance(z,D): z=D(z)
        return D(self.x+z.x,self.v+z.v)
    __radd__=__add__
    def __sub__(self,z): return self+-z
    def __rsub__(self,z): return z+-self
    def __mul__(self,z):
        if not isinstance(z,D): z=D(z)
        return D(self.x*z.x,self.v*z.x+self.x*z.v)
    __rmul__=__mul__
    def __truediv__(self,z):
        if not isinstance(z,D): z=D(z)
        return D(self.x/z.x,(self.v*z.x-self.x*z.v)/(z.x*z.x))

def mass(seq,t,trace=None):
    # Joint mass and signed difference divided by M. First ballot fixed by reflection.
    rows=[(D(1),seq[0]/2,'+')]
    for k,h in enumerate(seq[1:],1):
        nxt=[]
        for p,m,path in rows:
            if max(path.count('+'),path.count('-'))>=4:
                nxt.append((p,m,path))
                continue
            u=-m/(p*h)
            if abs(u.x)>=1:
                nxt.append((p,m,path+('+' if m.x>0 else '-')))
            else:
                a=(1-u)/2
                b=h*(1-u*u)/4
                P=p*a+t*m*b
                B=m*a+p*b
                check(P.x>0 and p.x>P.x and B.x>0 and B.x>m.x,'sign')
                nxt.extend(((P,B,path+'+'),(p-P,m-B,path+'-')))
        rows=nxt
        if trace is not None and k==3:
            trace.update({path:(p.x,abs(m.x/p.x)) for p,m,path in rows})
    prob=sum(p for p,m,path in rows)
    check(prob.x==1 and prob.v==0,'mass')
    return 2*sum(m if m.x>0 else -m for p,m,path in rows)

def gap(row,j,side):
    x,y,z,t,w,h=[D(v,i==j) for i,v in enumerate(row)]
    old=mass([x,y,z,D(1),w,h,w],t)
    new=mass([z,x,y,D(1),h,w] if side else [x,z,y,D(1),h,w],t)
    return old.x-1,new.x-1,new.v-old.v

def direct(folder):
    # Compile the frozen data adapter against the original closure.
    cmd=['clang++','-std=c++17','-O2','-ftrapv']
    if sys.platform=='darwin':
        sdk=run(['xcrun','--show-sdk-path'],capture_output=True,check=True,text=True).stdout.strip()
        cmd+=['-isystem',sdk+'/usr/include/c++/v1']
    obj=run(cmd+['n7/q2late/probe.cpp','-o','probe'],cwd=folder,capture_output=True,text=True)
    if obj.returncode:
        for line in obj.stderr.splitlines():
            if 'error:' in line: print(line)
        raise ValueError('probe compilation')
    tasks=[]
    # Both sides of x=z, a third-copy switch at t=0 and a case of strict copying.
    for x,y,z,w,h in [(34,54,42,24,40),(49,55,44,29,56),(36,60,36,25,55),
                      (56,62,34,32,33),(48,56,40,29,46),(50,58,50,30,60)]:
        for side in (0,1):
            if (side==0 and x>z) or (side==1 and x<z): continue
            for t in (0,27,63):
                row=tuple(Q(k,64) for k in (x,y,z,t,w,h))
                for j in range(6):
                    tasks.append((side,j,row,gap(row,j,side)))
    msg=''.join(' '.join(map(str,(side,j,S//2048,*(int(u*S) for u in row))))+'\n'
                for side,j,row,_ in tasks)
    result=run([str(folder/'probe')],input=msg,cwd=folder,capture_output=True,text=True)
    out=result.stdout.splitlines()
    check(result.returncode==0 and len(tasks)==len(out),'probe output')
    for line,(side,j,row,truth) in zip(out,tasks):
        values=list(map(int,line.split()))
        check(len(values)==6,'probe field count')
        for k,v in enumerate(truth):
            check(values[2*k]<=S*v<=values[2*k+1],('enclosure',side,j,k,row,v))
    print('[PASS]',len(tasks),'score pairs and weighted derivative boxes')

def paths():
    words={f'{x}{y}{z}61{h}0' for x,y,z,h in permutations(range(2,6)) if x<y}
    check(len(words)==12 and '3456120' in words,'rank list')
    hist=near=0
    for x,y,z,h,t in product((34,41,54),(42,56,61),(33,40,48,59),(35,60),(0,23,63,64)):
        if x>=y: continue
        x,y,z,h,t=[Q(k,64) for k in (x,y,z,h,t)]
        A=[D(i) for i in (x,y,z,1)]
        K=lambda v,c:(v+c)/(2+t*v*(c-v))
        r=K(-K(K(-x/2,y),z),1)
        trace={}
        mass(A,D(t),trace)
        ties=[u for path,(p,u) in trace.items() if path.count('+')==2]
        check(min(ties)==r and r>=Q(1,8),'minimum tied magnitude')
        hist+=1
        if y-z<=Q(1,8):
            (p,a),(q,b),(s,c),(u,d)=[trace[k] for k in ('+++-','+--+','+-+-','++-+')]
            check(Q(1,16)<=a/h<b/h<=c/h<=d/h<=1 and b==r and p>=q>=s,'near cells')
            near+=1
    roots=[(j,k) for j in range(2,16) for k in range(16)]
    kept=sum(j*j*k<=16**3//4 for j,k in roots)
    check(len(roots)==224 and 0<kept<224,'root cover')
    observed=set()
    for side,j in product((0,1),range(8,16)):
        observed.add((side,Q(j,16),Q(j+1,16)))
    check(len(observed)==16 and all((i,Q(1,2)+Q(j,16),Q(1,2)+Q(j+1,16)) in observed
                                  for i,j in product((0,1),range(8))),'far roots')
    print('[PASS] 12 ranks,',hist,'minimum ties,',near,'mass orders, 224 + 16 roots')

def exception():
    x,y,z,h,w,c,e=[D(Q(a,10000)) for a in (5015,9945,5596,10000,4995,5001,4842)]
    M=Q(9974,10000)
    score=lambda q:M*mass(q,D(M*M)).x/4
    A=score([x,y,z,h,w,c,e])
    ordinary=score([x,y,z,h,c,w,e])
    rival=score([x,z,y,h,c,w,e])
    check(A-ordinary>Q(13,10**9) and rival-A>Q(69,10000),'exact obstruction')
    print('[PASS] sorting obstruction and strict prefix advantage')

def probe_source(folder):
    import re,posixpath
    check(sha(BASE)=='a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244','baseline')
    with ZipFile(BASE) as z:
        todo=['n7/q2late/probe.cpp']
        seen=set()
        while todo:
            name=todo.pop()
            if name in seen: continue
            check(name.startswith('n7/') and '..' not in Path(name).parts,'archive path')
            seen.add(name)
            z.extract(name,folder)
            for inc in re.findall(r'^\s*#include\s*"([^"]+)"',z.read(name).decode(),re.M):
                todo.append(posixpath.normpath(posixpath.join(posixpath.dirname(name),inc)))
    direct(folder)

if __name__=='__main__':
    try:
        paths()
        exception()
        with TemporaryDirectory() as loc:
            probe_source(Path(loc))
    except (ValueError,ArithmeticError,KeyError,OSError) as e:
        print('[FAIL]',str(e)[:230])
        raise SystemExit(1)
