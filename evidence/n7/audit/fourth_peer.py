"""Independent exact check of six_inc/high.cpp's sqrt and cumulative tests."""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
from tempfile import TemporaryDirectory
import os
import shutil
import subprocess
import sympy as sp

S = 1<<24
SRC = Path(__file__).resolve().parents[1]/'six_inc'


def check(ok,label):
    if not ok:
        raise ValueError(label)


def square_root():
    u,t = sp.symbols('u t')
    D = 2-t*u*(1+u)
    E = (1+u)*(1-t*u)
    H = 2-t*(1+2*u-u**2)
    J = 2+t*(1-3*u**2)
    v = (1-u)/D
    p = (1-u)*D/4
    check(sp.cancel(-v.diff(u)-H/D**2)==0 and sp.cancel(-p.diff(u)-J/4)==0,'derivatives')
    X = J/4-p*H/(D**2*(1-v))
    poly = 32*(1-u)*E*D**3-20*(1-u)**2*E*H**2-5*D*(J*E-(1-u)*H)**2
    gap = 1-5*(H**2*p/(2*D**4) + X**2*(1-v)/(8*p))
    check(sp.cancel(gap*32*(1-u)*E*D**3-poly)==0,'clearing')
    P = sp.Poly(poly,u,t)
    check(P.degree_list()==(10,5),'degrees')
    # u=3x/(4+4x), t=y/(1+y), homogenize by 4^10(1+x)^10(1+y)^5.
    net = [sum(c*3**i*4**(10-i)*comb(10-i,k-i)*comb(5-j,l-j)
               for (i,j),c in P.terms() if i<=k and j<=l)
           for k in range(11) for l in range(6)]
    check(len(net)==66 and min(net)==65641,'homogeneous coefficients')


# No shared source edits. Obtain the accepted curvature cells before prefix
# averaging. Keep the production integer acceptance decisions for comparison.
WRAP = r"""
struct Record {
    Window low,original;
    I L[768],H[768],d;
    int n=0;
    void sample(int i,I lo,I hi,int m,I dmin){
        check(i==n+1 && i<=3*m && m<=256);
        L[n]=lo;H[n]=hi;d=dmin;n++;
        original.sample(i,lo,hi,m,dmin);
    }
    bool checklo(R t){low=original;return original.checklo(t);}
    bool checkhi(R t){
        if(!original.checkhi(t))return false;
        printf("%lld ",d);
        for(auto a:{low,original})printf("%lld %lld %lld %lld ",a.phi,a.h,a.psi,a.j);
        for(int i=0;i<n;i++)printf("%lld %lld ",L[i],H[i]);
        return true;
    }
};
#define Window Record
"""
DRIVER = r"""
int main(){
   Cub box;int m;
   while(scanf("%d",&m)==1){
      for(auto& v:box)check(scanf("%lld%lld",&v.l,&v.h)==2);
      bool done=accept(box,m);
      printf("%d\n",int(done));
   }
}
"""


def compile_cells(exe):
    def extract(slices):
        return subprocess.check_output(['sed','-n',slices,'high.cpp'],cwd=SRC,text=True)
    text = extract('2,6p;19,92p')+WRAP+extract('93,110p')+DRIVER
    cmd = [os.environ.get('CXX','c++'),'-std=c++17','-O2','-ftrapv','-I.']
    if shutil.which('xcrun'):
        sdk = subprocess.check_output(['xcrun','--show-sdk-path'],text=True).strip()
        cmd += ['-isystem',sdk+'/usr/include/c++/v1']
    proc = subprocess.run(cmd+['-x','c++','-','-o',exe],input=text,text=True,
                          cwd=SRC,capture_output=True)
    if proc.returncode:
        for line in proc.stderr.splitlines():
            if 'error:' in line:
                print(line)
        raise RuntimeError('compile')


def exact_slack(t,d,m,L,H,high,stats):
    # Reconstruct minima and maxima independently with exact means. For a cell
    # straddling the d/24 cut, enlarge the partial segment to the whole cell.
    n = (3 if high else 2)*m
    h,j = Q(min(L[:n]),S), Q(max(0,max(H[:n])),S)
    phi,psi = Q(10),Q(0)
    lo = hi = 0
    for i in range(n):
        if 6*(i+1)*S>=m*d:
            if i:
                psi = max(psi,Q(hi,i*S))
            psi = max(psi,Q(hi+H[i],(i+1)*S))
        lo += L[i]
        hi += H[i]
        phi = min(phi,Q(lo,(i+1)*S))
    check(0<phi and h<=phi and 0<=psi<=j,'slope signs')
    # Check the actual continuous domain from d_lower/24 in units of cells.
    cut = Q(m*d,6*S)
    k = cut//1
    at_cut = (sum(H[:k])+(cut-k)*H[k])/(S*cut) if cut else Q(H[0],S)
    check(at_cut<=psi,'clipped prefix')
    # Confirm the conservative rounding of all four observed statistics.
    check(stats==[phi*S//1,h*S,-((-psi*S)//1),j*S],'window rounding')
    phi,h,psi,j = (Q(v,S) for v in stats)
    mu = (15*psi+j)/16
    beta = lambda k:(12-4*k+k*k)/16
    if not high:
        return Q(12,5)*(phi*beta(t/4)-(phi-h)/4)-max(mu,mu*(3+t/4)/4+(j-mu)/4)
    slacks = []
    for T in (Q(0),t):
        f = Q(12,5)+29*T/50
        A = f*phi-mu
        B = f*(phi-h)+j-mu
        check(A>0 and B>=0,'convex quadratic')
        # Evaluate the quadratic directly in k, including both endpoints.
        for k in (Q(0),t,2-B/A):
            if 0<=k<=t:
                slacks.append(A*beta(k)-B*(2-k)/8-13*mu*T/80-Q(21,100))
    return min(slacks)


def verify():
    square_root()
    layer = [((0,S),(S//2,S),(0,3*S//4))]
    dep = nodes = empty = samples = used = largest = 0
    minima = [Q(10),Q(10)]
    with TemporaryDirectory() as tmp:
        exe = str(Path(tmp)/'windows')
        compile_cells(exe)
        while layer:
            nodes += len(layer)
            check(nodes<=100000 and dep<=54,'tree guards')
            m = 8 << sum(dep>=j for j in (12,18,24,33,42))
            data = ''.join(f'{m} '+' '.join(f'{a} {b}' for a,b in box)+'\n' for box in layer)
            proc = subprocess.run([exe],input=data,capture_output=True,text=True)
            check(proc.returncode==0,'integer guard')
            rows = proc.stdout.splitlines()
            check(len(rows)==len(layer),'panel count')
            children = []
            for box,line in zip(layer,rows):
                (tl,th),(_,ch),(dl,_) = box
                row = list(map(int,line.split()))
                if row==[0]:
                    k = max(range(3),key=lambda i:(box[i][1]-box[i][0])*(1,3,2)[i])
                    l,h = box[k]
                    mid = (l+h)//2
                    check(l<mid<h,'progress')
                    for edge in ((l,mid),(mid,h)):
                        children.append(box[:k]+(edge,)+box[k+1:])
                elif row==[1]:
                    # Empty only if d_min exceeds the exact maximum K(1/2,c).
                    c = Q(ch,S)
                    r = (Q(1,2)+c)/(2+Q(tl,2*S)*(c-Q(1,2)))
                    check(Q(dl,S)>r,'excluded d-coordinate')
                    empty += 1
                else:
                    check(len(row)==6*m+10 and row[0]==dl and row[-1]==1,'curvature cells')
                    L,H = row[9:-1:2],row[10:-1:2]
                    largest = max(largest,max(map(abs,L+H)))
                    for i in (0,1):
                        value = exact_slack(Q(th,S),dl,m,L,H,i,row[1+4*i:5+4*i])
                        check(value>0,'nonpositive rational slack')
                        minima[i] = min(minima[i],value)
                    used += 1
                    samples += 3*m
            dep += 1
            layer = children
    check(2*(empty+used)==nodes+1 and (empty+used,dep-1)==(3573,24),'tree identity')
    check(largest*768<2**63,'signed sums')
    print('[PASS] 66 positive coefficients,',used,'windows,',empty,'empty,',samples,
          'cells, maximum absolute grid value',largest,'slack floors at 1e-9',
          *(v*10**9//1 for v in minima))


if __name__ == '__main__':
    verify()
