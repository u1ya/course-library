from pathlib import Path
import re,json,html,subprocess
chunks=[Path(n).read_text(encoding='utf8').strip() for n in ['cheatsheet.md','cheatsheet-spectral.md','cheatsheet-sample.md']]
text='\n\n'.join(chunks)
Path('../MAT2040-Final-Cheat-Sheet.md').write_text(text+'\n',encoding='utf8')
formulas=list(dict.fromkeys(re.findall(r'\$([^$]+)\$',text)))
Path('cheat-formulas.json').write_text(json.dumps(formulas),encoding='utf8')
subprocess.run(['node','render_cheat_math.cjs'],check=True)
math=json.loads(Path('cheat-math.json').read_text(encoding='utf8'))
def inline(s):
 def plainmath(part):
  return ''.join(math[v[1:-1]] if v.startswith('$') else html.escape(v) for v in re.split(r'(\$[^$]+\$)',part))
 return ''.join('<strong>'+plainmath(p[2:-2])+'</strong>' if p.startswith('**') else plainmath(p) for p in re.split(r'(\*\*.*?\*\*)',s))
def blocks(s):
 out=[]
 for block in re.split(r'\n\s*\n',s.strip()):
  if all(line.startswith('- ') for line in block.splitlines()):
   out.append('<ul>'+''.join('<li>'+inline(line[2:])+'</li>' for line in block.splitlines())+'</ul>')
  else:out.append('<p>'+inline(block)+'</p>')
 return ''.join(out)
chapters=[]
navigation=[]
for i,part in enumerate(re.split(r'^# ',text,flags=re.M)[1:]):
 intro,*units=re.split(r'^## ',part.strip(),flags=re.M)
 title,*paras=intro.splitlines()
 title=title.strip()
 navigation.append(f'<a href="#topic-{i}" onclick="clearSearch()">{html.escape(title)}</a>')
 body=[]
 for unit in units:
  heading,*lines=unit.strip().splitlines()
  body.append('<section class="unit"><h3>'+html.escape(heading)+'</h3>'+blocks('\n'.join(lines))+'</section>')
 chapters.append(f'<article class="chapter {"sample" if i==16 else ""}" id="topic-{i}"><header><span class="tag">MAT2040 · FINAL PREP</span><h2>{html.escape(title)}</h2>{blocks(chr(10).join(paras)) if paras else ""}</header><div class="chapter-body">{"".join(body)}</div></article>')
ref=Path('../../Telegram Desktop/Calc1-Ace-MAT1001-Prep.html').read_text(encoding='utf8')
fontcss=re.search(r'<style>([\s\S]*?)</style>',ref)[0]
template=Path('cheat-template.html').read_text(encoding='utf8')
result=template.replace('<!--math-css-->',fontcss).replace('<!--navigation-->',''.join(navigation)).replace('<!--chapters-->',''.join(chapters))
Path('../MAT2040-Final-Cheat-Sheet.html').write_text(result,encoding='utf8')
print('Chapters',len(chapters),'Words',len(text.split()),'Characters',len(text),'HTML bytes',len(result.encode()))

