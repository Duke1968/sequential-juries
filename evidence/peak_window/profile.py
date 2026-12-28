"""Write the exact profile and one comparison order, using exponent notation."""
import argparse
import csv
import sys


def make(k,ell):
    s=k//1000
    if k<1000 or not 1<=ell<=3*s:
        raise ValueError("Require k >= 1000 and 1 <= ell <= 3 floor(k/1000).")
    n=2*k+1
    R=20*s
    f=k-1-ell
    H=k+1+ell-R
    p=k+ell
    # A pair (c,d) denotes c / 2**d. Each ability is a sum of two pairs.
    t=n*n
    rows=[]
    for i in range(1,f+1):
        rows.append((i,"filler",p+2+i,i,3*t,0,0))
    for i in range(1,R+1):
        rows.append((f+i,"opening",i,1,t+10*R+2*(R-i),0,0))
    rows.append((f+R+1,"intermediate",p+2,1,t+2,0,0))
    for i in range(1,H):
        rows.append((f+R+1+i,"ordinary high",R+i+int(i==H-1),1,t,i,3*t))
    rows.append((n,"strongest",p,1,t,1,2*t))
    if [a[0] for a in rows]!=list(range(1,n+1)) or sorted(
         a[2] for a in rows)!=list(range(1,n+1)):
        raise ArithmeticError("rank or position error")
    if not (f.bit_length()<t//2 and n.bit_length()<t and 12*R<t and H>=980*s):
        raise ArithmeticError("group separation error")
    return rows


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--k",type=int,default=1000)
    ap.add_argument("--ell",type=int,default=3)
    opts=ap.parse_args()
    data=make(opts.k,opts.ell)
    out=csv.writer(sys.stdout,lineterminator="\n")
    out.writerow(["rank","group","comparison_position","c1","d1","c2","d2"])
    out.writerows(data)


if __name__=="__main__":
    main()
