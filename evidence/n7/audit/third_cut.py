"""Exact constants, rank/chord partition, tally paths and optional provenance."""
from fractions import Fraction as Q
from itertools import permutations, product
from pathlib import Path
import hashlib
import json
import re
import sys
import zipfile


def verify(key, condition):
    if not condition:
        raise AssertionError(key)


def hand():
    lam, beta = Q(3,4), Q(11,16)
    def R(j,v):
        return v*(2*(1-v)-lam**(j-1)*(1-v*v))
    # late/early.md. C in second place with k>=h, or k<h.
    verify("second high",Q(1,2)-lam**3/4<Q(2,5) and
           beta/4-Q(3,64)-Q(3,40)>0 and beta**2/4>Q(3,40))
    saving = lam**4/4
    verify("second low",lam**2*(1-lam**2)/2>=saving and lam**4<beta**2 and
           R(5,lam)-saving*(1-lam**2)<(beta+beta**2*lam**2)/4)
    verify("third at 5/2",max(R(4,Q(9,10)),Q(7,9)*Q(33,32)*R(4,Q(7,8)))<beta**2/4)
    verify("fourth at 23/8",(Q(23,8)-Q(7,8))/2==1)
    # third/README, C>=12/5. F''<0, so its steepest upper slope is at 33/40.
    C = Q(12,5)
    verify("split cutoff",Q(7,10)/(2-Q(3,4)/C**2)<Q(2,5))
    verify("dissent increment",Q(33,40)*Q(13,20)*(C+Q(13,20))/2>Q(3,4))
    v = Q(33,40)
    verify("F slope",2-4*v+lam**3*(3*v*v-1)<-Q(4,5) and 6*lam**3<4)
    for d,A in [(Q(13,20),1),(Q(7,10),Q(13,16)),(Q(3,4),Q(7,9))]:
        f = R(4,(C-d)/2)
        verify("row "+str(d), A*f<Q(9,64) and A*(Q(3,5)-f/8)>Q(3,32))
    for l,h,t in [(Q(3,2),Q(7,4),Q(29,64)),
                  (Q(7,4),2,Q(21,64)),(2,Q(5,2),Q(1,4))]:
        verify("box corners",t*l*l>=1 and 2>t*Q(7,8)*(h+Q(7,8)) and
               Q(3,4)<=l/2 and (l-Q(3,4))/2>=Q(3,8) and (l-Q(1,2))/2>=Q(1,2))


def ranks():
    sectors = {(0,1),(0,2),(1,0),(1,2),(2,0),(2,1),(2,3)}
    found = set()
    ordered = 0
    for x,y,*tail in permutations(range(6)):
        order = (x,y,*sorted(tail,reverse=True))
        i = order.index(5)
        verify("unit",i<3)
        ordered += tail[-1]<tail[-2]
        for a in [2,3]:
            verify("rank comparator",all(u<=v for u,v in
                   zip(sorted([a,x,y]),[a,4,5])))
        for k in range(1,6):
            # k nonunit ranks at or above 7/8. All lower ranks use the low box.
            j = min(n for n,r in enumerate(order) if 5-k<=r<5)
            found.add((i,j))
    verify("rank sectors",found==sectors and ordered==360)


def histories():
    for split,dissent,confirm in product([False,True],repeat=3):
        m2 = 0 if split else 2
        m3 = 1+(-1 if dissent else 1)*m2
        m4 = 1+(1 if confirm else -1)*m3
        if confirm and not split and not dissent:
            verify("unanimity",m4==4)
        elif not confirm and not split and not dissent:
            verify("trailer",m4==-2)
        elif (not confirm and not split and dissent) or (confirm and split):
            verify("leader",m4==2)
        else:
            verify("tie",m4==0)
    for m in (-1,1):
        # Old C dissent, margins relative to the favorite. Include paths
        # that have already stopped in the unrestricted tree.
        missed = set()
        for i,j,k in product((-1,1),repeat=3):
            m4 = 1+i*m
            m5 = 1+j*m4
            m6 = 1+k*m5
            if abs(m5)==3:
                missed.add((i,j))
            if abs(m6)>=2:
                missed.add((i,j,k))
        verify("penalty",missed=={(m,1),(m,1,-1),(m,1,1),(m,-1,-1),(-m,-1,1),(-m,1,1)})


def replay(dir_):
    reference = "a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244"
    jobs = [("third","pos01",1),("third_below","red01",1),("third_close","pos01",4),
            ("third_lower","pos01",3),("third_halves","pos01",28)]
    files = [f"n7/{name}/{base}" for name,_,_ in jobs for base in ["README.md","verify.cpp","run.sh"]]
    files += ["n7/early_two/verify.cpp","n7/late/early.md"]
    archive = dir_/"initial"/"baseline.zip"
    with archive.open("rb") as src:
        verify("archive",hashlib.file_digest(src,"sha256").hexdigest()==reference)
    with zipfile.ZipFile(archive) as z:
        for filename in files:
            with z.open(filename) as src,open(filename,"rb") as dst:
                verify(filename,hashlib.file_digest(src,"sha256").digest()==hashlib.file_digest(dst,"sha256").digest())
    for name,batch,products in jobs:
        path = dir_/batch/(name+"--run")
        with (path/"result.json").open() as src:
            record=json.load(src)
        verify(name,record["result"]=="PASS" and record["exit_code"]==0 and
               record["products"]==products and record["source_sha256"]==reference and
               record["command"]==f"sh n7/{name}/run.sh")
        with (path/"replay.log").open() as src:
            rows=[s.strip() for s in src if s.startswith(("[PASS]","[FAIL]"))]
        verify(name+" failures",not any(s.startswith("[FAIL]") for s in rows))
        if name=="third_halves":
            expected = {(k,j) for k in range(7) for j in range(8 if k in (0,2,4) else 1)}
            matches = [re.search(r"sector(\d+)\.(\d+) visits(\d+) leaves(\d+) depth(\d+)",s) for s in rows]
            parsed = [tuple(map(int,r.groups())) for r in matches if r]
            verify("all high slabs",{p[:2] for p in parsed}==expected and len(parsed)==28 and
                   all(0<L<=N and 0<depth<=105 for _,_,N,L,depth in parsed))
            print(f"[PASS] 28 upper slabs, {sum(p[2] for p in parsed):,} visits, {sum(p[3] for p in parsed):,} leaves")
        elif name in ("third_close","third_lower"):
            labels = [re.search(r"through domain ([012]) visits (\d+) leaves (\d+) depth (\d+)",s) for s in rows]
            actual = [tuple(map(int,r.groups())) for r in labels if r]
            verify(name+" domains",[p[0] for p in actual]==[0,1,2] and
                   all(0<L<=N and 0<depth<=105 for _,N,L,depth in actual))
        else:
            verify(name+" termination",sum("third excluded at ratios" in r and "closed boxes" in r for r in rows)==1)
    print(f"[PASS] {len(files)} source matches and five fresh traversal records")


if __name__ == "__main__":
    try:
        hand()
        ranks()
        histories()
        print("[PASS] hand inequalities, 720 rank words, comparator tallies and stopped paths")
        if len(sys.argv)==2:
            replay(Path(sys.argv[1]))
    except AssertionError as exc:
        print("[FAIL]",exc)
        raise SystemExit(1)
