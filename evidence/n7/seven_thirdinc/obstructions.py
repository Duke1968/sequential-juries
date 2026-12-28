from fractions import Fraction as Q
from n7.five_last.witnesses import likelihood
terms=[((67,34,100,53,43,95,31),148,9,10000,"3456210",2,100),
       ((69,35,100,65,51,99,75),1218,7,10**6,"2456310",3,1000),
       ((670,340,1000,656,512,999,767),100000,4,10**8,"2456310",4,10000)]
def check():
    if not __debug__:raise RuntimeError('assertions disabled')
    for seq,den,k,h,word,u,v in terms:
        x,y,M,w,c,d,e=seq
        assert 2*y>x>y and 3*x>=2*M and 2*w>M and d>e
        assert c>e or 15*e<7*c+8*d
        a=tuple(Q(i,den) for i in seq)
        old,active=likelihood("0123456",a)
        assert len(active)==7
        assert old-likelihood("1023456",a)[0]>Q(k,h)
        assert likelihood(word,sorted(a))[0]-old>Q(u,v)
    print("[PASS] 3 exact obstructions to an unconditional opening exchange")

if __name__=="__main__":check()
