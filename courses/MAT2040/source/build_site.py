from pathlib import Path
import json
r=Path(__file__).resolve().parent.parent;s=r/'source'
def js(v):return json.dumps(v,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
data=json.loads((s/'course-data.json').read_text(encoding='utf8'))
images={p.stem:'assets/'+p.name for p in (r/'site/assets').glob('*.webp')}
pdfs=json.loads((s/'pdf-paths.json').read_text())
payload='<script>const D='+js(data)+',images='+js(images)+',pdfs='+js(pdfs)+';</script>'
doc=(s/'shell.html').read_text(encoding='utf8').replace('<!-- COURSE_DATA -->',payload).replace('<!-- APPLICATION -->','<script>'+ (s/'web-app.js').read_text(encoding='utf8')+'</script>')
(r/'site/index.html').write_text(doc,encoding='utf8')
print('Built MAT2040 site')
