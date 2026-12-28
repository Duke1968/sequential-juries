"""Exact conditional checks from state likelihoods, with no interval machinery."""
from fractions import Fraction as Q
from random import Random
from n7.q4credit.joint_check import history, suffix, credit
from n7.five_last.witnesses import likelihood

def profiles():
    gen=Random(201755)
    for j in range(420):
        M=(Q(1,101),Q(2,3),Q(999,1000))[j%3]
        x,y,z=(M*Q(k,1000) for k in gen.sample(range(1,1000),3))
        if j%7==0:y=x/2
        if j%7==1:z=M*Q(9999,10000)
        pre=x,y,z,M
        p,q=history(pre,'++--')
        a=M*Q(gen.randint(501,980),1000)
        if j%5==0 and p+q and (q-p)/(p+q)>M/2:
            a=(q-p)/(p+q)
        c=a+(M-a)*Q(gen.randint(1,99),100)
        b=a+(c-a)*(Q(1,10**8) if j%4==1 else Q(gen.randint(1,52),100))
        if len(set((*pre,a,b,c)))==7:yield pre,a,b,c

def test():
    if not __debug__:raise RuntimeError('assertions required')
    n=ties=pair=active=limits=0
    for pre,a,b,c in profiles():
        assert pre[-1]/2<a<b<c<pre[-1] and 15*(b-a)<8*(c-a)
        A=(*pre,a,c,b)
        assert likelihood('0123456',A)[0]<max(likelihood(o,A)[0] for o in ('0123654','0123564'))
        n+=1
        def parts(word):
            p,q=history(pre,word)
            assert p+q
            x=word.count('+')
            G,H,K=(suffix(p,q,x,4-x,tail) for tail in ((a,c,b),(b,c,a),(c,b,a)))
            return p+q,abs(p-q)/(p+q),(H-G)/((b-a)*(p+q)),(K-G)/((c-a)*(p+q))
        for word in ('+++-','+--+','+-+-','++--'):
            if not sum(history(pre,word)):continue
            mass,u,U,W=parts(word)
            if u==a:limits+=1
            if u<a:
                weight=max(0,Q(5,4)*(c-a)/(a-u)-1)
                G=credit(u/c) if 2*u<c else Q(0)
                if word=='+++-':
                    assert U+weight*W>G
                else:
                    assert U>0 and U+weight*W>-G/2
                    ties+=1
                    active+=word=='++--'
            elif word=='++--' and u<c:
                m,v,P,Z=parts('++-+')
                assert v<a and W>=0 and Z>=0 and m*P+mass*U>0
                pair+=1
    assert pair and active and limits
    print('[PASS]',n,'prefixes,',ties,'active ties,',active,'active ++--,',pair,'paired,',limits,'copying equalities')

if __name__=='__main__':test()
