from exact import score
from pathlib import Path
orders=['ABCEFGHHHHHHHIFAAAAAAAAAA','ABCEFGHHHHHHIHFAAAAAAAAAA','BCEFGHHHHHHHIFAAAAAAAAAAA','BCEFFGHHHHHHIHAAAAAAAAAAA','ACEFFGHHHHHHIHAAABAAAAAAA']
for test in (1,2):
    f='grid.log' if test==1 else 'grid2.log'
    vals=Path(f).read_text().strip().splitlines()[-1].split()
    v=dict(zip('ABCEFGJ',map(int,vals[6:-2])))
    h={c:4096*a for c,a in v.items()}
    h.update({'H':1<<18,'I':(1<<18)+1})
    raw=[]
    for w in orders:
        if test==2:
            p=w.index('F',w.index('I'))+1 if w.index('I')<w.rindex('F') else w.index('I')+2
            assert w[p]=='A'
            w=w[:p]+'J'+w[p+1:]
        assert len(w)==25
        raw.append([h[c]for c in w])
    assert all(sorted(a)==sorted(raw[0]) for a in raw)
    y=[score(a,1<<18)[0] for a in raw]
    print('[PASS]' if max(y[1:])>y[0] else '[FAIL]',test,*[float(y[0]-b) for b in y[1:]])
