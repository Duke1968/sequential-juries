"""Independent q=1 exchange audit. Compile point probes only, no certificate traversal."""
from fractions import Fraction as F
from itertools import permutations
from pathlib import Path
import os
import shutil
import subprocess
import sys
import tempfile

if not __debug__:
    raise RuntimeError("Run without -O")

S=1<<26
D=4096
half=F(1,2)
n7=Path(__file__).resolve().parents[1]


def exact(seq,M,axis=None):
    # Directly integrate and differentiate the two state likelihoods.
    # Positions are pairs (ability/M, derivative of ability/M).
    dM=F(1,2)/M if axis=="t" else F(0)
    def walk(A,B,U,V,i,votes):
        if votes==4: return A,U
        if i-votes==4: return B,V
        a,b=seq[i]
        h=M*a
        dh=dM*a+M*b
        cutoff=(B-A)/(h*(A+B))
        if abs(cutoff)>=1:
            if abs(cutoff)==1: assert axis is None
            return walk(A,B,U,V,i+1,votes+(cutoff<0))
        dc=(V-U-cutoff*(dh*(A+B)+h*(U+V)))/(h*(A+B))
        p=(1-cutoff)/2
        q=h*(1-cutoff**2)/4
        dp=-dc/2
        dq=dh*(1-cutoff**2)/4-h*cutoff*dc/2
        C,E=A*(p+q),B*(p-q)
        du=U*(p+q)+A*(dp+dq)
        dv=V*(p-q)+B*(dp-dq)
        a,s=walk(C,E,du,dv,i+1,votes+1)
        b,t=walk(A-C,B-E,U-du,V-dv,i+1,votes)
        return a+b,s+t
    rho,slope=walk(half,half,F(0),F(0),0,0)
    val=4*(rho-half)/M
    return val,(4*slope-val*dM)/M


def evaluate(p,M,perm,t,j=None):
    seq=[(F(1),0) if i==t else (p[i],int(j==i)) for i in perm]
    return exact(seq,M,"t" if j==t else j)


def category(w):
    if w[2]=="6" and w[-1]=="0" and w[0]>w[1]:return "q1down"
    if w[3]=="6":
        if w[0]=="0":return "q1four"
        if w[-1]=="0" and w[0]>w[1]:return "q1open"
    return "other"


words=["".join(w) for w in permutations("0123456") if "6" in w[2:4]
       and "0" not in w[1:4] and w[-1]<w[-2] and (w[3]!="6" or w[-1]<w[4])]
assert len(words)==400
groups={name:[w for w in words if category(w)==name] for name in ("q1four","q1open","q1down")}
assert list(map(len,groups.values()))==[40,60,60]
assert {w for w in words if category(w)=="other" and w[-1]=="0"}=={
    w for i,j,k,h,l in permutations("12345") if i<j for w in (i+j+k+"6"+h+l+"0",i+j+"6"+k+h+l+"0")}
print("[PASS] 400 admissible predecessor words, 40 + 60 + 60 cuts, 120 increasing openings ending in 0")


def rival(mode,p,n):
    if mode=="q1down":
        order=sorted(range(4),key=p.__getitem__)
        idx=n%4
        return tuple(order[:idx]+order[idx+1:]+[6,order[idx],4,5])
    four=mode=="q1four"
    a,b,c,d,e=sorted([1,2,4,5,6] if four else [0,1,2,4,5],key=p.__getitem__)
    u=0 if four else 6
    choices=[(c,d,e,3,b,a,u),(b,d,e,3,c,a,u),(b,c,e,3,d,a,u)]
    if not four:choices.append((c,d,e,3,a,b,u))
    if four and p[1]>p[2]:choices.append((0,2,1,3,4,5,6))
    return choices[n%len(choices)]


def profiles(mode):
    for n,w in enumerate(groups[mode]):
        M=F([7,3,5][n%3],8)
        ranks=[half if n%3 else F(1,8)]+[F(k,64) for k in (33,39,45,50,54)]+[F(1)]
        seq=tuple(ranks[int(i)] for i in w)
        p=seq[:2]+seq[3:]+(M*M,) if mode=="q1down" else seq[:3]+(M*M,)+seq[4:]
        yield p,M,n%7,False
    # Force a threshold strictly inside a one-grid-unit probe segment.
    for h in (1,3,5,7):
        M=F(h,8)
        t=M*M
        x=F(57,64) if mode!="q1four" else half
        y=F(53,64)
        u=x/2
        def K(u,h): return (h+u)/(2+t*u*(h-u))
        z=K(u,y)
        c,d,e=F(63,64),F(59,64),F(33,64) if mode=="q1four" else half
        if mode=="q1down":z=K(z,1)
        assert z>half and (z*D).denominator>1
        k=F(z*D//1,D)
        yield ((x,y,k,c,d,e,t) if mode=="q1down" else (x,y,k,t,c,d,e)),M,2,True


def grid(p,scale):
    a=[int(v*scale) for v in p]
    assert all(i==v*scale for i,v in zip(a,p))
    return a


def contained(x,l,h):
    assert l<=S*x<=h


def verify(mode,exe):
    rows=[]
    refs=[]
    third=mode=="q1down"
    four=mode=="q1four"
    t=6 if third else 3
    old=(0,1,6,2,3,4,5) if third else tuple(range(7))
    for n,(p,M,j,seam) in enumerate(profiles(mode)):
        perm=rival(mode,p,n)
        assert sorted(perm)==list(range(7))
        step=int(seam)
        if four:
            row=[int(p[1]<p[2]),j,step*(S//D),*grid(p,S),*perm]
        elif third:
            row=[j]
            for i,v in enumerate(grid(p,S)):row.extend([v,v+step*(S//D)*(j==i)])
            row.extend(perm[:3]+(perm[4],))
        else:
            row=[j,step,*grid(p,D),*perm[:6]]
        rows.append(" ".join(map(str,row))+"\n")
        v,dv=evaluate(p,M,old,t,j)
        w,dw=evaluate(p,M,perm,t,j)
        if seam:
            q=list(p)
            q[j]+=F(1,D)
            dv=(evaluate(q,M,old,t)[0]-v)*D
            dw=(evaluate(q,M,perm,t)[0]-w)*D
        refs.append((p,M,v,w,dv,dw))
    proc=subprocess.run([exe],input="".join(rows),text=True,capture_output=True,check=True)
    lines=proc.stdout.splitlines()
    assert len(lines)==len(refs)
    rises=0
    for ref,line in zip(refs,lines):
        p,M,v,w,dv,dw=ref
        a=list(map(int,line.split()))
        if four:
            contained(v,*a[:2])
            contained(w,*a[2:4])
            contained(dw-dv,*a[4:6])
            if a[6]:
                rises+=1
                assert evaluate(p,M,(6,1,2,3,4,5,0),3)[0]>v
            continue
        first=evaluate(p,M,(1,0,*old[2:]),t)[0]
        if third:
            floor,scale=a[:2]
            for k,exactval in enumerate((v,w,v,w,dv,dw)):
                contained(exactval,*a[2+2*k:4+2*k])
        else:
            assert a[0]==S
            contained(w-v,*a[1:3])
            contained(dw-dv,*a[3:5])
            scale,floor,swaps=a[5:]
            assert swaps==(floor>0)
        assert scale==1<<24
        assert floor<=scale*(first-v)/(2*(1-p[1]/p[0]))
    if four:assert rises
    print(f"[PASS] {mode} {len(lines)-4} rank gradients, 4 copy crossings"+(f", {rises} first-last improvements" if four else ", reversal secants"))


def witness():
    M=F(14,100)
    p=[F(i,100) for i in (48,51,52,100,99,97,53)]
    p[3]=M*M
    v=evaluate(p,M,tuple(range(7)),3)[0]
    b=evaluate(p,M,(6,1,2,3,4,5,0),3)[0]
    w=max(evaluate(p,M,rival("q1four",p,k),3)[0] for k in range(3))
    assert M*(v-b)/4>F(1,50000) and M*(w-v)/4>F(3,1000)
    print("[PASS] exact failure of unconditional first-last exchange and strict alternative")


witness()
with tempfile.TemporaryDirectory(prefix="one_weak_probes_") as work:
    compiler=[os.environ.get("CXX","c++"),"-std=c++17","-ftrapv","-O0"]
    if sys.platform=="darwin" and shutil.which("xcrun"):
        sdk=Path(subprocess.check_output(["xcrun","--show-sdk-path"],text=True).strip())
        compiler+=["-isystem",str(sdk/"usr/include/c++/v1")]
    for mode in groups:
        exe=Path(work)/mode
        source=n7/("q2open" if mode=="q1down" else mode)/"probe.cpp"
        subprocess.run([*compiler,str(source),"-o",str(exe)],check=True)
        verify(mode,exe)
