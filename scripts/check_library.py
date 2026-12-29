from pathlib import Path
import json,re
from urllib.parse import unquote,urlsplit
r=Path(__file__).resolve().parent.parent
missing=[]
for name in ['index.html','courses/MAT2040/index.html','courses/MAT1001/index.html','courses/PHY1001/index.html']:
 p=r/name
 for link in re.findall(r'(?:href|src)="([^"#]+)"',p.read_text(encoding='utf8')):
  if urlsplit(link).scheme or link.startswith('//'):continue
  if not (p.parent/unquote(link)).exists():missing.append((name,link))
records=json.loads((r/'courses/MAT2040/source/materials.json').read_text(encoding='utf8'))
assert len([x for x in records if x['category']=='lectures'])==24
for x in records:assert (r/'courses/MAT2040'/x['path']).is_file(),x
for course in ['MAT1001','MAT2040','PHY1001']:assert (r/'courses'/course/'site/index.html').is_file()
assert not missing,missing
print('OK: three courses, landing links,',len(records),'MAT2040 PDFs')
