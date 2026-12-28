"""Audit source inclusion, without treating document links as logical implications."""
import ast
import csv
from graphlib import TopologicalSorter, CycleError
from pathlib import Path
import re
import subprocess
from zipfile import ZipFile
from replay import BASE, extract, sha

def need(test,msg):
    if not test:
        raise ValueError(msg)

def graph(root,files):
    # Restrict rg to the listed archived translation units and headers.
    paths=sorted(p for p in files if p.endswith(('.cpp','.hpp','.h','.cc','.cxx','.inc')))
    dependencies={p:set() for p in paths}
    rows=[]
    rg=subprocess.run(['rg','-Hn','--no-heading','--color','never',r'^\s*#\s*include\b',
                       '--',*paths],cwd=root,text=True,capture_output=True,check=True)
    for ln in rg.stdout.splitlines():
        p,num,stmt=ln.split(':',2)
        stmt=re.sub(r'^\s*#\s*include\s*','',stmt)
        if stmt.startswith('<'):
            continue
        match=re.match(r'"([^"]+)"',stmt)
        need(match,'nonliteral include '+p+' '+num)
        full=(root/p).parent/match.group(1)
        name=full.resolve().relative_to(root.resolve()).as_posix()
        need(name in files,'unresolved include '+name)
        dependencies[p].add(name)
        rows.append((p,num,name))
    flat=list(TopologicalSorter(dependencies).static_order())
    order={p:i for i,p in enumerate(flat)}
    need(all(order[t]<order[p] for p,_,t in rows),'backward inclusion')
    depths={}
    for p in flat:
        depths[p]=max((1+depths[t] for t in dependencies.get(p,())),default=0)
    return sorted(rows),len(flat),max(depths.values())

def five(root,files):
    # The baseline includes the mathematical texts but omits this editorial index.
    index=Path(__file__).resolve().parents[2]/'abbreviated/manuscript.py'
    need(sha(index)=='67f3dfc6895f5e1753ba870a5857cb4bb28f372037be5062156f56b350f8d0fd',
         'external five-voter section map changed')
    mapping=subprocess.check_output(['sed','-n','7p;9p',str(index)],
                                    cwd=root,text=True).splitlines()
    groups,paths=(ast.literal_eval(row.split('=',1)[1]) for row in mapping)
    audits=['sort5','rotation5','open5','exchange5','reflect5']
    need(len(groups)==len(audits),'five-voter groups')
    rows=[]
    keys=set()
    mapped=set()
    sections=iter(paths)
    for (title,letters),check in zip(groups,audits):
        for key in letters.split():
            need(key not in keys,'duplicate key '+key)
            keys.add(key)
            for name in next(sections).split():
                src='abbreviated/'+name
                if not src.endswith('.md'):
                    src+='/README.md'
                need(src in files and src not in mapped,'missing or repeated '+src)
                rows.append((key,src,check+'.md',check+'.py'))
                mapped.add(src)
    need(next(sections,None) is None,'extra sections')
    source={p for p in files if p.startswith('abbreviated/') and p.endswith('.md')}
    unassigned=source-mapped-{'abbreviated/README.md','abbreviated/CHANGES.md'}
    need(not unassigned,'unassigned five-voter inputs '+str(sorted(unassigned)))
    return rows,len(keys)

def save(name,headers,rows):
    out=Path(__file__).with_name(name+'.tsv')
    draft=out.with_suffix('.new')
    with draft.open('w',newline='') as stream:
        writer=csv.writer(stream,delimiter='\t',lineterminator='\n')
        writer.writerow(headers)
        writer.writerows(rows)
    draft.replace(out)

def main():
    need(sha(BASE)=='a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244',
         'wrong baseline')
    with ZipFile(BASE) as z:
        files=set(z.namelist())
    with extract(BASE) as root:
        sections,k=five(root,files)
        edges,n,d=graph(root,files)
    save('includes',['source','line','requires'],edges)
    save('inherited',['section','source','analysis','independent_check'],sections)
    print(f'[PASS] {len(sections)} five-voter files in {k} sections, '
          f'{n} C++ files, {len(edges)} local includes, acyclic depth {d}')

if __name__=='__main__':
    try:
        main()
    except (CycleError,ValueError,OSError,subprocess.CalledProcessError,StopIteration) as ex:
        print('[FAIL]',type(ex).__name__,str(ex)[:300])
        raise SystemExit(1)
