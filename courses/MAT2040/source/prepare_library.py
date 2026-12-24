"""Assemble a portable multi-course library from the finished course projects."""
from pathlib import Path
import json, re, shutil, hashlib, html, ast
from urllib.parse import quote

root=Path(__file__).resolve().parent.parent
out=root/'course-library'
out.mkdir(exist_ok=True)
def write(path,text):
 p=out/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text,encoding='utf8')
def copy(src,dst):
 p=out/dst;p.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,p)

# Reuse the complete, already portable Calculus edition, not an older snapshot.
calc=root.parent/'MAT1001/github-repo'
for p in calc.rglob('*'):
 rel=p.relative_to(calc)
 if p.is_file() and not any(x.startswith('.') for x in rel.parts):
  copy(p,Path('courses/MAT1001')/rel)

base=Path('courses/MAT2040'); src=root/'source'
for name in ['MAT2040-Notes.md','MAT2040-Final-Cheat-Sheet.md','MAT2040-Final-Cheat-Sheet.html']:
 copy(root/name,base/'notes'/name)
copy(root/'output/pdf/MAT2040-Final-Cheat-Sheet.pdf',base/'notes/MAT2040-Final-Cheat-Sheet.pdf')
for p in src.iterdir():
 if p.is_file():copy(p,base/'source'/p.name)
shutil.copytree(src/'cache',out/base/'site/assets',dirs_exist_ok=True)

tree=ast.parse((src/'source.py').read_text(encoding='utf8'))
idtext=next(n.value.func.value.value for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='ids' for t in n.targets))
ids=idtext.split()
texts=json.loads((src/'pages.json').read_text(encoding='utf8'))
names=['Linear systems I','REF and RREF','Matrix algebra','Matrix inverse I','Matrix inverse II','LU decomposition','Vectors','Vector spaces I','Vector spaces II','Basis','Null and column space','Row space','Determinants I','Determinants II','Leibniz formula','Linear transformations I','Matrix representation','Orthogonality I','Direct sums and projections','Inner products','Gram-Schmidt and QR','Eigenvalues','Diagonalization','Quadratic forms']
records=[];pdfpaths=[]
for i,key in enumerate(ids):
 if i<16:
  number=i//2+1 if i<14 else i-6
  label=f'Assignment {number:02d}'+(' - Solutions' if i<14 and i%2 else '')
  group='assignments'
 elif i<39:
  number=int(re.search(r'Tutorial\s+(\d+)',texts[i][0]).group(1))
  solution=i in [17,19,21,23,24,27,28,31,33,35,37]
  label=f'Tutorial {number:02d}'+(' - Solutions' if solution else '')
  group='tutorials'
 else:
  label=f'Lecture {i-38:02d} - {names[i-39]}'
  group='lectures'
 filename=label.replace(' ','-')+'.pdf'
 dst=base/'materials'/group/filename
 original=src/'pdf'/f'xid-{key}_1.pdf'
 copy(original,dst)
 rel=str(dst.relative_to(base)).replace('\\','/')
 pdfpaths.append('../'+rel)
 records.append(dict(title=label,category=group,path=rel,original=f'xid-{key}_1.pdf',pages=len(texts[i]),sha256=hashlib.sha256(original.read_bytes()).hexdigest()))

# The original uploaded sample final, other MAT2040 PDFs, and the reference HTML.
uploaded=Path(r'C:/Users/Ulugb/Downloads/Telegram Desktop')
seen={r['sha256'] for r in records}
for p in sorted(uploaded.glob('MAT2040*.pdf')):
 digest=hashlib.sha256(p.read_bytes()).hexdigest()
 if digest in seen:continue
 seen.add(digest)
 group='exams' if 'sample' in p.name else 'additional'
 dst=base/'materials'/group/p.name
 copy(p,dst)
 records.append(dict(title=p.stem,category=group,path=str(dst.relative_to(base)).replace('\\','/'),original=p.name,sha256=digest))
copy(uploaded/'Calc1-Ace-MAT1001-Prep.html',Path('courses/MAT1001/reference/Calc1-Ace-MAT1001-Prep.html'))

# Keep the original shell and fonts, replace embedded course binaries by local URLs.
full=(root/'MAT2040.html').read_text(encoding='utf8')
scripts=list(re.finditer(r'<script[^>]*>(.*?)</script>',full,re.S))
course=next(m for m in scripts if m.group(1).lstrip().startswith('const D='))
raw=course.group(1).strip()[len('const D='):]
data,end=json.JSONDecoder().raw_decode(raw)
images={p.stem:'assets/'+p.name for p in (out/base/'site/assets').glob('*.webp')}
def js(v):return json.dumps(v,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
newcourse='<script>const D='+js(data)+',images='+js(images)+',pdfs='+js(pdfpaths)+';</script>'
full=full[:course.start()]+newcourse+full[course.end():]
full=full.replace('src="data:image/webp;base64,${images[key]}"','src="${images[key]}" loading="lazy"')
full=full.replace("let url=URL.createObjectURL(new Blob([Uint8Array.from(atob(pdfs[i]),c=>c.charCodeAt(0))],{type:'application/pdf'})),a=document.createElement('a')","let url=pdfs[i],a=document.createElement('a')")
full=full.replace('setTimeout(()=>URL.revokeObjectURL(url),30000)','')
full=full.replace('Все встроены в HTML.','Все доступны в библиотеке.')
write(base/'site/index.html',full)
write(base/'source/materials.json',json.dumps(records,ensure_ascii=False,indent=2))

css='''*{box-sizing:border-box}body{margin:0;background:#f5f6f0;color:#183c32;font:16px/1.6 system-ui,sans-serif}main{max-width:1100px;margin:auto;padding:64px 24px}h1{font-size:clamp(38px,6vw,68px);line-height:1.1;letter-spacing:-2px}h2{margin-top:42px}a{color:#17664e;text-underline-offset:4px}nav{display:flex;gap:12px;flex-wrap:wrap}.button{display:inline-block;padding:12px 18px;border:1px solid #b5c9bc;border-radius:10px;background:white;text-decoration:none}.primary{background:#184f3c;color:white}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:22px;margin:30px 0}article{background:white;padding:28px;border:1px solid #d6e1d7;border-radius:18px}small,.muted{color:#61716b}li{margin:8px 0}input{padding:14px;width:100%;font:inherit;border:1px solid #b5c9bc;border-radius:10px}.tag{font-size:13px;text-transform:uppercase;letter-spacing:2px}footer{border-top:1px solid #d6e1d7;margin-top:60px;padding-top:20px}'''
def page(title,content,prefix):
 return '<!doctype html><html lang="ru"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+title+'</title><link rel="stylesheet" href="'+prefix+'assets/library.css"><main>'+content+'<footer>Course Library · English terms, русские пояснения · <a href="https://github.com/u1ya/course-library">GitHub</a></footer></main></html>'
write('assets/library.css',css)
write('index.html',page('Course Library','''<p class="tag">CUHK-Shenzhen · Study collection</p><h1>Все материалы.<br>По курсам.</h1><p>Конспекты, теоремы, практика и оригинальные материалы в одной библиотеке.</p><div class="grid"><article><small>MAT2040</small><h2>Linear Algebra</h2><p>14 тем, Assignments, Tutorial slides и Lecture notes. Шпаргалка с доказательствами и разбором sample final.</p><a class="button primary" href="courses/MAT2040/">Открыть курс →</a></article><article><small>MAT1001</small><h2>Calculus</h2><p>48 разделов, каталог теорем, домашние задания и Finals 2022–2025.</p><a class="button primary" href="courses/MAT1001/">Открыть курс →</a></article></div><h2>Как пользоваться</h2><p>Выбери курс, затем открой учебный сайт или скачай нужный файл. Для работы без интернета скачай ZIP репозитория, распакуй и открой этот index.html.</p>''',''))

groupnames={'lectures':'Lecture notes','assignments':'Assignments','tutorials':'Tutorial slides','exams':'Sample exams','additional':'Additional uploaded materials'}
catalog=''
for group,title in groupnames.items():
 catalog+='<section><h2>'+title+'</h2><ul>'
 for item in records:
  if item['category']==group:
   catalog+='<li data-item><a href="'+quote(item['path'])+'">'+html.escape(item['title'])+'</a></li>'
 catalog+='</ul></section>'
write(base/'index.html',page('MAT2040 · Linear Algebra','''<a href="../../">← Все курсы</a><p class="tag">MAT2040</p><h1>Linear Algebra</h1><p>English mathematical terms, подробные пояснения на русском.</p><nav><a class="button primary" href="site/">Учебный сайт</a><a class="button" href="notes/MAT2040-Final-Cheat-Sheet.html">Шпаргалка онлайн</a><a class="button" href="notes/MAT2040-Final-Cheat-Sheet.pdf">Скачать PDF</a><a class="button" href="notes/MAT2040-Notes.md">Конспекты Markdown</a></nav><h2>Исходные материалы</h2><p>24 lecture chapters, 9 assignments и доступные решения, tutorials 1–11 и 13. Tutorial 12 отсутствует в исходной подборке.</p><input type="search" id="search" placeholder="Найти: eigenvalues, Assignment 5, Tutorial 9…" aria-label="Поиск материалов">'''+catalog+'''<script>document.getElementById('search').addEventListener('input',e=>{const q=e.target.value.toLowerCase();document.querySelectorAll('[data-item]').forEach(x=>x.hidden=!x.textContent.toLowerCase().includes(q))})</script>''','../../'))
write('courses/MAT1001/index.html',page('MAT1001 · Calculus','''<a href="../../">← Все курсы</a><p class="tag">MAT1001</p><h1>Calculus</h1><p>48 разделов курса, 71 карточка теорем и правил, оригинальные формулировки и Finals 2022–2025.</p><nav><a class="button primary" href="site/">Учебный сайт</a><a class="button" href="MAT1001-Notes.md">Конспекты</a><a class="button" href="MAT1001-Theorems.md">Теоремы и доказательства</a><a class="button" href="STATEMENT-COVERAGE.md">Покрытие материала</a></nav><h2>Материалы</h2><p>Оригинальные страницы учебника, условия домашних заданий и экзамены доступны внутри учебного сайта. Папка site/assets содержит отдельные исходные файлы.</p><p><a href="reference/Calc1-Ace-MAT1001-Prep.html">Ранее предоставленный сайт для подготовки к MAT1001</a></p>''','../../'))

links='\n'.join(f"- [{r['title']}]({quote(r['path'])})" for r in records)
write(base/'README.md','''# MAT2040 · Linear Algebra

[Открыть курс](index.html) · [Учебный сайт](site/index.html) · [Шпаргалка PDF](notes/MAT2040-Final-Cheat-Sheet.pdf) · [Шпаргалка HTML](notes/MAT2040-Final-Cheat-Sheet.html) · [Конспекты](notes/MAT2040-Notes.md)

14 тем курса. English terms, theorem names и русские пояснения. Шпаргалка: формулы, теоремы, доказательства, алгоритмы и все 11 задач sample final от 20 December 2023.

## Оригинальные материалы

63 PDF из исходного курса: 24 lecture chapters, 16 файлов Assignments (9 заданий и 7 решений), 23 файла Tutorial slides. В предоставленной подборке нет Tutorial 12; решения Assignments 8 и 9 отсутствуют. Дополнительные загруженные PDF также сохранены; точные дубликаты объединены.

'''+links+'''

## Формат и сборка

`site/` — готовый сайт, `notes/` — конспекты и шпаргалка, `materials/` — оригинальные PDF с понятными названиями, `source/` — исходники и индекс с SHA-256. Изображения находятся в `site/assets/`.

`python source/build_site.py` пересобирает сайт из локальных файлов. Копия исходных скриптов создания конспектов сохранена; их исторические пути к рабочему проекту могут требовать настройки. Для PDF нужен Tectonic и Arial, для проверки — pypdfium2 и Pillow.
''')

# A portable build entry point; shell includes bundled KaTeX and fonts.
htmlout=full
scripts=list(re.finditer(r'<script[^>]*>(.*?)</script>',htmlout,re.S))
course=next(m for m in scripts if m.group(1).lstrip().startswith('const D='))
app=scripts[-1].group(1)
shell=htmlout[:course.start()]+'<!-- COURSE_DATA -->\n<!-- APPLICATION -->'+htmlout[scripts[-1].end():]
write(base/'source/shell.html',shell)
write(base/'source/course-data.json',json.dumps(data,ensure_ascii=False))
write(base/'source/web-app.js',app)
write(base/'source/pdf-paths.json',json.dumps(pdfpaths))
write(base/'source/build_site.py','''from pathlib import Path
import json
r=Path(__file__).resolve().parent.parent;s=r/'source'
def js(v):return json.dumps(v,ensure_ascii=False,separators=(',',':')).replace('</','<\\\\/')
data=json.loads((s/'course-data.json').read_text(encoding='utf8'))
images={p.stem:'assets/'+p.name for p in (r/'site/assets').glob('*.webp')}
pdfs=json.loads((s/'pdf-paths.json').read_text())
payload='<script>const D='+js(data)+',images='+js(images)+',pdfs='+js(pdfs)+';</script>'
doc=(s/'shell.html').read_text(encoding='utf8').replace('<!-- COURSE_DATA -->',payload).replace('<!-- APPLICATION -->','<script>'+ (s/'web-app.js').read_text(encoding='utf8')+'</script>')
(r/'site/index.html').write_text(doc,encoding='utf8')
print('Built MAT2040 site')
''')
write('README.md','''# Course Library

Общая библиотека курсов CUHK-Shenzhen. English mathematical terms и пояснения на русском.

**[Открыть библиотеку онлайн](https://u1ya.github.io/course-library/)**

| Курс | Материалы | Быстрые ссылки |
| --- | --- | --- |
| [MAT2040 · Linear Algebra](courses/MAT2040/) | 14 тем, 24 lecture chapters, assignments, tutorials, sample exams | [Сайт](https://u1ya.github.io/course-library/courses/MAT2040/site/) · [Шпаргалка PDF](courses/MAT2040/notes/MAT2040-Final-Cheat-Sheet.pdf) · [Конспекты](courses/MAT2040/notes/MAT2040-Notes.md) |
| [MAT1001 · Calculus](courses/MAT1001/) | 48 разделов, теоремы, практика, Finals 2022–2025 | [Сайт](https://u1ya.github.io/course-library/courses/MAT1001/site/) · [Конспекты](courses/MAT1001/MAT1001-Notes.md) · [Теоремы](courses/MAT1001/MAT1001-Theorems.md) |

## Открыть и поделиться

Онлайн: главная страница библиотеки ведёт к каждому курсу. GitHub показывает PDF и Markdown; HTML-сайты открываются через GitHub Pages.

Без интернета: **Code → Download ZIP**, распаковать, открыть `index.html`. Прогресс и черновики сохраняются локально в браузере. Если браузер ограничивает локальные файлы: `python -m http.server 8000`, затем http://localhost:8000.

## Структура

`courses/<COURSE>/` — отдельная папка курса с README, готовым сайтом, материалами и исходниками. Общая главная страница находится в `index.html`. Для добавления нового курса скопируй эту структуру и добавь карточку на главную и строку в таблицу.

## Сборка и публикация

- `python courses/MAT2040/source/build_site.py`
- `python courses/MAT1001/source/build_site.py`
- `python scripts/check_library.py` проверяет ссылки и наличие материалов.
- Для GitHub Pages выбери Settings → Pages → Deploy from a branch → `main`, `/ (root)`. Файл `.nojekyll` уже добавлен.

Библиотека сохраняет предоставленные материалы; отсутствующие исходники не реконструируются. Учебник, задания, slides и экзамены сохраняют права их авторов; общая лицензия на сторонние материалы не назначается. Это студенческий учебный проект, не официальный ресурс университета.
''')
write('.gitignore','__pycache__/\n*.pyc\n.env\n.env.*\n.test-output/\n.DS_Store\nThumbs.db\n')
write('.nojekyll','')
write('scripts/check_library.py','''from pathlib import Path
import json,re
from urllib.parse import unquote,urlsplit
r=Path(__file__).resolve().parent.parent
missing=[]
for name in ['index.html','courses/MAT2040/index.html','courses/MAT1001/index.html']:
 p=r/name
 for link in re.findall(r'(?:href|src)="([^"#]+)"',p.read_text(encoding='utf8')):
  if urlsplit(link).scheme or link.startswith('//'):continue
  if not (p.parent/unquote(link)).exists():missing.append((name,link))
records=json.loads((r/'courses/MAT2040/source/materials.json').read_text(encoding='utf8'))
assert len([x for x in records if x['category']=='lectures'])==24
for x in records:assert (r/'courses/MAT2040'/x['path']).is_file(),x
for course in ['MAT1001','MAT2040']:assert (r/'courses'/course/'site/index.html').is_file()
assert not missing,missing
print('OK: both courses, landing links,',len(records),'MAT2040 PDFs')
''')
files=[p for p in out.rglob('*') if p.is_file() and '.git' not in p.parts]
assert max(p.stat().st_size for p in files)<100*1024*1024
print('Prepared',len(files),'files,',sum(p.stat().st_size for p in files),'bytes; MAT2040 PDFs',len(records))
