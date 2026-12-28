"""Compile the Markdown sections to a single LaTeX manuscript using Pandoc 3."""
from pathlib import Path
from shutil import which
import re, subprocess, os
base=Path(__file__).resolve().parent
converter=which('pandoc') or '/Applications/RStudio.app/Contents/Resources/app/quarto/bin/tools/pandoc'
groups=[('Posterior comparisons and sorting', 'A B C D F'), ('Placing the strongest voter third', 'K L U AA AG AI AK AL AM AP AN AO AJ S AC AH'), ('Choosing the opening pair', 'Q R N O P'), ('Exchanging the first and last voters', 'I BD V Z AE AR AS AU AV AW AX AY AZ BE BF BG BH BI BJ'), ('Exchanging the second and fourth voters', 'X AF AQ BA BB BC BK BL BM BN BO BP')]
keys=' '.join(line for title,line in groups).split()
order=['common', 'last', 'middle middle/agreement.md middle/smallw.md middle/largew.md', 'opening', 'bitonic/small.md', 'low', 'rotation/agreement.md', 'rotation/split.md', 'rotation/large.md', 'rotation/general.md', 'rotation/moments.md', 'rotation/taylor.md', 'rotation/positive-tail.md', 'active/remainder.md', 'rotation/negative-tail.md', 'rotation/residual.md', 'rotation/final.md', 'rotation/assembly.md', 'active/agreement.md', 'active/center.md active/split.md active/quartic.md', 'active/unrestricted.md active/scalar.md', 'exchange/reserve.md', 'bitonic/reserve.md', 'bitonic/straddling.md', 'bitonic/fifth-secant.md', 'bitonic/high-fifth.md', 'exchange/small-z.md', 'active/marginal.md', 'exchange/inactive.md', 'exchange/transition.md', 'exchange/scale.md', 'exchange/direct.md', 'exchange/direct-mid.md', 'exchange/joint.md exchange/agree-cost.md', 'exchange/highA.md', 'exchange/lowA.md', 'active/outer.md', 'active/direct.md', 'active/direct-mid.md', 'active/weak-first.md', 'active/confirm.md', 'active/agree-cost.md', 'active/highA.md', 'active/no-fifth.md', 'active/lowA.md', 'bitonic/inactive.md', 'bitonic/halfw.md', 'bitonic/fullw.md bitonic/split-endpoints.md', 'bitonic/wider-reserve.md', 'bitonic/agreement-all.md', 'bitonic/four-all.md', 'bitonic/w-small-gains.md', 'bitonic/w-small-all.md', 'bitonic/agree-fifth.md', 'bitonic/endpoint-confirm.md', 'bitonic/endpoint-dissent.md', 'bitonic/unrestricted.md']
front=r"""\documentclass[11pt,letterpaper]{article}
\usepackage{needspace}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage[margin=.93in,headheight=15pt,headsep=14pt]{geometry}
\usepackage{amsmath,amssymb,mathtools,booktabs,adjustbox,graphicx}
\usepackage{newtxtext,newtxmath,microtype,parskip}
\usepackage[dvipsnames]{xcolor}
\definecolor{ink}{HTML}{153650}
\definecolor{accent}{HTML}{006B69}
\usepackage{fancyhdr,titlesec}
\usepackage[unicode,hidelinks,pdfauthor={},pdftitle={Five voters and three comparisons}]{hyperref}
\setlength{\parindent}{0pt}
\setlength{\parskip}{3.7pt plus 1pt minus .9pt}
\setlength{\emergencystretch}{2.7em}
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\small\sffamily\color{ink}Honest sequential majority}
\fancyhead[R]{\small\sffamily\color{ink}Five voters\enspace /\enspace ADO and DADO}
\fancyfoot[C]{\small\thepage}
\setcounter{secnumdepth}{-1}
\titleformat{\section}{\Large\bfseries\color{ink}}{}{0pt}{}
\titleformat{\subsection}{\large\bfseries\color{accent}}{}{0pt}{}
\titleformat{\subsubsection}{\normalsize\bfseries\color{ink}}{}{0pt}{}
\titlespacing*{\section}{0pt}{0pt}{6pt}
\titlespacing*{\subsection}{0pt}{8pt}{2pt}
\titlespacing*{\subsubsection}{0pt}{5pt}{1pt}
\newcommand{\tightlist}{\setlength{\itemsep}{1pt}\setlength{\parskip}{2pt}}
\raggedbottom
\allowdisplaybreaks
\hypersetup{bookmarksopen=false,bookmarksnumbered=false}
\newcommand{\proofitem}[2]{\noindent\hyperref[app:#1]{\makebox[2.1em][l]{\textcolor{accent}{\bfseries #1}}#2\enspace\dotfill\enspace\pageref*{app:#1}}\par}
\begin{document}
"""
def table(m):
    rows=[r.strip().strip('|').split('|') for r in m.group().strip().splitlines()]
    def fix(s):
        return re.sub(r'`([^`]+)`',r'\\texttt{\1}',s.strip())
    out=[r'\begin{center}\small\renewcommand{\arraystretch}{1.13}\begin{adjustbox}{max width=\linewidth}',r'\begin{tabular}{@{}'+''.join('r' if v.strip().endswith(':') else 'l' for v in rows[1])+r'@{}}\toprule']
    out+=[' & '.join(r'\textbf{'+fix(v)+'}' for v in rows[0])+r'\\\midrule']
    out+=[' & '.join(map(fix,r))+r'\\' for r in rows[2:]]
    return '\n'+'\n'.join(out+[r'\bottomrule\end{tabular}\end{adjustbox}\end{center}'])+'\n\n'
def label(i):
    return keys[i]
def md(f):
    p=base/f
    return p/'README.md' if p.is_dir() else p
target={md(f).resolve():label(i) for i,chapter in enumerate(order) for f in chapter.split()}
def part(folder,letter):
    files=folder.split() or ['']
    src=''
    for i,f in enumerate(files):
        p=base/f
        path=md(f)
        data=path.read_text()
        def link(m):
            ref=target.get((path.parent/m[2]).resolve())
            if not ref or ref==letter:return m[1]
            return m[1]+r'\nobreakspace{}\hyperref[app:'+ref+r']{\textcolor{accent}{\textsf{'+ref+'}}}'
        data=re.sub(r'\[([^\[\]\n]*)\]\(([\w./-]+\.md)(?:#[^)]*)?\)',link,data)
        if i: data='\n\n'+re.sub(r'(?m)^#', '##',data)
        src+=data

    if letter:
        src=src.replace('# ', '# '+letter+'. ',1)
    src=src.replace('.venv/bin/python3','python3')
    src=src.replace('\\[\n','$$\n').replace('\\]\n','$$\n')
    src=re.sub(r'\[([^\[\]\n]*)\]\((?:[\w./#-]+\.(?:md|py|hpp|cpp))[^)]*\)',r'\1',src)
    src=re.sub(r'(?m)^([1-9])\. ',r'\n**(\1)** ',src)
    src=re.sub(r'(?m)(?:^\|.+\|\n)+',table,src)
    src=src.replace('Rational identities · Secants · Positive polynomial construction · Individual gains · Exhaustion.', '')
    opt=['-f','markdown+tex_math_dollars+raw_tex-smart-implicit_figures-auto_identifiers','-t','latex','--wrap=none']
    tex=subprocess.check_output([converter,*opt],input=src,text=True)
    tex=re.sub(r'\\texttt\{([^{}]*)\}',lambda m:r'\texttt{\small '+m[1].replace('\\ ', ' ').replace('/',r'/\allowbreak{}')+'}',tex)
    # Keep display labels local. Only long formulas are reduced to the available line width.
    def display(m):
        text=m[1].strip()
        text=re.sub(r'(\\\\\s*\n\s*)\[(?=[.\d])',r'\1{}[',text)
        tag=re.search(r'\\tag\{(.*?)\}', text)
        if tag: text=text.replace(tag[0],'')
        label=r'\tag{'+tag[1]+'}' if tag else ''
        limit=r'\linewidth-2.7em' if tag else r'\linewidth'
        return r'\[\adjustbox{max width=\dimexpr'+limit+r'\relax}{$\displaystyle '+text+'$}'+label+r'\]'
    tex=re.sub(r'\\\[(.*?)\\\]',display,tex,flags=re.S)
    if letter:
        tex=tex.replace('\n',r'\label{app:'+letter+'}\n',1)
    if letter:
        sep = r'\clearpage' if letter in [line.split()[0] for title,line in groups] else r'\par\addvspace{14pt}\Needspace{10\baselineskip}'
        return sep+'\n'+tex
    return tex
if __name__=='__main__':
    chapters=[part(s,label(i)) for i,s in enumerate(order)]
    guide=[]
    for j,(title,line) in enumerate(groups):
        if j in [0,3]:
            heading='Proof index' if j==0 else 'Proof index, continued'
            guide.append(r'\clearpage\section*{'+heading+r'}\begingroup\small\setlength{\parskip}{3pt}')
        guide.append(r'\subsection*{'+title+'}')
        for name in line.split():
            tex=chapters[keys.index(name)]
            heading=re.search(r'\\section\{(.*)\}\\label\{app:',tex)[1].replace(name+'. ','')
            guide.append(r'\proofitem{'+name+'}{'+heading+'}')
        if j in [2,4]:guide.append(r'\endgroup')
    main=part('','')
    main=main.replace(r'\subsection{How the comparisons follow}',r'\clearpage\section{How the comparisons follow}')
    chunks=re.split(r'(\\\(.*?\\\)|\\\[.*?\\\])',main,flags=re.S)
    for j in range(0,len(chunks),2):
        chunks[j]=re.sub(r'\b('+'|'.join(keys)+r')\b',lambda m:r'\hyperref[app:'+m[0]+r']{\textcolor{accent}{\textsf{'+m[0]+'}}}',chunks[j])
    main=''.join(chunks)
    body=main+'\n'.join(guide)+''.join(chapters)
    (base/'ordering-proof.tex').write_text(front+body+'\n\\end{document}\n')
