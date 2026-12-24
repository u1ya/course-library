"""Rebuild the portable GitHub Pages site using checked-in content and assets.

Usage: python source/build_site.py
No textbook, exam PDFs outside the repository, or network access is required.
"""
from pathlib import Path
import json,re

root=Path(__file__).resolve().parent.parent
src=root/'source';site=root/'site'
target=site/'index.html'
template=src/'shell.html'
if not template.exists():
    # One-time extraction of the existing HTML shell, embedded fonts and KaTeX.
    html=target.read_text(encoding='utf8')
    scripts=list(re.finditer(r'<script[^>]*>(.*?)</script>',html,re.S))
    assert len(scripts)==3
    html=html[:scripts[1].start()]+'<!-- COURSE_DATA -->\n<!-- APPLICATION -->'+html[scripts[2].end():]
    html=re.sub(r'<title>.*?</title>','<title>Calculus Ace · MAT1001 · Statements & Finals</title>',html)
    html=html.replace('</head>','<link rel="stylesheet" href="edition.css"></head>')
    template.write_text(html,encoding='utf8')
data=json.loads((src/'course-data.json').read_text(encoding='utf8'))
data['revision']='Original Statements & Finals 2022–2025'
edition=json.loads((src/'edition-data.json').read_text(encoding='utf8'))
images={p.stem:'assets/'+p.name for p in (site/'assets').glob('*.webp') if re.fullmatch(r'[be]\d+',p.stem)}
def js(obj):return json.dumps(obj,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
app=(src/'app.js').read_text(encoding='utf8')
app=app.replace('src="data:image/webp;base64,${images[key]}"','src="${images[key]}"')
app=app.replace("home:'Обзор',theorems:","home:'Обзор',statements:'Definitions & Theorems',theorems:")
app=app.replace('и полный Final 2025.','и Final exams 2022–2025.')
app=app.replace('Все встроены в HTML.','Доступны на сайте.')
app=app.replace('state=clean;save();','clean.pastRuns=importPastRuns(s.pastRuns);state=clean;save();')
ui=(src/'theorems-ui.js').read_text(encoding='utf8')
startup='routeTheoremURL();startTicker();if(state.run&&!state.run.done&&state.run.end&&state.run.end<Date.now())finishExam(true);'
assert startup in ui
ui=ui.replace(startup,'// Startup is handled by edition-ui.js after all routes are registered.')
app+='\n'+ui+'\n'+(src/'edition-ui.js').read_text(encoding='utf8')
html=template.read_text(encoding='utf8').replace('<!-- COURSE_DATA -->','<script>const D='+js(data)+',images='+js(images)+';const E='+js(edition)+';</script>').replace('<!-- APPLICATION -->','<script>\n'+app+'\n</script>')
target.write_text(html,encoding='utf8')
(site/'edition.css').write_text((src/'edition.css').read_text(encoding='utf8'),encoding='utf8')
assert len(edition['statements'])==159
assert sum(len(e['questions']) for e in edition['pastExams'])==42
print('Built',target.stat().st_size,'bytes;',len(edition['statements']),'original statements;',len(edition['pastExams']),'new finals')
