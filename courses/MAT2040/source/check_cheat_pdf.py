from pathlib import Path
import re,json
import pypdfium2 as pdf
from PIL import Image,ImageDraw
root=Path(__file__).resolve().parent.parent
path=root/'output/pdf/MAT2040-Final-Cheat-Sheet.pdf'
doc=pdf.PdfDocument(path)
checks=root/'tmp/pdfs/cheat-checks'
checks.mkdir(parents=True,exist_ok=True)
texts=[p.get_textpage().get_text_range() for p in doc]
normalized=re.sub(r'\s+',' ',''.join(texts))
required=['Final problem-solving map','Linear Systems','Matrix Algebra','Elementary Matrices','Linear Independence','Vector Spaces','Fundamental Spaces','Determinants','Linear Transformations','Matrix Representation','Inner Products','Least Squares','Eigenvalues','Spectral Theorem','Quadratic Forms','Proof Toolkit','Sample Final','Last Review','Q1','Q2','Q3(a)','Q3(b)','Q4','Q5','Q6','Q7','Q8','Q9(a)','Q9(b)','Q10','Q11']
missing=[s for s in required if s not in normalized]
print('PAGES',len(doc),'MISSING',missing)
sizes=[]
for i,p in enumerate(doc):
 im=p.render(scale=1.4).to_pil()
 im.save(checks/f'page-{i+1:02d}.png')
 sizes.append(im.size)
for k in range((len(doc)+3)//4):
 sheet=Image.new('RGB',(1200,1700),'#d9d9d9')
 for j in range(4):
  i=4*k+j
  if i>=len(doc):break
  im=Image.open(checks/f'page-{i+1:02d}.png')
  im.thumbnail((580,815))
  x,y=(j%2)*600+10,(j//2)*850+24
  sheet.paste(im,(x,y))
  ImageDraw.Draw(sheet).text((x,y-18),f'PAGE {i+1}',fill='black')
 sheet.save(checks/f'contact-{k+1}.jpg')
print('RENDERED',len(doc),'PDF_BYTES',path.stat().st_size)
assert not missing,missing
assert all(len(t)>100 for t in texts)

