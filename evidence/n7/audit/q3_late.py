"""Independent q=3 strongest-third audit. Exact algebra, domains and C++ point probes."""
from fractions import Fraction as F
from itertools import permutations,product
from pathlib import Path
import os
import shutil
import subprocess
import sys
import tempfile
from sympy import symbols,cancel,diff


if not __debug__:raise RuntimeError("Run without -O")
n7=Path(__file__).resolve().parents[1]
S=1<<26
half=F(1,2)


def eq(a,b):assert cancel(a-b)==0
def H(X,h,t):return X+(h*h-X)*(1-t*X)**2/((2-t*X)**2-t*t*X*h*h)
def K(u,h,t):return (h+u)/(2+t*u*(h-u))
def mag(y,t):return (12-4*t*y*y+t*t*y**4)/16


x,y,z,w,q,V,X,h,u,t,E,A,B,c,k=symbols("x y z w q V X h u t E A B c k")
eq(diff(H(X,h,t),X).subs(X,0),mag(h,t))
eq((2-u)**2-t*u*h*h-(1-u)*(4-u),u*(1-t*h*h))
eq((1+3*X-3*u*(1-X)/4)/4-(X+(1-X)*(1-u)/(4-u)),3*u*u*(1-X)/(16*(4-u)))
eq((1-u/2)/4-4*(1-u)/(4-u)**2,u*u*(10-u)/(8*(4-u)**2))
L=4*(1-t*X)**3/(((2-t*X)**2-t*t*X)*((2-t*X)**2-t*t*X*w*w))
eq((1+H(X,w,t)-w-H(X,1,t)/w)/(1-w),1-H(X,1,t)/w-(1+w)*L)
J=t*(3*(1-V)/4+w*(1+w)/2)
ell=(3-w-(1+(3-J)*E)/w)/4
eq(1-(1+3*E-3*t*E*(1-V)/4)/(4*w)-(1+w)*(1-t*E/2)/4,ell)
eq(4*diff(ell,w),(1+(3-3*t*(1-V)/4)*E)/w**2-1+t*E/2)
k1=t*(h*h-X)/(1-t*X)
eq(H(X,h,t),(3*X+h*h-t*X*(h*h-X)*(1-t*(h*h-X)/(4-t*X*k1)))/4)
eq(diff(H(X,h,t),t),X*(h*h-X)*(-4+2*k1)/(4-k1*t*X)**2)
old=(w*w+(4+3*y*y+9*q*q)/16-t*A/4-c)/(4*w)
f=(1-w)*(12*w-4-4*w*w-9*q*q)
for s,b,pos in ((y,w,0),(w,y,y*y-w*w)):
    fresh=(1+(4*b*b+3*s*s+9*q*q)/16-t*B/4)/4
    eq(64*w*(fresh-old),f-3*(1-w)*y*y+w*pos+4*t*(A-w*B)+16*c)
eq(diff(f,w,2),24*w-32)
sumK=K(u,1,t)+K(-u,1,t)
eq(1-1/sumK,t*t*u*u*(1-u*u)/(4*(1-t*u*u)))
assert F(64,63)-F(37,64)<F(29,64)
assert (1-F(8,29))*(2-F(5,16))/4==F(567,1856)>F(3,10)
assert F(3,400)-F(7,960)==F(1,4800)
assert (F(7,8)-F(13,16))/2==F(1,32)
assert (1-F(7,8))/2==F(1,16)
print("[PASS] moment, frozen leading bounds, both insertion orders, copy margins and strict 1/4800 compensation")


pool=set()
sixth=set()
fifth=set()
for word in permutations("0123456"):
    x,y,z,w,c,d,e=word
    if d<e:continue
    if z=="6" and min(y,w)>="3":
        if d>="3":
            assert max(x,c,e)<"3"
            sixth.add(word)
            continue
        if x<"3":
            assert c>="3"
            fifth.add(word)
        pool.add(word)
    if w=="6" and z>="3" and max(x,y)>="3" and c>e:
        if max(c,d)>="3" or x<y:pool.add(word)
assert len(pool)==114 and sum(w[2]=="6" for w in pool)==36
assert len(sixth)==36 and len(fifth)==18 and sixth.isdisjoint(pool)
assert all(w[0]>="3" and max(w[-3:])<"3" for w in pool-fifth if w[2]=="6")
print("[PASS] 114 intermediate representatives, 36 late-sixth and 18 late-fifth eliminations")


def posterior(seq,a=half,b=half,yes=0,stop=7):
    k=7-len(seq)
    if not a+b:return F(0)
    if yes==4:return a
    if k-yes==4:return b
    if k==stop:return max(a,b)
    h=seq[0]
    cut=min(F(1),max(F(-1),(b-a)/(h*(a+b))))
    p=(1-cut)/2
    q=h*(1-cut*cut)/4
    u,v=a*(p+q),b*(p-q)
    return posterior(seq[1:],u,v,yes+1,stop)+posterior(seq[1:],a-u,b-v,yes,stop)


def val(seq,M,stop=7):
    return 4*(posterior(tuple(M*r for r in seq),stop=stop)-half)/M


def probe(exe,rows,scale):
    out=[]
    for row in rows:
        assert all(int(x*scale)==x*scale for x in row)
        out.append(" ".join(str(int(x*scale)) for x in row)+"\n")
    result=subprocess.run([exe],input="".join(out),text=True,capture_output=True,check=True)
    lines=result.stdout.splitlines()
    assert len(lines)==len(rows)
    return [list(map(int,line.split())) for line in lines]


def late(exe):
    profiles=[]
    for i in range(16):
        # Upper d slab is indexed by low bit 0.
        x,y,w,d=[F(v,64) for v in (24 if i&8 else 9,57 if i&2 else 41,
                                  60 if i&4 else 54,42 if i&1 else 53)]
        for M in (F(1,16),F(15,16)):
            profiles.append((x,y,w,M,F(9,64),d,F(5,16)))
    profiles.extend((F(1,512),F(63,64),w,F(15,16),F(1,64),F(61,64),F(1,4))
                    for w in [F(13,16),F(7,8),F(31,32),F(1023,1024)])
    rows=[(x,y,w,M*M,c,d,e) for x,y,w,M,c,d,e in profiles]
    close=0
    for (x,y,w,M,c,d,e),res in zip(profiles,probe(exe,rows,S)):
        A=(x,y,1,w,c,d,e)
        B=(x,y,w,1,c,d,e)
        D=(d,y,w,1,c,x,e)
        if w>=F(7,8):
            for seq in (A,B,D):
                a,b=(val((*seq[:4],j,*seq[5:]),M) for j in (F(1,512),F(1,64)))
                assert a==b
        l,m,passed,*rest=res
        heads=[val(seq,M,4) for seq in (A,B,D)]
        vals=[val(seq,M) for seq in (A,B,D)]+[val(D,M,5)]
        gains=[s-h for s,h in zip(vals,heads+[heads[-1]])]
        for i,G in enumerate(gains):
            assert rest[2*i]<=G*S<=rest[2*i+1]
        assert l*(1-w)<=S*(heads[1]-heads[0])
        assert m*(d*d-x*x)<=S*(heads[2]-heads[1])
        assert rest[-1]<=l+S*(gains[1]-gains[0])/(1-w)
        if passed: assert max(vals[1:3])>vals[0]
        if rest[-1]>0:close+=1
    print(f"[PASS] {len(rows)} leading bounds, {4*len(rows)} continuations, tiny c and {close} positive derivative tests")


def low(exe):
    profiles=[(half,y,w,F(31,32),F(13,32),e,M)
              for y,w,e,M in product([F(17,32),F(29,32)],
                                       [F(17,32),F(3,4),F(13,16)],
                                       [F(1,64),F(13,32)],[F(3,16),F(15,16)])]
    results=probe(exe,[(*v[:6],v[6]**2) for v in profiles],S)
    direct=insert=0
    for (x,y,w,c,d,e,M),(u,v) in zip(profiles,results):
        a=val((x,y,1,w,c,d,e),M)
        if u:
            ranks=sorted([x,y,1,w,c,d,e])
            assert max(val(tuple(ranks[int(j)] for j in word),M) for word in
                       ("3456210","2456310","2356410","3465210"))>a
            direct+=1
        if v:
            assert val((x,min(y,w),max(y,w),1,c,d,e),M)>a
            insert+=1
    assert direct and insert
    print(f"[PASS] lower range, {direct} direct and {insert} sorted-prefix tests")


def high(exe):
    scale=1<<24
    cases=[]
    for m in [0,2]:
        for a in [F(0),F(29,64) if not m else F(37,64),half if not m else F(5,8)]:
            for w,M in product([F(13,16),F(7,8),F(999,1024)],[F(1,16),F(15,16)]):
                cases.append((m,a,w,F(29,32),half,M))
    results=probe(exe,[(F(m,scale),a,w,c,d,M*M) for m,a,w,c,d,M in cases],scale)
    for (m,a,w,c,d,M),(s,) in zip(cases,results):
        for e in [F(1,256),d]:
            def V(h,H):
                return posterior(tuple(M*r for r in (h,H,c,d,e)),(1+M*a)/2,(1-M*a)/2,1+m//2)
            delta=4*(V(w,1)-V(1,w))/(M*(1-w))
            assert s<=scale*delta
            floor=(0 if a<=F(37,64) else F(-1,96)) if m else (F(1,40) if a<=F(29,64) else 0)
            assert delta>floor
    print(f"[PASS] {2*len(cases)} high exact conditional secants on both leads and all cuts")


with tempfile.TemporaryDirectory(prefix="late_q3_probes_") as work:
    compiler=[os.environ.get("CXX","c++"),"-std=c++17","-ftrapv","-O0"]
    if sys.platform=="darwin" and shutil.which("xcrun"):
        sdk=Path(subprocess.check_output(["xcrun","--show-sdk-path"],text=True).strip())
        compiler+=["-isystem",str(sdk/"usr/include/c++/v1")]
    for method in (late,low,high):
        exe=Path(work)/method.__name__
        source=n7/("late_high" if method==late else "third_high5")/"probe.cpp"
        args=["-DCHECK_LOW"] if method==low else []
        subprocess.run([*compiler,*args,str(source),"-o",str(exe)],check=True)
        method(exe)
