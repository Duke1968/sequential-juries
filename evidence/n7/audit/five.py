"""Rank implications, conditional on the comparisons in five.md."""
from collections import Counter
from itertools import permutations

def audit():
    centers=set()
    locations=Counter()
    for word in permutations('01234'):
        start=word[:3]+tuple(sorted(word[3:],reverse=True))
        highest=start.index('4')
        locations[highest+1]+=1
        # Enlarge strongest-rotation output to every centered word.
        if highest==2:
            centers.add(''.join(sorted(start[:2])+list(start[2:])))
    if locations!=Counter({1:24,2:24,3:24,4:48}) or len(centers)!=6:
        raise ValueError('rank partition')
    dest=Counter()
    for z0 in centers:
        x,y,_,z,w=z0
        if y<w:
            if not x<y<w<z:
                raise ValueError(z0)
            y,w=w,y
        if x<w:
            if not x<w<min(y,z):
                raise ValueError(z0)
            x,w=w,x
        if w!='0' or not x<y:
            raise ValueError(z0)
        if y<z:
            if (x,y,z)!=('1','2','3'):
                raise ValueError(z0)
            y,z=z,y
        dest[x+y+'4'+z+w]+=1
    if set(dest)!={'13420','23410'}:
        raise ValueError(dest)
    return tuple(sorted(dest.items()))

if __name__=='__main__':
    try:
        print('[PASS] 120 inputs, six centered arrangements, terminal counts',audit())
    except ValueError as exc:
        print('[FAIL]',exc)
        raise SystemExit(1)
