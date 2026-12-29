"""Extract locally available course PDFs, page by page; never invent missing text.
Install pypdf if needed. Put additional originals at paths in materials.json and rerun.
"""
import json, logging, hashlib
from pathlib import Path
from pypdf import PdfReader
from catalog import ROOT, records, write
logging.getLogger('pypdf').setLevel(logging.ERROR)
out=ROOT/'parsed'
out.mkdir(exist_ok=True)
for r in records:
    p=ROOT/r['path'] if r['path'] else None
    if not p or not p.is_file() or p.suffix.lower()!='.pdf':continue
    reader=PdfReader(p)
    pages=[{'page':i+1,'text':page.extract_text() or ''} for i,page in enumerate(reader.pages)]
    data={'name':r['name'],'source':r['url'],'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'pages':pages}
    stem=p.stem
    (out/(stem+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf8')
    (out/(stem+'.md')).write_text('# '+r['name']+'\n\n'+'\n\n'.join(f'## Page {x["page"]}\n\n{x["text"]}' for x in pages),encoding='utf8')
    r.update(status='parsed',pages=len(pages),parsed=f'parsed/{stem}.json',sha256=data['sha256'])
write()
print('Parsed',sum(r['status']=='parsed' for r in records),'PDF files; catalog:',len(records),'items.')
