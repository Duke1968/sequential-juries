"""Rebuild the finite checks in a temporary directory. No interval libraries."""
import argparse
import os
from pathlib import Path
import platform
import re
from subprocess import run, PIPE
import sys
import tempfile

ROOT = Path(__file__).resolve().parent


def require(test, what):
    if not test:
        raise RuntimeError(what)


def call(folder, cmd, data=''):
    result = run(cmd, cwd=ROOT/folder, input=data, text=True, stdout=PIPE, stderr=PIPE)
    if result.returncode:
        detail = [s for s in (result.stdout+result.stderr).splitlines()
                  if '[FAIL]' in s or 'error:' in s]
        raise RuntimeError(f'{folder} {cmd[0]} ' + ' '.join(detail[:2]))
    return result.stdout, result.stderr


def compile_one(folder, name):
    output = Path(work)/name
    flags = ['-O3', '-std=c++20', '-ftrapv']
    if platform.system() == 'Darwin':
        sdk = call('.', ['xcrun', '--show-sdk-path'])[0].strip()
        flags += ['-isystem', sdk+'/usr/include/c++/v1']
    call(folder, [os.getenv('CXX', 'c++'), *flags, name+'.cpp', '-o', str(output)])
    return [str(output)]


def python(name):
    return [sys.executable, '-B', name+'.py']


def match(folder, result, log, count=1):
    require(result.splitlines() == (ROOT/folder/log).read_text().splitlines(),
            f'{folder} changed {log}')
    require(result.count('[PASS]') >= count and '[FAIL]' not in result, log)


def witness(n):
    path = f'upper{n}'
    for name in ('deficit' if n == 27 else 'independent', 'exact', 'cert', 'gradient'):
        prog = python(name) if name == 'exact' else compile_one(path, name)
        log = name+('.out' if n == 31 and name in ('cert','gradient') else '.log')
        result = call(path, prog)[0]
        match(path, result, log)
        if name == 'cert':
            gap = re.search(r'margin floor (\d+)', result)
            require(gap and int(gap[1]) > 10, 'type margin')
    print(f'[PASS] n={n} two integer searches and two derivative checks', flush=True)


def old_case():
    folder = 'upper33'
    data = (ROOT/folder/'exceptions.txt').read_text()
    s = call(folder, compile_one(folder, 'grid'), data)[0]
    s += call(folder, python('tree'))[0]
    match(folder, s, 'check.log', 3)
    folder += '/independent'
    words, msg = call(folder, compile_one(folder, 'allwords'))
    match(folder, msg, 'allwords.log')
    require(sorted(words.split()) == sorted(data.split()), 'exception mismatch')
    out, err = call(folder, compile_one(folder, 'finite_diff'), words)
    match(folder, out+err, 'finite_diff.log')
    print('[PASS] n=33 two independent comparisons', flush=True)


def lower_regions():
    for tag, cmd in [('cpp', compile_one('ratios', 'fifty_three')), ('py', python('fifty_three'))]:
        match('ratios', call('ratios', cmd)[0], 'fifty_three_'+tag+'.txt', 4)
    print('[PASS] n=9 ratio 53/100, two checks', flush=True)
    defs = [('ratios', 'regret', 'regret.txt', 22),
            ('ratios', 'independent', 'independent.txt', 4),
            ('ratios', 'check', 'check.txt', 5),
            ('near_equal', 'band', 'band.log', 11)]
    for folder, name, log, count in defs:
        cmd = (compile_one(folder, name) if name in ('band', 'regret') else python(name))
        if name == 'band':
            cmd += ['extra']
        match(folder, call(folder, cmd)[0], log, count)
        print(f'[PASS] {folder}/{name}', flush=True)


def extra_proofs():
    """Replay the additional regional and exchange certificates."""
    from concurrent.futures import ThreadPoolExecutor

    def regional():
        for name,nlines in [('regions',30),('adaptive_audit',1),('score_recheck',4)]:
            match('ratios', call('ratios', python(name))[0], name+'.log', nlines)
        print('[PASS] 30 regional tests, three exact checks', flush=True)

    def low():
        for name,nlines in [('one_low',48),('two_low',29)]:
            data=call('near_equal',compile_one('near_equal',name))[0]
            match('near_equal',data,name+'.log',nlines)
            print('[PASS] '+name+' across every required placement',flush=True)

    def rotation():
        folder='late9'
        cmd=compile_one(folder, 'weighted')
        cases=[(j,76,90000000,0,128) for j in (0,2,3)]
        cases += [(0,30,90000000,128,192), (3,30,90000000,128,192),
                  (2,30,90000000,128,176), (2,16,90000000,176,192),
                  (0,16,90000000,176,192), (3,76,120000000,0,128,80),
                  (3,30,120000000,128,192,80)]
        data=''
        for mode,*params in cases:
            data+=call(folder,cmd+list(map(str,[mode,192,*params])))[0]
        match(folder,data,'extended.out',10)
        print('[PASS] all ten ninth- and eighth-position traversals',flush=True)

    def moves():
        for name,nlines in [('moves',3),('audit',1)]:
            data=call('exchange25',compile_one('exchange25',name))[0]
            match('exchange25',data,name+'.log',nlines)
        print('[PASS] 182 single moves and a winning early rival',flush=True)

    with ThreadPoolExecutor(4) as pool:
        list(pool.map(lambda task:task(), (low,rotation,regional,moves)))


def wide():
    from concurrent.futures import ThreadPoolExecutor

    def bands():
        folder='near_equal'
        program=compile_one(folder,'low_tail')
        for size,count in [(9,63),(11,46),(13,67),(15,92)]:
            match(folder,call(folder,program+[str(size)])[0],f'low{size}.log',count)
            print(f'[PASS] n={size} bands across {count} placements',flush=True)
        match(folder,call(folder,compile_one(folder,'forward_tail'))[0],'forward_tail.log',4)

    def local(name,count):
        folder='exchange25'
        match(folder,call(folder,compile_one(folder,name))[0],name+'.log',count)
        print('[PASS] 2638 alternatives in '+name,flush=True)

    def positions():
        for name,count in [('seventh',2),('second',2),('sixth',1),('sixth_audit',1),('obstruction',1)]:
            match('ratios',call('ratios',python(name))[0],name+'.log',count)
        folder='stage8'
        out=call(folder,python('obstruct'))[0]
        for name,cases in [
            ('adjacent',[(0,1000000,96,0,0,96),(1,10000000,224,0,256,232),
                         (-1,1000000,192,0,256,160,8),(-1,1000000,192,0,256,176,16),
                         (-1,6000000,192,0,256,192,32)]),
            ('opposed',[(m,1000000,96,32) for m in (-1,1)])]:
            program=compile_one(folder,name)
            for args in cases:
                out+=call(folder,program+list(map(str,args)))[0]
        match(folder,out,'run.out',8)
        print('[PASS] partial position exclusions and exact obstructions',flush=True)

    with ThreadPoolExecutor(4) as pool:
        tasks=[pool.submit(bands),pool.submit(positions),
               pool.submit(local,'local25',3),pool.submit(local,'local25_audit',1)]
        for item in tasks:
            item.result()


def frontier():
    from concurrent.futures import ThreadPoolExecutor

    def verify(folder,name,ending,lines):
        match(folder,call(folder,compile_one(folder,name))[0],name+ending,lines)
        print('[PASS] '+name+' in '+folder,flush=True)

    with ThreadPoolExecutor(4) as pool:
        checks=[pool.submit(verify,*arg) for arg in [
            ('ratios','prefix6','.log',6), ('ratios','prefix6_audit','.log',5),
            ('ratios','stage7','.log',16), ('stage8/high','verify','.out',16)]]
        for name in ('seventh','second'):
            match('ratios',call('ratios',python(name))[0],name+'.log',2)
        match('ratios',call('ratios',python('prefix6_check'))[0],'prefix6_check.log',2)
        for name in ('exact','confirm'):
            match('search/folding',call('search/folding',python(name))[0],name+'.log',2)
        print('[PASS] prior position-seven proof, kernel checks and zero-scale evaluator',flush=True)
        for task in checks:
            task.result()
        cmd=compile_one('ratios','last6')
        pieces=list(pool.map(lambda j:call('ratios',cmd+[str(j)])[0],range(5)))
        match('ratios',''.join(pieces),'last6.log',35)
        match('ratios',call('ratios',python('last6_check'))[0],'last6_check.log')
        print('[PASS] position six up to 3/4 and exact signed-history checks',flush=True)


def supplementary():
    match('ratios',call('ratios',python('audit7'))[0],'audit7.log')
    match('stage8/high',call('stage8/high',python('audit'))[0],'audit.out')
    match('stage8',call('stage8',python('crosscheck'))[0],'crosscheck.out')
    for folder,name,ending in [('late9','independent','out'),('late9','independent_ext','out'),
                               ('late9','moment9','log'),('ratios','table_audit','log')]:
        match(folder,call(folder,python(name))[0],name+'.'+ending)
    for name,nlines in [('gradient_stress',4),('exact_two_low',2),('signed_two_low',2),('pair_audit',1)]:
        output=call('near_equal',python(name))[0]
        require(output.count('[PASS]')>=nlines and '[FAIL]' not in output, name)
    print('[PASS] symbolic diagnostics and signed one-sided checks',flush=True)


def explore():
    match('search',call('search',compile_one('search','scale25'))[0],'scale25.log',2)
    print('[PASS] n=25 positive scales and centered differences',flush=True)
    match('search', call('search', python('pruned25'))[0], 'pruned25.log')
    print('[PASS] direct n=25 shortening excluded', flush=True)
    cmd = compile_one('search', 'tier')
    cases = words = 0
    for n, ns in [(9,8192), (11,2048), (13,512), (15,128)]:
        out = call('search', cmd+[str(n),str(ns)])[0]
        require(out.count('[PASS]') == 4 and '[FAIL]' not in out, f'tier n={n}')
        for a,b in re.findall(r'count=(\d+) programs=(\d+)', out):
            cases += int(a)
            words += int(b)
        print(f'[PASS] numerical screen n={n}', flush=True)
    require((cases, words) == (164460,12936940), 'sample counts')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--all', action='store_true', help='include the extended suite and n=29, 31 and 33')
    parser.add_argument('--search', action='store_true', help='repeat exploratory floating-point search')
    parser.add_argument('--extended', action='store_true', help='run additional regional and single-move proofs only')
    parser.add_argument('--wide', action='store_true', help='run multiple-low, late-position and 2638-move comparisons')
    parser.add_argument('--frontier', action='store_true', help='run the new 9-voter and polynomial evaluation certificates')
    parser.add_argument('--diagnostics', action='store_true', help='include supplementary checks with SymPy')
    args = parser.parse_args()
    try:
        with tempfile.TemporaryDirectory() as work:
            if args.all or not (args.extended or args.wide or args.frontier):
                witness(27)
                lower_regions()
            if args.extended or args.all:
                extra_proofs()
            if args.wide or args.all:
                wide()
            if args.frontier or args.all:
                frontier()
            if args.diagnostics:
                supplementary()
            if args.all:
                witness(29)
                witness(31)
                old_case()
            if args.search:
                explore()
    except Exception as exc:
        print('[FAIL]', str(exc)[:300], flush=True)
        sys.exit(1)
