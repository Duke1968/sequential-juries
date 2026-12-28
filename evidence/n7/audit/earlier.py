"""Earlier certificate batches. A successful run still requires a separate source review."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import argparse
import json
import re
import sys
from replay import BASE, WORK, execute, sha

SYMBOLIC = {
    'opening/identities': ['opening comparison'],
    'moment/identities': ['three-observation'],
    'suffix_half/odds': ['two probability'],
    'six_weakop/ident': ['7 moment'],
    'six_sec_order/symbolic': [r'\d+ symbolic identities'],
    'seven_thirdinc/identities': [r'\d+ symbolic opening'],
    'six_thirdw/proof': ['orientation,', 'ordered two-vote'],
    'descending/coefficients': ['descending suffix'],
    'topfive/coefficients': ['middle swap'],
    'sixsort/verify': ['exact signs','weak third-voter',r'\d+ dyadic boxes'],
    'single/weighted': ['weighted V4'],
    'weakfive/joint': ['joint '],
    'small_open/verify': ['small opening'],
}
POSITION = {
    'early_two/run': [r'early positions at C'],
    'early_lower/run': [f'{name} idx{i} ' for name in ('early-lower','early-six fifths')
                        for i in range(7)]+['strongest first from','opening 56 from'],
    'third/run': ['third excluded at ratios 2 to 5/2'],
    'third_lower/run': [f'through domain {i} ' for i in range(3)],
    'third_close/run': [f'third-close through domain {i} ' for i in range(3)]
                       +['third excluded at ratios 13/8 to 7/4'],
    'third_halves/run': [f'sector{k}\\.{t} ' for k in range(7)
                         for t in range(8 if k in (0,2,4) else 1)],
    'late_close/run': [f'prefix {k} boxes' for k in (4,5)],
    'late_lower/run': ['sixth C']+[f'fifth part {k},' for k in range(7)],
}
OPENING = {
    'suffix_all/run': ['informative tie '],
    'seven_thirdinc/run': [f'chart{j} visits' for j in range(12) if j!=10]
                          +[f'chart10\\.{k} visits' for k in range(6)],
}
SUPPLEMENT = {
    'weakfive/fourth_bounds': ['fourth-ability theorem, scalar estimates,'],
    'weakfive/fourth_below': ['cross-scale bound obstruction checked exactly',
                              'fourth-ability extension '],
    'sixcopy/check': [f'checked coefficient counts {i} ' for i in range(2)],
    'sixmiddle/verify': ['active middle exchange, coefficient counts'],
    'five_pair/verify': [f'{k} third ability, ' for k in ('small','large','above opener')],
    'six_midcopy/pair': ['ordered pair from a biased prior,'],
    'seven_moment/verify_moment': [rf'residual divided by t\^{i} in ' for i in range(3)],
}
REDUCTIONS = {
    'early_close/run': [r'hand constants,',r'unit then strongest \d+ boxes depth',
                        r'strongest first \d+ boxes depth',r'strongest second after weak \d+ boxes depth'],
    'third_below/run': ['third excluded at ratios 7/4 to 2,'],
    'late_dp/run': [rf'position {i}, [1-9]\d* boxes checked, [1-9]\d* accepted, margin at least [1-9]'
                    for i in (5,6)],
}
AUDIT = {'check_eight:audit':
    [rf'q={q}, 5040 orders partitioned, 3 fourth and 4 third' for q in (0,1)]
    +[rf'unique global maximum {name} ' for name in
      '3456210 2456310 2356410 3456120 3465210 3564210 4563210 3465120'.split()]
    +[r'n=7, 9 full scans, 77 exact joint-likelihood cross-checks, coarse/refined winners agree',
      r'q=2 disjoint 96-way partition, six representatives',
      r'q=1 disjoint 400-way partition, 120 representatives',
      r'q=3, eight distinct unique winners, 40320 scores, all joint likelihoods=True',
      r'q=0, [1-9]\d* complete scans,', r'q=1, [1-9]\d* complete scans,',
      r'[1-9]\d* full scans, \d+ tied profiles,',
      r'exact short selector against [1-9]\d* full scans']}
DIAGNOSTICS={
    'thirdlate7/run:diagnostics':[r'late [1-9]\d* exact scores, [1-9]\d* directional and [1-9]\d* gradient enclosures',
                                  r'two strict exchange obstructions with strictly better alternatives'],
    'thirdmiddle7/run:diagnostics':[r'middle [1-9]\d* exact scores, [1-9]\d* directional and [1-9]\d* gradient enclosures',
                                    r'[1-9]\d* exact conditional third–fourth secants'],
    'thirdreverse7/run:diagnostics':[r'reverse [1-9]\d* exact scores, [1-9]\d* directional and [1-9]\d* gradient enclosures'],
    'pushfive7/run:diagnostics':[r'pushfive7 [1-9]\d* likelihood comparisons, [1-9]\d* secant bounds,'],
}
SETS={'diagnostics':DIAGNOSTICS,'audit':AUDIT,'position': POSITION, 'symbolic':SYMBOLIC, 'opening':OPENING,
      'supplement':SUPPLEMENT, 'reductions':REDUCTIONS}

def command(job):
    if job in DIAGNOSTICS:
        return ['sh','n7/'+job.split(':')[0]+'.sh','diagnostics']
    if job in AUDIT:
        return ['sh','n7/check_eight.sh','audit']
    if job in SYMBOLIC or job in SUPPLEMENT:
        return [sys.executable,'-B','n7/'+job+'.py']
    return ['sh','n7/'+job+'.sh']

def panels(job,lines):
    patterns=next(d[job] for d in SETS.values() if job in d)
    for pat in patterns:
        n=sum(bool(re.match(r'\[PASS\] '+pat,x)) for x in lines)
        if n!=1:
            raise ValueError(f'unexpected count {n} for {pat}')
    return dict(products=len(patterns))

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('group',choices=SETS)
    parser.add_argument('--archive',type=Path,default=BASE)
    parser.add_argument('--batch',required=True)
    parser.add_argument('--workers',type=int,default=1)
    parser.add_argument('jobs',nargs='*')
    args=parser.parse_args()
    if not re.fullmatch('[a-zA-Z0-9_-]+',args.batch):
        parser.error('invalid batch name')
    jobs=args.jobs or list(SETS[args.group])
    if len(set(jobs))!=len(jobs) or not set(jobs)<=SETS[args.group].keys():
        parser.error('unknown or repeated job')
    archive=args.archive.resolve()
    digest=sha(archive)
    out=WORK/args.batch
    out.mkdir(parents=True)
    (out/'queue.json').write_text(json.dumps(dict(archive=digest,jobs=jobs,
        runner=sha(Path(__file__).with_name('replay.py')),checker=sha(Path(__file__))),indent=2)+'\n')
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        results=list(pool.map(lambda j:execute(j,archive,out,digest,sys.modules[__name__]),jobs))
    return int(not all(results))

if __name__=='__main__':
    sys.exit(main())
