"""Match the strongest-third weak-fourth interval partition and the fourth-copy proof."""
from pathlib import Path
import csv
from io import StringIO
from zipfile import ZipFile
import re
from third_low import coverage,require
from replay import BASE

def match(lines):
    want=coverage()
    require(len(want)==len(set(want))==96,'third-low partition')
    require(len(lines)==100,'three diagnostic and 97 interval records')
    require(lines[:3]==[
        '[PASS] 486 exact cases, 19440 closure trims, 3888 bound comparisons across all 54 charts',
        '[PASS] 1134 conditional suffix enclosures at all three live tallies',
        '[PASS] 810 ordered boxes and three likelihood bounds per box, strict insertions 575 736'],
        'third-low rational diagnostics')
    require(lines[3]=='[PASS] copier visits36004811 depth35 by 1141261 9243488 7571517 7534 0 36399',
            'fourth-copy partition')
    with ZipFile(BASE) as archive:
        stream=StringIO(archive.read('n7/seven_thirdlow/counts.tsv').decode())
        table=list(csv.reader(stream,delimiter='\t'))
    require([r[0] for r in table[1:]]==want,'third-low archive chart inventory')
    bins=[[0,0,0,0] for _ in range(3)]
    for row,line in zip(table[1:],lines[4:]):
        m=re.fullmatch(r'\[PASS\] chart(\d+(?:\.\d+)?) visits(\d+) depth(\d+) by'+
                       8*r' (\d+)'+r' cpu\d+\.\d',line)
        require(m is not None and m[1]==row[0],'third-low label '+row[0])
        v,d,*counts=map(int,m.groups()[1:])
        require([v,d,*counts]==list(map(int,row[1:])),'third-low transcript '+row[0])
        require(0<v<=220000000 and 0<d<=68 and 0<2*sum(counts)<=v+1,'third-low guards')
        i=int(row[0].split('.')[0])
        group=0 if i<36 else 2 if '.' in row[0] else 1
        require(group==2 or counts[-2:]==[0,0],'disabled comparator '+row[0])
        n,N,h,a=bins[group]
        bins[group]=[n+1,N+v,max(h,d),a+sum(counts)]
    require(bins==[[36,94591010,39,47279205],[12,391092904,43,195531208],
                   [48,1056768338,38,528300565]],'third-low totals')
    return 97,36004811+sum(x[1] for x in bins),43,0
