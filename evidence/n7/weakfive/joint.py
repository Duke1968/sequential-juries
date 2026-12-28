"""Three fixed ratios. Certify the off-diagonal comparison by rational recursion."""
from fractions import Fraction as F
from fourth_below import moment,upper

def visit(box,depth=0):
    (q,r),(b,B),(s,t)=box
    b=max(b,17*q/16,F(5,8)-3*r/16)
    c=max(F(7,4),(4+2*b+17*q)/8)
    t=min(t,1/(c*c))
    if b>B or t<s:return (0,0)
    if c>=F(3,2)+3*r/8 and moment(q,b,t)>upper(r,B,s,c):return (1,depth)
    assert depth<40,(q,r,b,B,s,t)
    parts=[(q,r),(b,B),(s,t)]
    j=max(range(3),key=lambda i:(parts[i][1]-parts[i][0])*(2,1,1)[i])
    a,u=parts[j]
    parts[j]=(a,(a+u)/2)
    l,d=visit(parts,depth+1)
    parts[j]=((a+u)/2,u)
    m,e=visit(parts,depth+1)
    return l+m,max(d,e)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('assertions disabled')
    n,d=visit(((F(0),F(16,17)),(F(0),F(1)),(F(0),F(16,49))))
    print('[PASS] joint ratio',n,'rational boxes, depth',d)
