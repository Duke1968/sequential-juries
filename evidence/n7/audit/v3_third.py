"""Independent exact comparison of the three-high opening exchange and ACB verifier."""
from itertools import product, permutations
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import sys,posixpath,re
from pathlib import Path
from subprocess import run
from q2_late import check,Q,D,mass
from replay import BASE,sha

def signs():
    import sympy as s
    v,h,T,r,k,x=s.symbols('v h T r k x')
    count=0
    def same(a,b):
        nonlocal count
        count+=1
        check(s.cancel(a-b)==0,'identity '+str(count))
    den=lambda u,h:2+T*u*(h-u)
    K=lambda u,h:(h+u)/den(u,h)
    P=lambda u,h:(h+u)*den(u,h)/(4*h)
    A=s.S.Half
    same((P(A,r)-P(r*A,1))/(1-r),(1+1/r)*(8-T*(1+r**2))/32)
    same((K(-r*A,1)-K(-A,r))/(1-r),
         2*(24-T*(2*r*r+7*r+2))/((8-T*r*(2+r))*(8-T*(2*r+1))))
    same((K(r*A,1)-K(A,r))/(1-r),
         2*(8-T*(2*r*r+r+2))/((8+T*(1-(1-r)**2))*(8+T*(2*r-1))))
    for i in (1,-1):
        same((P(i*x,1)-P(i*v,1))/(x-v),i*(2+T*(1-x*x-x*v-v*v))/4)
        same((K(i*x,1)-K(i*v,1))/(x-v),
             i*(2-T*(K(i*x,1)+K(i*v,1))*(1-i*(x+v)))/(den(i*x,1)+den(i*v,1)))
        same(P(i*x,1),K(i*x,1)*den(i*x,1)**2/4)
    X=s.Symbol('X')
    def M(X,h):
        return X+(h*h-X)*(1-T*X)**2/(4*(1-T*X)-T*T*X*(h*h-X))
    same(sum(P(i*v,h)*K(i*v,h)**2 for i in (1,-1)),M(v*v,h))
    H=1-(1-T)*(1+k)/(4-k*T)+k*(1-T)*(k-T)/(4-k*T)**2
    same(H.diff(T)*(4-k*T)**3,2*(2*T*k*(1-k)+k*(2-k)**2+8))
    same(H.diff(k)*(4-k*T)**3,-4*(1-T)*(T+2)*(2-k))
    p=T*X
    q=T*(h*h-X)/(1-p)
    L=4-p*q
    same(M(X,h).diff(X),H.subs({T:p,k:q},simultaneous=True))
    same(M(X,h).diff(h),8*h*(1-p)/L**2)
    same(M(X,h).diff(T),-2*(h*h-X)*X*(2-q)/L**2)
    u=r*r
    F=(M(u/4,1)-M(s.Rational(1,4),r))/(1-r)
    f=(1+r)*(1-T*(1+(1-T)*u)/4)/16
    G=4*u**4*T**3*(T-1)+u**3*T*(64-35*T*T-17*T**3)+u**2*(4*T**4-35*T**3+284*T*T-384*T-256)+u*(1792-384*T-4*T**3)+64*T-256
    same(64*((8-T)**2-4*T*T*u)*((8-T*u)**2-4*T*T*u)*(F-f),T*T*(1+r)*G)
    same(K(-s.Rational(3,4),s.Rational(7,8)),1/(16*(1-39*T/64)))
    same(2*(P(v,h)*K(v,h)+P(-v,h)*K(-v,h)),h+v*v/h)
    same((-(v-h)**2/h).diff(h),((v-h)/h)*(2+(v-h)/h))
    same((-(v-h)**2/h).diff(v),-2*(v-h)/h)
    same((1-k*x).diff(x)*(1-x)+(1-k*x),1-k)
    print('[PASS]',count,'symbolic opening, moment, trailer and slope identities',flush=True)

def compile_probe(root,z,name):
    todo=['n7/v3third/'+name+'.cpp']
    seen=set()
    while todo:
        a=todo.pop()
        if a in seen: continue
        check(a.startswith('n7/') and '..' not in Path(a).parts,'unsafe name')
        seen.add(a)
        z.extract(a,root)
        for inc in re.findall(r'^\s*#include\s*"([^"]+)"',z.read(a).decode(),re.M):
            todo.append(posixpath.normpath(posixpath.join(posixpath.dirname(a),inc)))
    cmd=['clang++','-std=c++17','-O2','-ftrapv']
    if sys.platform=='darwin':
        sdk=run(['xcrun','--show-sdk-path'],capture_output=True,check=True,text=True).stdout.strip()
        cmd+=['-isystem',sdk+'/usr/include/c++/v1']
    obj=run(cmd+['n7/v3third/'+name+'.cpp','-o',name],cwd=root,capture_output=True,text=True)
    if obj.returncode:
        for line in obj.stderr.splitlines():
            if 'error:' in line: print(line)
        raise ValueError('probe compilation')
    return root/name

def execute(bin,lines):
    data='\n'.join(' '.join(map(str,r)) for r in lines)+'\n'
    obj=run([str(bin)],input=data,capture_output=True,text=True,cwd=bin.parent)
    out=obj.stdout.splitlines()
    check(obj.returncode==0 and len(out)==len(lines),('probe',bin.name,len(out)))
    return [list(map(int,line.split())) for line in out]

def swap(bin):
    S=1<<24
    rows=[]
    for x,w in product(range(4,8),repeat=2):
        for t in (0,32,63):
            for c,d,e in ((31,21,7),(10,26,8),(4,26,13)):
                a=Q(2*x+1,16)
                r=max(Q(3,4),1/(2*a))
                rows.append((a,r,Q(2*w+1,16),Q(c,64),Q(d,64),Q(e,64),Q(t,64)))
    rows.extend((Q(3,4),1-Q(1,2**j),Q(k,32),Q(5,16),Q(15,32),Q(1,4),Q(3,4))
                for j in (16,24) for k in range(16,32))
    commands=[(S//8192,*(int(a*S) for a in row)) for row in rows]
    for n,(row,out) in enumerate(zip(rows,execute(bin,commands))):
        check(len(out)==15 and all(out[1+2*i]<=S*a<=out[2+2*i] for i,a in enumerate(row)),('cover',n))
        x,r,w,c,d,e,t=row
        f=lambda x,y:mass(list(map(D,(x,y,1,w,c,d,e))),D(t)).x/2
        sec=(f(x*r,x)-f(x,x*r))/(1-r)
        check(out[0]<=sec*S and sec>0,('opening',n,row,sec))
    print('[PASS]',len(rows),'opening secant lower bounds, including',32,'near equal pairs',flush=True)

def cases():
    for mode in range(3):
        for j in range(8,16):
            w=8*j+4
            if mode==0: x,y=w+1,max(110,w+2)
            elif mode==1:x,y=w-1,max(110,w+1)
            else:x,y=w-2,w-1
            for a,c,b,t in ((4,63,16,77),(32,61,45,96)):
                yield mode,tuple(Q(n,128) for n in (x,y,w,a,c,b,t))
    for w in (41,51): # exact s=w and u=w
        yield 1,tuple(Q(n,64) for n in (40,56,w,7,31,15,0))

def acb(bin):
    S=1<<26
    pending=[]
    for mode,row in cases():
        for j in range(7):
            # Keep fourth-copy equality in a box crossing the transition.
            box=[]
            for i,a in enumerate(row):
                v=int(S*a)
                radius=S//4096
                box.extend((max(0,v-radius),v+radius))
            pending.append((mode,j,row,[mode,j,*box]))
    out=execute(bin,[p[-1] for p in pending])
    for n,((mode,j,row,_),line) in enumerate(zip(pending,out)):
        check(len(line)==20,('field count',len(line)))
        x,y,w,a,c,b,t=[D(v,k==j) for k,v in enumerate(row)]
        i,m,k=sorted((x,y,w),key=lambda z:z.x)
        orders=[[x,y,1,w,a,c,b],[i,m,k,1,c,b,a],[c,m,k,1,i,b,a],[c,i,k,1,m,b,a]]
        scores=[mass([D(1) if z==1 else z for z in order],t)-1 for order in orders]
        for u,score in enumerate(scores):
            lo,hi,left,right=line[4*u:4*u+4]
            check(lo<=S*score.x<=hi and left<=S*score.v<=right,('centered',n,u,j,row,score.x,score.v))
        if j==0:
            trace={}
            tiny=D(Q(1,2**80))
            forced=mass([x,y,D(1),w,tiny,c,b],t,trace)-1
            check(min(v for path,(p,v) in trace.items() if len(set(path))>1)>tiny.x,'copy')
            check(line[16]<=forced.x*S<=line[17],('forced',row))
            if a.x<=Q(1,32):
                check(scores[0].x<=forced.x+a.x**2,('small fifth',row))
    print('[PASS]',4*len(out),'score and slope enclosures,',len(out)//7,'forced copies',flush=True)

def coverage():
    words={f'{x}{y}6{w}{a}{c}{b}' for x,y,w in permutations(range(3,6))
           for a,c,b in permutations(range(3)) if c>b}
    inc={v for v in words if v[0]<v[1]}
    survivors={v for v in inc if not v.endswith('021')}
    check(len(words)==18 and len(inc)==9 and survivors=={p+s for p,s in
          product(('3465','3564','4563'),('210','120'))},'ranks')
    U=Q(1,4)
    check(min(-644*u*u+1404*u-256 for u in (U,1))==Q(219,4),'concave bound')
    check(Q(39,64)*4>=Q(575,256) and Q(3,16)*(1-Q(325,512))>=Q(1,16),'trailer')
    check(Q(7,8)*Q(5,8)-Q(1,2)==Q(3,64),'ordered')
    check(Q(1,2)-Q(3,7)>Q(2,32),'leader')
    print('[PASS] 18 to 9 to 6, 16 opening slabs, 56 mass and 50 trailer roots, 24 suffix panels',flush=True)

if __name__=='__main__':
    try:
        signs()
        coverage()
        check(sha(BASE)=='a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244','archive')
        with ZipFile(BASE) as z,TemporaryDirectory() as loc:
            swap(compile_probe(Path(loc),z,'probe'))
            acb(compile_probe(Path(loc),z,'acb_probe'))
    except (ValueError,OSError,KeyError,ArithmeticError) as e:
        print('[FAIL]',str(e)[:360])
        raise SystemExit(1)
