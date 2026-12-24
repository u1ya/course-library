from pathlib import Path
app=Path('app.js').read_text(encoding='utf8')
start=app.index('function notes(){')
end=app.index('\nfunction library()',start)
replacement=Path('notes-ui.js').read_text(encoding='utf8')
app=app[:start]+replacement+'\n'+app[end:]
app=app.replace("t.en+t.a+t.b,","t.en+t.a+t.b+D.notes[t.w-1],")
Path('app.js').write_text(app,encoding='utf8')
site=Path('site.html').read_text(encoding='utf8')
css=Path('notes.css').read_text(encoding='utf8')
site=site.replace('</head>','<style>\n'+css+'\n</style></head>')
Path('site.html').write_text(site,encoding='utf8')
