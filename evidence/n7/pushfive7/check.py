"""Joint-likelihood audit of third–fifth secants and centered bounds."""
from fractions import Fraction as Q
from random import Random
from subprocess import check_output
from sys import argv
from n7.q1four.check import grid, score

S = 1 << 26
base = "0123456"
promote = "0143256"
rng = Random(29065)

def check():
    assert __debug__
    sec, direct, refs, diffs = [], [], [], []
    for i in range(420):
        v = sorted(Q(x, 8192) for x in rng.sample(range(4100, 8188), 5))
        if i % 3 == 0:
            d,x,y,z,c = v
        elif i % 3 == 1:
            x,d,y,z,c = v
        else:
            x,y,d,z,c = v
        if i % 5 == 0:
            c = z+Q(1, 8192)
        M = Q(rng.randrange(1, 4095), 4096)
        r = Q(rng.randrange(1, 8192), 8192)
        if i % 9 == 0:
            d,x,y = (Q(4097+j, 8192) for j in range(3))
            z = Q(rng.randrange(5700, 5900), 8192)
            c,r,M = z+Q(1, 8192), Q(31, 32), Q(4093, 4096)
        if d*r >= x:
            r = Q((8192*x)//d-1, 8192)
        p = (x,y,z,M,c,d,r*d)
        g = grid(p)
        assert all(Q(k,S)==(h**2 if j==3 else h) for j,(h,k) in enumerate(zip(p,g)))
        old = score(p, base)
        gap = score(p, promote)-old
        assert gap > 0, p
        sec.append(" ".join(str(int(S*k)) for k in (x,y,z,c,d,r,M*M)))
        diffs.append(gap/(c-z))
        A,B,C,D,E = sorted('01245',key=lambda k:p[int(k)])
        orders = (C+D+E+'3'+B+A+'6',B+D+E+'3'+C+A+'6',B+C+E+'3'+D+A+'6',
                  C+D+E+'3'+A+B+'6',promote,'5123406','1523406')
        word = orders[(i//7)%7]
        j = i%7
        q = list(p)
        q[j] += Q(1,8192)
        step = grid(q)[j]-g[j]
        new = score(p,word)
        slope = (score(q,word)-score(q,base)-new+old)*S/step
        refs.append((old,new,slope))
        direct.append(' '.join(map(str,[1,j,step,*g,*word])))
    for binary,rows,values in ((argv[1],sec,diffs),(argv[2],direct,refs)):
        out = check_output([binary],input='\n'.join(rows)+'\n',text=True).splitlines()
        assert len(out)==len(rows)
        for j,(line,v) in enumerate(zip(out,values)):
            a = list(map(int,line.split()))
            if rows is sec:
                assert len(a)==3 and max(a)<=S*v,(j,v)
            else:
                assert len(a)==7 and a[-1]==j%7 and all(a[2*k]<=S*w<=a[2*k+1] for k,w in enumerate(v)),j
    print(f'[PASS] pushfive7 {len(sec)} likelihood comparisons, {3*len(sec)} secant bounds, '
          f'{len(refs)*2} values and {len(refs)} centered gradients')

if __name__=='__main__':
    check()
