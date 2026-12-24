from source import *
from pathlib import Path
from base64 import b64encode
from io import BytesIO
def enc(a):return b64encode(a).decode()
pages,marks=json.load(open('index.json'))
names=['Linear systems I','REF & RREF','Matrix algebra','Matrix inverse I','Matrix inverse II','LU decomposition','Vectors','Vector spaces I','Vector spaces II','Basis','Null & column space','Row space','Determinants I','Determinants II','Leibniz formula','Linear transformations I','Matrix representation','Orthogonality I','Direct sums & projections','Inner products','Gram–Schmidt & QR','Eigenvalues','Diagonalization','Quadratic forms']
chap=[1,1,2,3,3,3,4,5,5,5,6,6,7,8,7,8,9,10,11,11,12,12,13,14]
sets=[]
for k,i in enumerate([0,2,4,6,8,10,12,14,15,16,18,20,22,25,26,29,30,32,34,36,38]):
 n=k+1 if k<9 else k-8 if k<20 else 13
 a=None if i in [14,15,38] else i-1 if i in [25,29] else i+1
 title=('Assignment ' if k<9 else 'Tutorial ')+str(n)
 w=[1,3,4,6,7,9,11,12,13,1,2,3,4,5,6,6,7,9,10,11,14][k]
 count=len(marks[i])
 if a:assert set(marks[i])==set(marks[a])
 weeks={0:[1]*8+[2]*4,2:[2]*6+[3]*7,4:[3]*3+[4]*5+[5]*10,6:[5]*4+[6]*10,8:[7]*3+[8]+[7]*12,10:[8]*7+[9]*7,12:[10]*8+[11]*5+[10]*2,14:[11]*4+[12]*14,15:[13]*6+[14]*7,29:[6,6,6,5,3],30:[7,7,7,8],34:[10]*4+[11],36:[10,10,11,12,12],38:[13,13,14,14,14]}.get(i,[w]*count)
 weeks={0:[1]*8+[2,1,2,3],2:[2,2,3,3,2,2]+[3]*7,6:[5]*3+[6]*11,8:[7]*3+[8]+[7]*7+[8,7,7,7,8],12:[10]*8+[11]*3+[10]*4,29:[7,7,7,5,3]}.get(i,weeks)
 assert len(weeks)==count,(i,count)
 sets.append(dict(title=title,i=i,a=a,weeks=weeks))
 if i>=16:continue
 f=doc(i)
 pos=[]
 for j,p in enumerate(f):
  t=p.get_textpage()
  it=t.search('Question ')
  while (r:=it.get_next()):
   x,y,_,z=t.get_charbox(r[0])
   num=t.get_text_range(r[0]+9,2).strip('. ')
   if 0<x<100 and 0<z<p.get_height() and num.isdigit() and int(num)==len(pos)+1 and marks[i][num]==j:
    pos.append((j,1-z/p.get_height()))
 if i==4:pos[0]=(0,.457);pos[1]=(0,.636)
 assert len(pos)==count
 for h,(j,y) in enumerate(pos):
  file=Path(f'cache/q{i}-{h+1}.webp')
  if file.exists() and (i,h+1) not in [(0,8),(8,15),(8,16)]:continue
  end,bottom=pos[h+1] if h+1<count else (len(f)-1,.934)
  pieces=[]
  for u in range(j,end+1):
   lo=y-.012 if u==j else .072
   hi=bottom-.008 if u==end else .932
   if (i,h+1,u)==(0,8,2):lo=.617
   if (i,h+1,u)==(8,15,3):hi=.844
   if (i,h+1,u)==(8,16,3):lo=.844
   if hi-lo<.022:continue
   im=Image.open(f'cache/{i}-{u}.webp')
   im=im.crop((120,int(lo*im.height),1160,int(hi*im.height)))
   box=im.convert('L').point(lambda x:255 if x<145 else 0).getbbox()
   if box:pieces.append(im.crop((0,max(0,box[1]-10),1040,min(im.height,box[3]+10))))
  image=Image.new('RGB',(1040,sum(p.height+8 for p in pieces)+16),'white')
  y0=8
  for p in pieces:image.paste(p,(0,y0));y0+=p.height+8
  image.save(file,quality=92)
  assert image.height>35
ref=Path('../../Telegram Desktop/Calc1-Ace-MAT1001-Prep.html').read_text(encoding='utf8').splitlines()
base=Path('site.html').read_text(encoding='utf8')
data=dict(pages=pages,marks=marks,names=names,chap=chap,sets=sets,study=Path('study.txt').read_text(encoding='utf8'),keys=Path('keys.txt').read_text(encoding='utf8').splitlines())
data['study']+='\n'+Path('advanced.txt').read_text(encoding='utf8')
notes_text='\n\n'.join(Path(name).read_text(encoding='utf8').strip() for name in ['notes.md','notes-middle.md','notes-advanced.md','notes-final.md'])
data['notes']=[part.strip() for part in re.split(r'^# Week \d+ · ',notes_text,flags=re.M)[1:]]
assert len(data['notes'])==14
Path('../MAT2040-Notes.md').write_text(notes_text+'\n',encoding='utf8')
base=base.replace('/*app*/',Path('app.js').read_text(encoding='utf8'))
images={p.stem:enc(p.read_bytes()) for p in Path('cache').glob('*.webp')}
pdfs=[enc(Path('pdf/xid-'+id+'_1.pdf').read_bytes()) for id in ids]
def js(d):return json.dumps(d,ensure_ascii=False).replace('</','<\\/')
html=base.replace('<!--math-->','\n'.join(ref[6:10]+ref[599:602])).replace('/*course*/','const D='+js(data)+',images='+js(images)+',pdfs='+js(pdfs)+';')
Path('../MAT2040.html').write_text(html,encoding='utf8')
print(len(html),len(images),sum(len(x['weeks']) for x in sets),len(data['keys']))


