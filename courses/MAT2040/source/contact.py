from pathlib import Path
from PIL import Image,ImageDraw
root=Path('source/cache')
out=Path('source/checks/full')
out.mkdir(exist_ok=True)
for i in range(39,63):
 files=sorted(root.glob(str(i)+'-*.webp'),key=lambda p:int(p.stem.split('-')[1]))
 sheet=Image.new('RGB',(1040,3*760),'#eee')
 for j,p in enumerate(files):
  im=Image.open(p)
  im.thumbnail((520,745))
  sheet.paste(im,((j%2)*520,(j//2)*760))
  ImageDraw.Draw(sheet).text(((j%2)*520+5,(j//2)*760),f'Ch {i-38} / p {j+1}',fill='red')
 sheet.crop((0,0,1040,((len(files)+1)//2)*760)).save(out/f'{i-38}.jpg')
