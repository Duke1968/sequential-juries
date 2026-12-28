"""Summarize numerical diagnostics only. Uses the unit 1e-12 in normalized gain."""
import csv,sys,collections
from pathlib import Path
from probe import np,batch
base=Path(__file__).parent
def summarize(filename):
    with (base/'witnesses.csv').open() as f:
        candidates=[row[0] for row in list(csv.reader(f))[1:8]]
    with open(filename) as f:
        rows=list(csv.reader(f))
    counts=collections.Counter(row[7] for row in rows if float(row[-1])>1e-12)
    a=np.array([row[:7] for row in rows],float)/1e9
    actual=np.array([row[9] for row in rows],float)
    witness=batch(a,candidates).max(1)
    errors=(actual-witness)>1e-12
    if errors.any():
        i=np.nonzero(errors)[0][0]
        print('[FAIL] new candidate',rows[i][7],rows[i][:7],'/1e9, normalized excess',float(actual[i]-witness[i]))
        return 1
    with (base/'.build'/'summary.csv').open('w') as f:
        print('ranks,margin_over_1e-12',file=f)
        for o in candidates:print(o,counts[o],sep=',',file=f)
        print('unresolved,'+str(len(rows)-sum(counts.values())),file=f)
    print('[PASS]',len(rows),'full scans. No advantage over witness family above 1e-12.')
    return 0
if __name__=='__main__':
    sys.exit(summarize(sys.argv[1]))
