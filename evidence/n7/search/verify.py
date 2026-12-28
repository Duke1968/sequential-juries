"""Cross-check C++ full and individual evaluations against the independent exact oracle."""
from pathlib import Path
import csv,sys
from fractions import Fraction
from probe import full,batch,np
base=Path(__file__).parent
sys.path.insert(0,str(base.parent/'core'))
import exact

def verify():
    if not __debug__: raise RuntimeError("Enable assertions")
    with (base/'witnesses.csv').open() as f:
        data=list(csv.reader(f))[1:]
    results=[]
    for order,den,*nums in data:
        den=int(den)
        a=[Fraction(int(k),den) for k in nums]
        x=np.array(list(map(float,a)))
        digits,scores=full(x)
        every=batch(x,exact.ORDERS)[0]
        predicted=[exact.ORDERS[k] for k in np.argsort(-every)[:2]]
        assert predicted[0]==digits[0,0],(a,predicted,digits[0])
        assert digits[0,0]==order,(a,order,digits[0])
        b=90
        vals=dict(exact.scores(a,bits=b))
        assert len(vals)==5040 and set(vals)==set(exact.ORDERS)
        for i,o in enumerate(exact.ORDERS):
            assert abs(.5+x[-1]*every[i]-vals[o]/(1<<b))<1.e-14,(a,o,every[i])
        best=vals[order]
        runner=max(v for o,v in vals.items() if o!=order)
        assert best-runner>35 and vals[digits[0,1]]==runner,(a,order)
        if predicted[1]!=digits[0,1]:
            assert exact.rho(a,predicted[1])==exact.rho(a,digits[0,1]),(a,order,'second-place mismatch')
        for o in digits[0]:
            p=exact.joint(a,o)
            assert p==exact.rho(a,o)
            assert vals[o]<=p*(1<<b)<vals[o]+35
        contenders={o:exact.rho(a,o) for o,v in vals.items() if o!=order and v+35>runner}
        second=max(contenders.values())
        seconds=sorted(o for o,v in contenders.items() if v==second)
        assert digits[0,1] in seconds
        results.append((order,'|'.join(seconds),best-runner-35))
    with (base/'gaps.csv').open('w') as f:
        print('order,runner_up,strict_gap_numerator_denominator_2_pow_90',file=f)
        for row in results:print(*row,sep=',',file=f)
    print('[PASS]',len(results),'unique global optima,',len(results)*5040,'C++ scores checked,',len(results)*2,'state likelihoods checked exactly')
if __name__=='__main__':
    try:verify()
    except Exception as e:
        print('[FAIL]',type(e).__name__,str(e))
        sys.exit(1)
