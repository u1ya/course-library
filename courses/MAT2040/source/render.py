from source import *
from pathlib import Path
Path('cache').mkdir(exist_ok=True)
pages=[]; marks=[]
for i in range(63):
 f=doc(i)
 rows=[];m={}
 for j in range(len(f)):
  p=f[j];t=p.get_textpage()
  s=t.get_text_bounded()
  if i<39:
   for match in re.finditer(r'(?m)^Question\s*(\d+)',s):
    n=int(match[1])
    if i>=16 and match.start()>10:continue
    if n not in m:m[n]=j
  rows.append(' '.join(s.split())[:4500])
  dest=Path(f'cache/{i}-{j}.webp')
  if not dest.exists():
   im=p.render(scale=(1560 if i>=39 else 1280)/p.get_width()).to_pil()
   im.save(dest,quality=85,method=2)
 if i==4:m=dict(enumerate([0]*4+[1]*3+[2]*6+[3]*5,1))
 if i==5:m=dict(enumerate([0,0,2,2,3,3,4,5,5,7,7,8,9,9,10,11,11,12],1))
 pages.append(rows);marks.append(m)
 print(i,list(m.values()),flush=True)
Path('index.json').write_text(json.dumps([pages,marks]))
