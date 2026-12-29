"""Reproducible offline site, Markdown notes and print PDF from one curriculum."""
from pathlib import Path
import json, html, shutil, re
from curriculum import chapters, strategies, mocks
from homework_guides import homework_guides
from supplements import supplements
from catalog import ROOT

E=html.escape
def paragraphs(text):return ''.join('<p>'+E(x)+'</p>' for x in text.split('\n\n'))
def problem_html(p,key):
    return f'''<div class="problem" data-key="{key}" data-answer="{p['answer']}" data-tol="{p['tol']}">
    <p>{E(p['q'])}</p><div class="answer"><label>Ответ <input aria-label="Ответ на задачу {key}" type="text" inputmode="decimal" autocomplete="off" placeholder="Число"></label><span>{E(p['unit'])}</span><button class="check">Проверить</button></div>
    <p class="feedback" aria-live="polite"></p><details><summary>Подсказка</summary><p>{E(p['hint'])}</p></details><details><summary>Решение</summary><p>{E(p['solution'])}</p></details></div>'''
def chapter_html(ch):
    n=ch['n']; prereq=', '.join(f'<a href="#ch-{i}">{i:02}</a>' for i in ch['prereq']) or 'Можно начинать здесь'
    body=f'<article id="ch-{n}" class="view chapter" hidden><p class="eyebrow">CHAPTER {n:02} / 16 · {E(ch["en"])}</p><h1>{E(ch["title"])}</h1><p class="lead">{E(ch["lead"])}</p><div class="chapter-meta">Перед началом: {prereq} <a class="source-link" href="{source_url(n)}">Лекция ↗</a></div>'
    for i,sec in enumerate(ch['sections']):
        body+=f'<section class="theory" id="theory-{n}-{i}"><p class="section-label">{n:02}.{i+1:02} · ТЕОРИЯ</p><h2>{E(sec["title"])}</h2><div class="formula">{E(sec["formula"])}</div>{paragraphs(sec["text"])}<aside class="trap"><strong>На что обратить внимание</strong><p>{E(sec["trap"])}</p></aside></section>'
    if n==1:body+='<aside class="source-status"><strong>Дополнительные страницы лекции</strong><p><a href="#vectors-extra">Тройные произведения, градиент, дивергенция и ротор →</a>. Отдельные объяснения и 5 задач по pp. 61–64; в слайдах это материал для интересующихся.</p></aside>'
    body+='<section class="worked"><p class="section-label">РАЗОБРАННЫЙ ПРИМЕР</p><h2>От условия к ответу</h2><p>'+E(ch['example']['q'])+'</p><ol>'+''.join('<li>'+E(step)+'</li>' for step in ch['example']['steps'])+'</ol></section>'
    body+='<section><p class="section-label">ПРАКТИКА · АВТОРСКИЕ ЗАДАЧИ</p><h2>Попробуй самостоятельно</h2><p>Вводи число в указанных единицах. Допускается округление до 2%. g = 9.8 m/s², если не указано иное.</p>'
    for i,p in enumerate(ch['problems']):body+=problem_html(p,f'{n}-{i}')
    body+='</section><section><h2>Объясни своими словами</h2>'
    for q in ch['checks']:body+=f'<details class="concept"><summary>{E(q["q"])}</summary><p>{E(q["a"])}</p></details>'
    body+=f'''</section><section class="reflection"><h2>Закрепление</h2><label class="done-label"><input type="checkbox" data-done="{n}"> Я могу объяснить главу и решить задачи без подсказок</label><label for="note-{n}">Мои заметки и ошибки</label><textarea id="note-{n}" data-note="{n}" placeholder="Что я понял? Где ошибся? Что повторить?"></textarea><small>Сохраняется только в этом браузере. Можно экспортировать на главной.</small></section><nav class="chapter-nav">'''
    if n>1:body+=f'<a href="#ch-{n-1}">← Глава {n-1:02}</a>'
    if n<16:body+=f'<a href="#ch-{n+1}">Глава {n+1:02} →</a>'
    return body+'</nav></article>'
def source_url(n):
    r=next(r for r in materials if r['category']=='lectures' and r['name']==f'Chapter {n:02}.pdf')
    return '../'+r['path'] if r['status']=='parsed' else r['url']

materials=json.loads((ROOT/'source/materials.json').read_text(encoding='utf8'))
nav=''.join(f'<a href="#ch-{ch["n"]}" data-ch="{ch["n"]}"><span>{ch["n"]:02}</span>{E(ch["title"])}<i aria-hidden="true"></i></a>' for ch in chapters)
cards=''.join(f'<a class="topic-card" href="#ch-{ch["n"]}"><span>{ch["n"]:02} / {E(ch["en"])}</span><h3>{E(ch["title"])}</h3><p>{E(ch["lead"])}</p><b>Изучить →</b></a>' for ch in chapters)
strategy=''.join(f'<li><strong>{E(a)}</strong><p>{E(b)}</p></li>' for a,b in strategies)
mock_html=''
for exam in mocks:
    mock_html+=f'<section class="mock" id="mock-{exam["id"]}"><p class="eyebrow">{exam["minutes"]} MIN · 100 POINTS</p><h2>{E(exam["title"])}</h2><p>{E(exam["note"])}</p><div class="timer-row"><button data-start="{exam["id"]}" data-minutes="{exam["minutes"]}">Начать таймер</button><output id="timer-{exam["id"]}" aria-label="Оставшееся время">{exam["minutes"]}:00</output><button data-reset="{exam["id"]}" class="quiet">Сброс</button></div>'
    for i,p in enumerate(exam['problems']):
        mock_html+=f'<h3>Задача {i+1}</h3>'+problem_html(p,f'{exam["id"]}-{i}')
    mock_html+='<p class="muted">Рубрика для каждой задачи: модель и закон — 3; уравнения и ход решения — 4; число с единицами и проверка — 3. Баллы являются учебным ориентиром, не официальной схемой курса.</p></section>'

cat=''
labels={'lectures':'Лекции','homework':'Домашние задания','solutions':'Решения домашних заданий','exams':'Экзамены','information':'Информация','videos':'Видео из курса'}
for category,label in labels.items():
    cat+=f'<section><h2>{label}</h2><div class="material-list">'
    for r in materials:
        if r['category']!=category:continue
        link='../'+r['path'] if r['status']=='parsed' else r['url']
        status=f'Разобран · {r["pages"]} стр.' if r['status']=='parsed' else 'Blackboard · нужен вход'
        cat+=f'<div><a href="{E(link)}">{E(r["name"])}</a><span>{status}</span>'
        if r.get('parsed'):cat+=f'<a class="text-link" href="../{r["parsed"]}">JSON по страницам</a>'
        if r['path']=='materials/homework/HW-01.pdf':cat+='<a class="text-link" href="#hw-01">Разбор 10 задач →</a>'
        if r['path']=='materials/lectures/Chapter-01.pdf':cat+='<a class="text-link" href="#vectors-extra">Дополнительные темы →</a><a class="text-link" href="../parsed/Chapter-01-Visual-Notes.json">Сверка изображений pp. 61–64</a>'
        cat+='</div>'
    cat+='</div></section>'

homework_html=''
for guide in homework_guides:
    homework_html+=f'<article class="view chapter" id="{guide["id"]}" hidden><p class="eyebrow">COURSE HOMEWORK / CHAPTERS 01–03</p><h1>{E(guide["title"])}</h1><p class="lead">От исходной задачи к понятному решению.</p><aside class="source-status"><strong>Источник и статус</strong><p>{E(guide["note"])}</p></aside><div class="actions"><a class="button secondary" href="../{guide["source"]}">Оригинальное задание ↗</a><a class="button secondary" href="../notes/PHY1001-HW01-Guide.md">Разбор Markdown ↓</a><a class="button secondary" href="../notes/PHY1001-HW01-Guide.pdf">Разбор PDF ↓</a></div>'
    for p in guide['problems']:
        links=', '.join(f'<a href="#ch-{n}">{n:02}</a>' for n in p['chapters'])
        homework_html+=f'<section class="theory" id="{guide["id"]}-p{p["n"]}"><p class="section-label">HW01 · ЗАДАЧА {p["n"]:02} · ИСХОДНИК P. 1</p><h2>{E(p["title"])}</h2><p>{E(p["q"])}</p><p class="muted">Повторить теорию: {links}</p><details class="concept"><summary>Открыть пошаговое решение</summary><ol>'+''.join('<li>'+E(step)+'</li>' for step in p['steps'])+f'</ol><aside class="trap"><strong>Главная идея</strong><p>{E(p["takeaway"])}</p></aside></details></section>'
    homework_html+='<nav class="chapter-nav"><a href="#materials">← Каталог материалов</a><a href="#exam">Подготовка к экзаменам →</a></nav></article>'

supplement_html=''
for guide in supplements:
    supplement_html+=f'<article class="view chapter" id="{guide["id"]}" hidden><p class="eyebrow">OPTIONAL / CHAPTER 01 · PP. {E(guide["pages"])}</p><h1>{E(guide["title"])}</h1><aside class="source-status"><strong>Статус в лекции</strong><p>{E(guide["note"])}</p></aside><a href="../{guide["source"]}#page=61">Открыть исходные слайды ↗</a>'
    for i,sec in enumerate(guide['sections']):
        supplement_html+=f'<section class="theory" id="{guide["id"]}-s{i+1}"><h2>{E(sec["title"])}</h2><div class="formula">{E(sec["formula"])}</div>{paragraphs(sec["text"])}<aside class="trap"><strong>На что обратить внимание</strong><p>{E(sec["trap"])}</p></aside></section>'
    supplement_html+='<section><h2>Проверь понимание</h2><p>Здесь 5 авторских задач по дополнительному материалу. Они не входят в счётчик основных упражнений курса.</p>'
    for i,problem in enumerate(guide['problems']):supplement_html+=problem_html(problem,f'{guide["id"]}-{i}')
    supplement_html+='</section><nav class="chapter-nav"><a href="#ch-1">← Основная глава 01</a><a href="#materials">Каталог источников →</a></nav></article>'

template=(ROOT/'source/shell.html').read_text(encoding='utf8')
replacements={'NAV':nav,'CARDS':cards,'CHAPTERS':''.join(chapter_html(ch) for ch in chapters),
 'STRATEGY':strategy,'MOCKS':mock_html,'HOMEWORK':homework_html,'SUPPLEMENTS':supplement_html,'CATALOG':cat,'COUNT':str(len(materials)),
 'PARSED':str(sum(x['status']=='parsed' for x in materials)),
 'FLASHCARDS':json.dumps([dict(ch=ch['n'],**q) for ch in chapters for q in ch['checks']],ensure_ascii=False).replace('</','<\\/')}
for key,value in replacements.items():template=template.replace('{{'+key+'}}',value)
(ROOT/'site/index.html').write_text(template,encoding='utf8')
for name in ['style.css','app.js']:shutil.copyfile(ROOT/'source'/name,ROOT/'site'/name)

md=['# PHY1001 Mechanics — учебное пособие','Русские объяснения, English terms. Авторский материал по программе Lecture 1, p. 10.',
 '## Статус источников','Полностью извлечены Chapter 01 и HW01. Другие файлы пока представлены ссылками. Объяснения глав 2–16 составлены по программе, а не по полному тексту слайдов.',
 'Midterm: главы 1–10, предварительно (Lecture 1, p. 8: to be confirmed). Final: весь курс с акцентом на 10–16. Проверь более поздние объявления. Упражнения по главам и варианты авторские; разбор HW01 основан на сохранённом задании курса.',
 '## Метод решения']
for a,b in strategies:md+=['### '+a,b]
for ch in chapters:
    md+=['## '+str(ch['n'])+'. '+ch['title']+' / '+ch['en'],ch['lead']]
    for sec in ch['sections']:md+=['### '+sec['title'],sec['formula'],sec['text'],'**Внимание:** '+sec['trap']]
    md+=['### Разобранный пример',ch['example']['q']]+[f'{i+1}. {x}' for i,x in enumerate(ch['example']['steps'])]
    md+=['### Практика']
    for i,p in enumerate(ch['problems']):md +=[f'**{ch["n"]}.{i+1}.** '+p['q'],'Подсказка: '+p['hint'],'Решение: '+p['solution']]
    md+=['### Самопроверка']
    for q in ch['checks']:md +=['**'+q['q']+'**',q['a']]
hw_md=[]
for guide in homework_guides:
    section=['# '+guide['title'],guide['note'],'Исходник: '+guide['source']+', p. '+str(guide['source_page'])+'.']
    for p in guide['problems']:
        section+=['## '+str(p['n'])+'. '+p['title'],p['q']]+[f'{i+1}. {step}' for i,step in enumerate(p['steps'])]+['**Главная идея:** '+p['takeaway']]
    hw_md+=section
    (ROOT/'notes/PHY1001-HW01-Guide.md').write_text('\n\n'.join(section),encoding='utf8')
md+=['## Дополнительные страницы первой лекции']
for guide in supplements:
    md+=['### '+guide['title'],guide['note'],'Источник: '+guide['source']+', pp. '+guide['pages']+'.']
    for sec in guide['sections']:md+=['### '+sec['title'],sec['formula'],sec['text'],'**Внимание:** '+sec['trap']]
    for i,problem in enumerate(guide['problems']):md+=[f'**Дополнительно {i+1}.** '+problem['q'],'Решение: '+problem['solution']]
md+=['## Разбор сохранённых домашних заданий']+hw_md
md+=['## Авторские тренировочные варианты']
for exam in mocks:
    md+=['### '+exam['title'],exam['note']]
    for i,p in enumerate(exam['problems']):md+=[f'**{i+1}.** '+p['q'],'Решение: '+p['solution']]
(ROOT/'notes/PHY1001-Study-Guide.md').write_text('\n\n'.join(md),encoding='utf8')
(ROOT/'source/course-data.json').write_text(json.dumps(dict(chapters=chapters,strategies=strategies,mocks=mocks,homework_guides=homework_guides,supplements=supplements),ensure_ascii=False,indent=2),encoding='utf8')
visual_notes=dict(source='materials/lectures/Chapter-01.pdf',method='manual visual review of the locally available PDF; formula and topic notes, not OCR',
 context=dict(page=61,note='Additional Information, marked for interested students'),
 entries=[dict(page=sec['source_page'],topic=sec['title'],formula=sec['formula']) for sec in supplements[0]['sections']])
(ROOT/'parsed/Chapter-01-Visual-Notes.json').write_text(json.dumps(visual_notes,ensure_ascii=False,indent=2),encoding='utf8')
print('Built:',len(chapters),'chapters,',sum(len(ch['sections']) for ch in chapters),'theory blocks,',sum(len(ch['problems']) for ch in chapters),'problems.')
