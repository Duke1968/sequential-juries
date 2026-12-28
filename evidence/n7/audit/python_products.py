"""Separate selectors, witnesses, identities and rank products from executable smoke tests."""
from pathlib import Path
from zipfile import ZipFile
import csv,sys,hashlib
from replay import BASE,WORK,sha
from bind import DIGEST,table,require
from likelihood import WITNESSES
H=Path(__file__).resolve().parent
REFS={}
def row(job,scope,note,*marks):
    require(job not in REFS,job)
    REFS[job]=(scope,note,list(marks))

profiles={**WITNESSES,'3456210':((1,6,7,10,11,12,13),19),'2456310':((1,2,3,4,5,6,7),13),
          '2356410':((1,8,9,13,14,15,16),25)}
row('core/verify','strict global winners','state_enclosure',
    *(f'unique global maximum {word} {nums} / {den}' for word,(nums,den) in profiles.items()),
    'n=7, 9 full scans, 77 exact joint-likelihood cross-checks, coarse/refined winners agree')
row('positions/q3sharp:--all','strict global winners','likelihood',
    'q=3, eight distinct unique winners, 40320 scores, all joint likelihoods=True')
row('sharp/verify','ratio and exact winner','critical_ratio',
    'scalar root, derivatives and rational endpoint signs',
    '42 central classes, four copying patterns and six directional signs',
    'unique 3456120 at ratio 2.465197359983933, 5,040 competitors and both state likelihoods')
row('critical/check','ratio and endpoint winners','state_enclosure',
    'both root endpoints against 5,040 permutations, eight near-limit profiles and 28 tie tests')
row('four_close/witnesses','strict margins','state_enclosure',
    'C=13/8, 4 exact 5040-order scans, 4 strict margins and unique runners-up')
row('four/lower','strict margin','state_enclosure',
    'unique 2356410 at C=1501/800, margin > 237/10^14, all 5040 compared')
row('single/witnesses','strict six-list winners','state_enclosure',
    'three unique maxima at 13/8 among 720 six-lists with common strongest three')
row('positions/counts','score counts','state_enclosure','six all-order count witnesses 20 20 15 7 4 1')
row('positions/last_high','rank cover','weak',
    *(f'q={j}, 5040 orders partitioned, 3 fourth and 4 third' for j in range(2)))
row('positions/rank_partition','rank cover','weak',
    'q=2 disjoint 96-way partition, six representatives','q=1 disjoint 400-way partition, 120 representatives')
row('late_high/ranks','finite rank diagnostic','q3_late',
    '114 ranks, 63 full scans, 27 tied, 36 unique, 54 tied outsiders')
row('ranks/check','conditional examples only','copier',
    '554 exact conditional fourth-voter mixtures, 356 adverse histories, 76 copying final voters',
    '122 exact third-position swaps, 100 with d <= 2a, 31 informative sixth voters',
    '41 exact initial-triple exclusions, 34 with U >= b, 17 with d <= 2a')
row('core/check_selection','selector diagnostic','selector',
    '58 exact full scans, 158070 completion checks, 3245 rank exclusions checked, general scores range 8 2520',
    '2803 two-suffix checks, 4 one-bit regional scans, maximum 3 scores')
row('core/regional_audit','selector diagnostic','selector',
    '16 profiles, 8000 informative prefixes, 3965 suffix exclusions, 720 below the spacing cutoff, 8098 rank exclusions, 8156 nonseed orders containing a copier')
row('positions/high_scan','selector diagnostic','selector',
    'q=0, 124 complete scans, 32 with 3 scores, 0 tied',
    'q=1, 112 complete scans, 24 with 3 scores, 0 tied')
row('positions/opening_check','selector diagnostic','selector',
    '65 full scans, 13 tied profiles, 42676 removed words, 5616 skipped prefix visits')
row('five_last/mixed','mixed-length tie','mixed_length',
    'uniform active sets on [45,50], four endpoint gaps and root isolation')
row('critical/tied','scalar identities','critical_ratio',
    'sharp suffix, seven differences, two scalar and twelve first-order bounds')
row('critical/slopes','scalar identities','critical_ratio',
    'sharp suffix envelope, five derivative signs and lower endpoint')
row('critical/interval','root and interpolation','critical_ratio',
    'algebraic endpoints, exact winners on both sides and 18 interpolation checks')
row('regimes/cluster','local certificate','cluster',
    'n=7 position ranks and scale slope over 256 scale ranges, broader ranks over 192, all votes active')
row('regimes/cluster_audit','local checks','cluster',
    'Independent exact state weights, 28 derivatives and 28 mixed derivatives including t=0,1')
row('regimes/identities','scalar identities','cluster',
    'Posterior second moment, derivatives, pair comparison and scalar margins')
row('suffix/verify','two-vote identities','suffix_base',
    'Two-vote factorizations, copying derivative and four propagation derivatives',
    'Three strict fixed-prefix optima and positive rational gap bounds, all six suffixes each',
    '1715 exact conditional comparisons including all copying equalities on the eighths grid',
    '2282 exact conditional checks for the weighted sufficient criterion and sharpness')

def products():
    require(sha(BASE)==DIGEST,'baseline')
    records={r['job']:r for r in table('evidence-bind09.tsv') if r['kind']=='py' and r['status']=='EXECUTED'}
    roles={r['scheduled_python'] or r['supplementary_python']:r['scope'] for r in table('python_sources.tsv')}
    require(len(records)==116 and len(REFS)==24 and
            {k for k in records if roles[k]!='review or diagnostic'}==set(REFS),'role partition')
    total=0
    data=[]
    with ZipFile(BASE) as archive:
        for job,(purpose,note,want) in sorted(REFS.items()):
            r=records[job]
            require((H/(note+'.md')).is_file(),'support '+job)
            loc=WORK/r['batch']/job.replace('/','--').replace(':','--')/'replay.log'
            require(sha(loc)==r['log_sha256'],'transcript '+job)
            source='n7/'+job.split(':')[0]+'.py'
            require(r['source']==source and hashlib.sha256(archive.read(source)).hexdigest()==r['driver_sha256'],'driver '+job)
            with loc.open() as log:
                lines=[x.strip() for x in log if x.strip()]
            require(not any('[FAIL]' in x for x in lines),'failure '+job)
            got=[x[7:] for x in lines if x.startswith('[PASS] ')]
            require(sorted(got)==sorted(want) and len(got)==int(r['markers']),'labels '+job)
            total+=len(got)
            data.append((job,purpose,note+'.md',r['batch'],len(got),r['log_sha256']))
    if '--export' in sys.argv:
        with (H/'products-bind09.tsv').open('x',newline='') as f:
            writer=csv.writer(f,delimiter='\t',lineterminator='\n')
            writer.writerow('job role independent_reference batch markers log_sha256'.split())
            writer.writerows(data)
    print('[PASS] 24 Python product inventories,',total,'exact labels, 92 other executions excluded')
if __name__=='__main__':
    try: products()
    except (ValueError,KeyError,AssertionError,OSError) as exc:
        print('[FAIL]',str(exc)[:180])
        raise SystemExit(1)
