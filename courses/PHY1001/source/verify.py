"""Content/link integrity and independent numerical checks for the learning artifacts."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit,unquote
import json, math, re
from pypdf import PdfReader
from curriculum import chapters, mocks
from catalog import ROOT

class Links(HTMLParser):
    def __init__(self):super().__init__();self.links=[];self.ids=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.append(a['id'])
        for key in ['href','src']:
            if key in a:self.links.append(a[key])

for path in [ROOT/'site/index.html',ROOT/'index.html']:
    parsed=Links();parsed.feed(path.read_text(encoding='utf8'))
    assert len(parsed.ids)==len(set(parsed.ids)), 'Duplicate IDs'
    for link in parsed.links:
        u=urlsplit(link)
        if u.scheme or link.startswith('//'):continue
        if not u.path:
            assert not u.fragment or u.fragment in parsed.ids,(path,link)
        else:assert (path.parent/unquote(u.path)).exists(),(path,link)
    assert '{{' not in path.read_text(encoding='utf8')

catalog=json.loads((ROOT/'source/materials.json').read_text(encoding='utf8'))
assert len(catalog)==101 and len({x['id'] for x in catalog})==101
assert sum(x['status']=='parsed' for x in catalog)==2
for x in catalog:
    if x['status']=='parsed':
        data=json.loads((ROOT/x['parsed']).read_text(encoding='utf8'))
        assert len(data['pages'])==x['pages'] and all(p['page']==i+1 for i,p in enumerate(data['pages']))
assert len(chapters)==16
assert sum(len(c['sections']) for c in chapters)==54
assert sum(len(c['problems']) for c in chapters)==48
assert sum(len(c['checks']) for c in chapters)==32
for ch in chapters:
    for sec in ch['sections']:assert len(sec['text'])>300 and sec['trap']
    for p in ch['problems']:assert math.isfinite(p['answer']) and p['solution'] and p['hint']

# Numerical answers recomputed from physical definitions, including the multi-step examples.
def answer(ch,i):return chapters[ch-1]['problems'][i-1]['answer']
independent=[(2,3,6*2**2-3),(3,3,math.hypot(3,4)),(5,3,1000*10**2/50),
 (7,1,math.sqrt(2*9.8*5)),(9,1,60*2*math.pi/60),(11,3,100*2/(1e-6*2e11)*1000),
 (13,2,math.sqrt(2*10*1e6)),(14,3,2*math.pi*math.sqrt(.98/9.8)),(16,1,10*math.log10(1e-6/1e-12))]
for ch,i,value in independent:assert math.isclose(answer(ch,i),value,rel_tol=1e-5),(ch,i,value)
spring=(9.8+math.sqrt(9.8**2+4*100*19.6))/(2*100)
assert math.isclose(spring,.494,abs_tol=.001)
assert math.isclose(500*340/(340-20),531.25)
mock_expected=[
 [math.degrees(math.acos(4/(3*math.sqrt(5)))),18**2/(2*.3*9.8),15*math.sqrt(40/9.8),
  3*(9.8+(5-3)*9.8/8),2*(2*9.8*(6-4)/2-9.8),math.sqrt(19),
  math.sqrt(2*(200*.15**2/2-.2*.5*9.8*.15)/.5),(.02*200/2)**2/(2*9.8),
  .5*(2/.5)*3**2,3*4**2/(4*9.8)],
 [2*math.pi*math.sqrt(2*1.2/(3*9.8)),(4**2-2**2)/(2*9.8),90*2**1.5,
  1/(1-.8**2)-1,math.hypot(.06,.8/8),10*.5**3,.020*80*math.pi,
  .005*(2*.8*125)**2,60+10*math.log10(.5),1000*(340+10)/(340-10)]]
for exam,expected in zip(mocks,mock_expected):
    assert len(exam['problems'])==10
    for i,(problem,value) in enumerate(zip(exam['problems'],expected)):
        assert math.isclose(problem['answer'],value,rel_tol=1e-5),(exam['id'],i,value)

for name in ['PHY1001-Study-Guide.pdf','PHY1001-Formula-Sheet.pdf']:
    pdf=PdfReader(ROOT/'notes'/name)
    assert len(pdf.pages)>0
    if 'Formula' in name:assert len(pdf.pages)==2
    text=''.join(p.extract_text() or '' for p in pdf.pages)
    assert 'PHY1001' in text
    assert '\ufffd' not in text
    print(name, len(pdf.pages),'pages,',len(text),'extracted characters')
print('OK: all links, 101 catalog entries, 16 chapters, numerical checks, PDF text.')
