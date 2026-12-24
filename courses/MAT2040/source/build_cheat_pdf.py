from pathlib import Path
import re,shutil
root=Path(__file__).resolve().parent.parent
work=root/'tmp'/'pdfs'/'cheat-latex'
work.mkdir(parents=True,exist_ok=True)
(work/'fonts').mkdir(exist_ok=True)
for name in ['arial.ttf','arialbd.ttf','ariali.ttf','arialbi.ttf']:
 shutil.copyfile(Path('C:/Windows/Fonts')/name,work/'fonts'/name)
out=root/'output'/'pdf'
out.mkdir(parents=True,exist_ok=True)
source=(root/'MAT2040-Final-Cheat-Sheet.md').read_text(encoding='utf8')
special={'\\':r'\textbackslash{}','&':r'\&','%':r'\%','$':r'\$','#':r'\#','_':r'\_','{':r'\{','}':r'\}','~':r'\textasciitilde{}','^':r'\textasciicircum{}'}
symbols={'α':r'\alpha','β':r'\beta','λ':r'\lambda','σ':r'\sigma','μ':r'\mu','κ':r'\kappa','Λ':r'\Lambda','Σ':r'\Sigma','Δ':r'\Delta','≥':r'\ge','≤':r'\le','≠':r'\ne','∈':r'\in','⊥':r'\perp','→':r'\to','−':'-','±':r'\pm','∞':r'\infty','²':'{}^2','³':'{}^3','ᵀ':'{}^T','⁺':'{}^+'}
def plain(s):
 result=[]
 for c in s:
  if c in symbols:result.append(r'\ensuremath{'+symbols[c]+'}')
  elif c in '\u2010\u2011\u2012\u2013\u2014':result.append('-')
  else:result.append(special.get(c,c))
 return ''.join(result)
def mathtext(tex):
 return r'\fitmath{'+tex+'}'
def tex_inline(s):
 def segment(v):
  return ''.join(mathtext(p[1:-1]) if p.startswith('$') else plain(p) for p in re.split(r'(\$[^$]+\$)',v))
 return ''.join(r'\textbf{'+segment(p[2:-2])+'}' if p.startswith('**') else segment(p) for p in re.split(r'(\*\*.*?\*\*)',s))
preamble=r'''\documentclass[10pt,a4paper]{article}
\usepackage[margin=13mm,headheight=14pt,headsep=6mm,footskip=8mm]{geometry}
\usepackage{fontspec}
\setmainfont{Arial}[Path=fonts/,UprightFont=arial.ttf,BoldFont=arialbd.ttf,ItalicFont=ariali.ttf,BoldItalicFont=arialbi.ttf]
\setsansfont{Arial}[Path=fonts/,UprightFont=arial.ttf,BoldFont=arialbd.ttf]
\usepackage{amsmath,amssymb,mathtools,graphicx,xcolor,multicol,enumitem,needspace,fancyhdr}
\usepackage[unicode,colorlinks=true,linkcolor=deepgreen,urlcolor=deepgreen,bookmarksnumbered=false]{hyperref}
\definecolor{deepgreen}{HTML}{145341}
\definecolor{midgray}{HTML}{52655C}
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\footnotesize\textcolor{midgray}{MAT2040 · Linear Algebra}}
\fancyhead[R]{\footnotesize\textcolor{midgray}{Final Cheat Sheet}}
\fancyfoot[C]{\footnotesize\thepage}
\renewcommand{\headrulewidth}{0.35pt}
\setlength{\parindent}{0pt}\setlength{\parskip}{4pt}
\setlength{\columnsep}{7mm}
\setlength{\emergencystretch}{2em}\raggedright
\setlist[itemize]{leftmargin=1.25em,itemsep=2pt,topsep=3pt,parsep=0pt}
\newcommand{\fitmath}[1]{\begingroup\setbox0=\hbox{$#1$}\ifdim\wd0>\linewidth\resizebox{\linewidth}{!}{\box0}\else\box0\fi\endgroup}
\newcommand{\topic}[2]{\needspace{7\baselineskip}\phantomsection\addcontentsline{toc}{section}{#1}\section*{\textcolor{deepgreen}{#1}}\label{#2}}
\newcommand{\subtopic}[1]{\needspace{5\baselineskip}\subsection*{\textcolor{deepgreen}{#1}}}
\hypersetup{pdftitle={MAT2040 Final Cheat Sheet},pdfauthor={Linear Ace},pdfsubject={All course topics, proof templates and worked sample final}}
\begin{document}
{\Huge\bfseries\textcolor{deepgreen}{Final Cheat Sheet}}\par
{\large MAT2040 · Linear Algebra · CUHK-SZ}\par
English terms · formulas · theorems · proof templates · sample solutions\par
\textit{Все темы курса с пояснениями на русском. В конце - полный разбор sample final от 20 December 2023.}
\begingroup\small\setlength{\parskip}{1pt}
\tableofcontents
\endgroup
\clearpage
'''
body=[]
for part in re.split(r'^# ',source,flags=re.M)[1:]:
 lines=part.strip().splitlines()
 title=lines[0];index=int(title[:2])
 if index in [1,15,16,17]:
  body.append(r'\clearpage')
 body.append(r'\topic{'+plain(title)+'}{topic-'+str(index)+'}')
 buffer=[]
 def flush():
  if not buffer:return
  text='\n'.join(buffer).strip()
  for block in re.split(r'\n\s*\n',text):
   if not block.strip():continue
   if all(line.startswith('- ') for line in block.splitlines()):
    body.append(r'\begin{itemize}')
    body.extend(r'\item '+tex_inline(line[2:]) for line in block.splitlines())
    body.append(r'\end{itemize}')
   else:body.append(tex_inline(block)+'\n')
  buffer.clear()
 for line in lines[1:]:
  if line.startswith('## '):
   flush()
   body.append(r'\subtopic{'+plain(line[3:])+'}')
  else:buffer.append(line)
 flush()
body.append(r'\end{document}')
path=work/'MAT2040-Final-Cheat-Sheet.tex'
path.write_text(preamble+'\n'.join(body),encoding='utf8')
print(path)

