"""Independent expected products for the last two ability strata. No solver imports."""
from collections import Counter
import re

E = range(4,8)
H = range(2)
L = (0,2)
EXPECTED = {
    'midcopy7/run': [f'm{m} j{j}' for m in H for j in E],
    'midactive7/run': [f'panel {j}' for j in range(16,32)],
    'q0down/run': [f'q0down x{i} w{j}' for i in E for j in E],
    'q0open/run': [f'q0open m{i} j{j}' for i in H for j in E],
    'secondhigh7/run': [f'secondhigh7 j{j}' for j in E],
    'secondhigh7/third': [f'secondhigh7 third j{j}' for j in E],
    'secondhigh7/first6': [f'first6 j{j}' for j in E],
    'firstlast7/run': [f'firstlast7 {kind}x{j}' for j in E for kind in ('','lowz ')],
    'firstlast7/six': [f'firstlast7 six x{j}' for j in E],
    'pushsix7/run': [f'side{i} m{m} z{j}' for i in H for m in L for j in E],
    'pushfive7/run': [f'z{j} d{i}' for j in E for i in E if i<=j]
                     +[f'm{m} z{j}' for j in E for m in H],
    'q0fifth/run': [f'w{j} a{i}' for j in E for i in E],
    'q0fourth/run': [f'w{j} c{i}' for j in E for i in E if j<=i],
    'q0first/run': [f'w{j} x{i}' for j in E for i in E if i<=j],
    'q0sixth/run': [f'w{j} x{i}' for j in E for i in E if i<=j<7]
                   +[f'm{m} c{j}' for m in L for j in E],
    'thirdlate7/run': [f'm{m} w{j} side{k}' for j in E for m in H for k in H],
    'thirdmiddle7/run:low': [f'm{m} w{j}' for j in E if j<7 for m in H],
    'thirdmiddle7/run:high': [f'm{m} c{j}' for m in L for j in E],
    'thirdmiddle7/run:extend': [f'm{m} c{j}' for m in L for j in E],
    'thirdreverse7/run': [f'm{m} w{j}' for m in H for j in E],
}

def panels(job, lines):
    found = Counter()
    deferred = {}
    visits = 0
    depth = 0
    for line in lines:
        m = re.fullmatch(r'\[PASS\] (.*?) (?:visits|nodes)\s*(\d+)\b(.*)', line)
        if not m:
            continue
        name,n,rest = m.groups()
        side = re.search(r'\bside\d+\b',rest)
        if side:
            name += ' '+side.group()
        found[name] += 1
        visits += int(n)
        d = re.search(r'\b(?:max|depth)\s*(\d+)\b',rest)
        if d is None:
            raise ValueError('invalid count or missing depth for '+name)
        if int(n)==0:
            if job=='q0down/run' and name in ('q0down x6 w7','q0down x7 w7') and int(d[1])==0:
                deferred[name]=['seven_thirdinc/run','suffix_all/run']
            else:
                raise ValueError('unexplained empty product '+name)
        depth = max(depth,int(d[1]))
    goal = Counter(EXPECTED[job])
    if found!=goal:
        raise ValueError(f'missing {goal-found}, extraneous {found-goal}')
    return dict(products=sum(found.values())-len(deferred), visits=visits,
                maximum_depth=depth, deferred=deferred)
