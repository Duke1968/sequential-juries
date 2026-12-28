"""Reconcile independent suites, terminal data and revision receipts before packaging."""
import argparse
import shlex
import sys
import re
import csv
import json
from pathlib import Path
import hashlib
from zipfile import ZipFile
from replay import WORK, BASE, sha
import repair_half
import repair_ratio
import repair_position

HERE=Path(__file__).parent
def require(ok,why):
    if not ok:
        raise ValueError(why)

def receipt(path):
    return json.loads(path.read_text())

def rows(filename):
    with (HERE/filename).open(newline='') as f:
        return list(csv.DictReader(f,delimiter='\t'))

def suites():
    got=set()
    for batch,count in [('stand01',16),('stand02',10),('stand03',7),('stand04',9),('stand05',6),
                        ('stand06',6),('stand07',5),('stand08',8),('stand09',4),('stand10',5),
                        ('stand11',6),('stand12',7),('stand13',2),('stand14',1),('stand15',5),
                        ('stand16',9),('stand17',7),('stand18',5),('stand19',4),('stand20',10),
                        ('stand21',11),('stand22',7),('stand24',2)]:
        data=rows('standalone-'+batch+'.tsv')
        require(len(data)==count,'count '+batch)
        for r in data:
            name=r['script']
            repeat=name=='late_high.py' and batch=='stand07'
            if batch=='stand21' and name in ('six_positions.py','six_ranks.py'):
                repeat=True
            if batch=='stand14':
                require(name=='q4_44.py' and r['result'].endswith('r4third markers, visits 5 115663084'),
                        'extension replay')
                repeat=True
            original=name=='q4_44.py' and batch=='stand08'
            source='q4_44_stand08.py' if original else name
            if (batch,name) in {('stand15','six_ranks.py'),('stand12','six_positions.py'),
                                ('stand12','six_third.py'),('stand06','q4_suffix.py'),
                                ('stand22','cpp_scope.py')}:
                source=name[:-3]+'_'+batch+'.py'
            require((name in got)==repeat and sha(HERE/source)==r['sha256'],'independent source '+name)
            if name=='late_high.py':
                require(r['result'].endswith({'stand06':'15 fresh records','stand07':'42 fresh records'}[batch]),
                        'rotation and second-position coverage')
            got.add(name)
            log=WORK/batch/Path(name).with_suffix('.log')
            require(sha(log)==r['log_sha256'] and r['state']=='PASS' and r['exit']=='0','result '+name)
            marks=[]
            with log.open(errors='replace') as stream:
                for line in stream:
                    require('[FAIL]' not in line,'failed marker '+name)
                    if line.startswith('[PASS]'):
                        marks.append(line.strip())
            require(marks and ' | '.join(marks)==r['result'],'receipt '+name)
    print('[PASS]',len(got),'distinct checker names, source digests and output records')
    inv=receipt(WORK/'stand24'/'invocation.json')
    require(inv['argv']==['--batch','stand24','--peer-reviews'] and inv['interpreter']
            and inv['helpers']=={'zero_opener.py':sha(HERE/'zero_opener.py')}
            and inv['commands']=={'fourth_peer':['-B','n7/audit/fourth_peer.py'],
                                  'acb_point_review':['-B','n7/audit/acb_point_review.py',
                                                      '$ROOT/tmp/n7/independent_audit']}
            and inv['runner']==sha(HERE/'standalone.py'),'peer review provenance')
    require(sha(HERE/'third_products_bind18.py')=='595e3435be4bb01a0e2cb5277bd5522590e05b36b2a4fe020ac27e421e2eaf58','old third product parser')
    require(sha(HERE/'third_products.py')=='f1e7fd5c401e54c3cff9bda6d6ba8c8e1c617ff796c0fe429c9addf30384e092','third product parser')
    require(sha(HERE/'acb_domain.cpp')=='6ad401d0674d52731087ff9e74c59ec5037d45cca5bd28480ec56f8b1e05f837','alternate traversal')
    require(sha(HERE/'acb_domain.py')=='4eb885ba6b2ce4dfb556ceb601541b20f85936b95d42c0040152667f7a678b0f','alternate traversal reader')
    require(sha(WORK/'acbtest01.out')=='d7df4297ee7ccc9b81dcfc0b16c8ea062c6cdf9f54a499ccc9aa2da313d2e697','alternate traversal result')
    require(sha(HERE/'six_products.py')=='f38d92eb1ba0d9c8000b513f0b7ed6e94c26b828018e711a170f4914c6b89124','six product parser')
    require(sha(WORK/'posd01.out')=='4f1fc76155ad580d388f4c768ac7bdf8dbd021bd638bb7cb157f330440acc8b1','position diagnostics')
    require(sha(WORK/'closeb01.out')=='5f1a267ec4fc14bc0e1390145483bf63a1009dd02c8768954b0a6faeb19ad648','two close ratio panels')
    require(sha(HERE/'seven_open4.py')=='4c7edc5f1adbcf64b164c5a8cfcc495f49bcc21037dc0efe1ec5fc5f2608c701'
            and sha(WORK/'so4check01.out')=='8e7abf15ba16d657a08aa9e82ce0ee67a518221937977fb33e70a57ca14d3ac3','opening4 replay')
    require(sha(HERE/'small_caps.cpp')=='538f00640225cce7f456b035f2a1f1b8db01358468aaa2b75d21d7a3ead89cec','opening interval engine')
    require(sha(HERE/'split_boundary.cpp')=='45938f621d1edb3582357c74e189c22437e934e70e3a39eb8614cc904ea94633','split boundary engine')
    require(sha(WORK/'increv01.out')=='54789f3ab779f9e6783ffa14d8fbb4bb8d3bec03a153da78d1defcd6796a9a23','amended control')
    require(sha(WORK/'w56b.out')=='12fa97f90df99374a238ef66f7f1562920d24ab98175e74b6320a1907ad697e7','weighted coefficients')
    require(sha(WORK/'q4end01.out')=='03d6017c4fe73b5c1b12ec2c57d8d4e143de7b594e5ddcd5fecf212e48c3a73c','remaining forty-four panels')
    require(sha(WORK/'q2end01.out')=='5518ec19eef3bfe54fdb72ba883cea5626943cecac2ceab66b1faacddaabbd37','third and swap panels')
    require(sha(WORK/'rDC1.out')=='c80039560aed152a1cc3c043e078998196dbda3bf23197a4831c36a7919dbd69','sixth exchange band')
    require(sha(WORK/'q1fb01.out')=='6b8b3da7da5ce13200ee21fc9b85433f93588aaa48d34672aa66ed311c7aa10a','first weak branches')
    require(sha(WORK/'ufh01.out')=='be9dd55379dac9108cc804c888e1bfab48986da1bbbdd6743231abc6ab725190','high fourth comparisons')
    require(sha(WORK/'q4r301.out')=='8e5d9b901e47882e5779e0622589ebf6af9aa7f7e30a45893f4a3ce5297303c8',
            'original 150-vs-300 count mismatch')
    require(sha(HERE/'ratio_witnesses.py')=='642b7cd0db157fa9c600f0036cadb280e562f517de6096f67a73d8760ad8974f'
            and sha(WORK/'rw01.out')=='2ea9650b2770e5444f3dd3120a20c12368f8e8afcce888e999a5bca2ee718332',
            'rational witness source and results')
    print('[PASS] additional rational scans and superseded audit failure preserved')

def terminal():
    base=WORK/'terminal01'
    d=receipt(base/'summary.json')
    require(d['archive']==sha(BASE) and d['checker']==sha(HERE/'high_suffix.py')
            and d['probe']==sha(HERE/'high_suffix_probe.cpp'),'terminal sources')
    for key in ('input','output'):
        require(d[key]==sha(base/(key+'.txt')),'terminal '+key)
    require((d['identities'],d['boxes'],d['comparisons'])==(11,532,6384),'terminal product')
    print('[PASS] terminal checker, C++ probe, inputs and outputs')

def revised(batch,table,src,changes,jobs):
    base=WORK/batch
    d=receipt(base/'revision.json')
    require(d['script']==sha(HERE/src) and d['base']==sha(BASE),'revision sources '+batch)
    require(d['archive']==sha(base/'revision.zip'),'revision digest '+batch)
    data=rows(table+'-'+batch+'.tsv')
    require(d['jobs']==list(jobs)==[r['job'] for r in data],'job set '+batch)
    with ZipFile(base/'revision.zip') as z, ZipFile(BASE) as original:
        require(z.namelist()==original.namelist(),'inventory '+batch)
        change={x for x in z.namelist() if z.read(x)!=original.read(x)}
        require(change==set(changes),'file diff '+batch)
        for name in changes:
            require(hashlib.sha256(z.read(name)).hexdigest()==sha(HERE.parent.parent/name),'current '+name)
        for row in data:
            name=row['job']
            loc=base/name.replace('/','--').replace(':','--')
            r=receipt(loc/'result.json')
            require(row['revision_sha256']==r['source_sha256']==d['archive'],'job source '+name)
            require(row['status']==r['result']=='PASS' and r['exit_code']==0,'job result '+name)
            require(row['driver_sha256']==r['driver_sha256'],'driver '+name)
            require(row['log_sha256']==r['log_sha256']==sha(loc/'replay.log'),'log '+name)
            require(int(row['products'])==r['products'],'count '+name)
            mod={'ratio':repair_ratio,'half':repair_half,'position':repair_position}[table]
            command=mod.command(name)
            cmd=shlex.split(r['command'])
            if command[0]==sys.executable:
                require(Path(cmd[0]).name==Path(command[0]).name,'interpreter '+name)
                cmd[0]=command[0]
            require(r['job']==name and cmd==command,'revision invocation '+name)
            path=command[2 if command[1]=='-B' else 1]
            require(hashlib.sha256(z.read(path)).hexdigest()==r['driver_sha256'],'archive driver '+name)
            with (loc/'replay.log').open(errors='replace') as stream:
                marked=[]
                for s in stream:
                    require(not re.search(r'\[FAIL\]|runtime error:|Traceback \(|[a-z]Error:',s),'failure '+name)
                    if s.startswith('[PASS]'):marked.append(s.strip())
            require(marked==r['evidence'] and mod.panels(name,marked)['products']==r['products'],'marks '+name)
    print('[PASS]',batch,len(changes),'changed files,',len(data),'reconciled runs')

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--pending-half',action='store_true')
    args=parser.parse_args()
    try:
        suites()
        terminal()
        revised('repair01','ratio','repair_ratio.py',[repair_ratio.TARGET],repair_ratio.TESTS)
        if not args.pending_half:
            revised('repair03','half','repair_half.py',repair_half.CHANGES,repair_half.JOBS)
            revised('repair04','position','repair_position.py',repair_position.CHANGES,repair_position.JOBS)
            from repair_joint import changes
            print('[PASS]',len(changes()),'amended files including two fixed-incumbent qualifications')
    except (OSError,ValueError,KeyError) as exc:
        print('[FAIL]',str(exc)[:160])
        raise SystemExit(1)
