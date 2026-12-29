"""Generate and render printable guides. Requires reportlab, pypdfium2 and Pillow."""
from pathlib import Path
from xml.sax.saxutils import escape
import re, math
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, KeepTogether, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from curriculum import chapters, strategies, mocks
from homework_guides import homework_guides
from supplements import supplements
from catalog import ROOT

FONTROOT=Path('C:/Windows/Fonts')
for name,file in [('Study','segoeui.ttf'),('StudyBold','segoeuib.ttf'),('Symbols','seguisym.ttf')]:
    pdfmetrics.registerFont(TTFont(name,str(FONTROOT/file)))
pdfmetrics.registerFontFamily('Study',normal='Study',bold='StudyBold',italic='Study',boldItalic='StudyBold')
ink=colors.HexColor('#19353f');rust=colors.HexColor('#b65836');sage=colors.HexColor('#eaf0e4')
styles={
 'body':ParagraphStyle('body',fontName='Study',fontSize=10.2,leading=16.4,spaceAfter=9,textColor=ink),
 'title':ParagraphStyle('title',fontName='StudyBold',fontSize=32,leading=38,spaceAfter=20,textColor=ink),
 'h1':ParagraphStyle('h1',fontName='StudyBold',fontSize=24,leading=29,spaceBefore=5,spaceAfter=16,textColor=ink,keepWithNext=True),
 'h2':ParagraphStyle('h2',fontName='StudyBold',fontSize=15,leading=20,spaceBefore=15,spaceAfter=10,textColor=ink,keepWithNext=True),
 'small':ParagraphStyle('small',fontName='Study',fontSize=8.5,leading=13,spaceAfter=8,textColor=colors.HexColor('#61796c')),
 'formula':ParagraphStyle('formula',fontName='Study',fontSize=11,leading=18,spaceBefore=5,spaceAfter=12,borderPadding=10,backColor=sage,textColor=ink),
 'tag':ParagraphStyle('tag',fontName='StudyBold',fontSize=9,leading=13,spaceBefore=10,spaceAfter=8,textColor=rust),
 'trap':ParagraphStyle('trap',fontName='Study',fontSize=9.4,leading=15,spaceAfter=12,textColor=rust),
}
normal_glyphs=pdfmetrics.getFont('Study').face.charToGlyph
symbol_glyphs=pdfmetrics.getFont('Symbols').face.charToGlyph
def safe(t):
    out=[]
    # Use a real fallback face for the few mathematical glyphs absent from Segoe UI.
    for ch in t.replace('–','-').replace('—','-'):
        if ord(ch) in normal_glyphs or ch in '\n\t':out.append(escape(ch))
        elif ord(ch) in symbol_glyphs:out.append('<font name="Symbols">'+escape(ch)+'</font>')
        else:raise ValueError(f'No glyph for {ch!r} U+{ord(ch):04X}')
    return ''.join(out).replace('\n','<br/>')
def P(t,style='body'):return Paragraph(safe(t),styles[style])

class GuideDoc(SimpleDocTemplate):
    def afterFlowable(self,flowable):
        if isinstance(flowable,Paragraph) and flowable.style.name=='h1':
            text=flowable.getPlainText();key='section-'+str(self.page)
            self.canv.bookmarkPage(key);self.canv.addOutlineEntry(text,key,0,False)

def footer(c,doc):
    c.setStrokeColor(colors.HexColor('#d4dfcc'));c.line(43,39,A4[0]-43,39)
    c.setFont('Study',8);c.setFillColor(colors.HexColor('#6b8171'))
    c.drawString(43,25,'PHY1001 · Mechanics Studio · Учебное пособие')
    c.drawRightString(A4[0]-43,25,str(doc.page))

story=[]
story +=[Spacer(1,55),P('CUHK-SHENZHEN / PHY1001','tag'),P('Механика.\nПонять и решить.','title'),
 P('Теория с объяснениями, разобранные примеры, практика и подготовка к midterm и final.'),
 Spacer(1,20),P('16 глав · 54 блока теории · 16 примеров · 48 задач · 32 вопроса','formula'),
 Spacer(1,20),P('English terms · Объяснения на русском\n29 декабря 2026','small'),
 P('Статус источников','h2'),P('Программа подтверждена первой лекцией, p. 10. Полностью извлечены Chapter 01 и HW01. Остальные файлы представлены в каталоге ссылками; их полный текст ещё не обработан. Главы 2-16 здесь - самостоятельное учебное изложение тем программы, а не пересказ всех слайдов. Упражнения по главам и тренировочные варианты авторские; разбор HW01 основан на сохранённом задании курса.'),
 P('Неофициальный студенческий ресурс. Права на оригинальные материалы принадлежат их авторам. Учётные данные и список рассадки не включены.','small'),PageBreak()]
story += [P('Как пользоваться','h1'),P('Читай объяснение, проговаривай смысл формулы, затем решай задачу без подсказок. После ошибки запиши не только верный ответ, но и причину: неверная модель, проекция, знак, единицы или вычисления.'),
 P('Информация об экзаменах','h2'),P('В Lecture 1, p. 8: midterm - главы 1-10, с оговоркой to be confirmed; final - все главы с акцентом на 10-16. На том же слайде указаны A4 с двух сторон, бумажный словарь и scientific calculator. Перед экзаменом проверь новые объявления и правила конкретного экзамена: этот слайд не подтверждает актуальность всех условий.'),
 P('Маршрут к midterm за 7 дней','h2'),P('1: главы 1-3. 2: главы 4-5. 3: главы 6-7. 4: глава 8. 5: главы 9-10. 6: тренировочный вариант и журнал ошибок. 7: повтор ошибок и свой лист формул.'),
 P('Маршрут к final за 10 дней','h2'),P('1-2: повтор глав 1-10. 3: равновесие и упругость. 4: жидкости. 5: гравитация. 6: колебания. 7: волны. 8: звук. 9: тренировочный вариант. 10: повторное решение ошибок.'),
 P('Условия расчётов','h2'),P('Используются SI и g=9.8 m/s², если не указано иначе. Углы в производных и формулах вращения - в радианах. Ответы округлены; в веб-тренажёре допускается погрешность 2%. Решения практики находятся в конце, чтобы не мешать самостоятельной работе.'),PageBreak()]
story += [P('Карта курса','h1')]
for ch in chapters:story +=[P(f'{ch["n"]:02}. {ch["title"]}','h2'),P(ch['en']+' · '+ch['lead'],'small')]
story += [PageBreak(),P('Выбор метода','h1')]
for title,text in strategies:story +=[P(title,'h2'),P(text)]
story += [P('Решение на английском','h2'),P('Choose the body/system and axes. Draw a free-body diagram. Applying Newton’s second law… Neglecting external impulse… By conservation of mechanical energy… Check the dimensions and limiting cases. Therefore…')]

for ch in chapters:
    story +=[PageBreak(),P(f'CHAPTER {ch["n"]:02} / 16 · '+ch['en'],'tag'),P(ch['title'],'h1'),P(ch['lead'])]
    if ch['prereq']:story +=[P('Предварительно: главы '+', '.join(map(str,ch['prereq']))+'.','small')]
    for sec in ch['sections']:
        story +=[P(sec['title'],'h2'),P(sec['formula'],'formula')]
        for para in sec['text'].split('\n\n'):story +=[P(para)]
        story +=[P('Внимание. '+sec['trap'],'trap')]
    story +=[P('Разобранный пример','h2'),P(ch['example']['q'])]
    for i,step in enumerate(ch['example']['steps']):story +=[P(str(i+1)+'. '+step)]
    story +=[P('Реши самостоятельно','h2')]
    for i,p in enumerate(ch['problems']):story +=[P(f'{ch["n"]}.{i+1}. '+p['q']),Spacer(1,10)]
    story +=[P('Объясни своими словами','h2')]
    for i,q in enumerate(ch['checks']):story +=[P(f'{ch["n"]}.C{i+1}. '+q['q'])]

story+=[PageBreak(),P('Дополнительно к первой лекции','h1')]
for guide in supplements:
    story +=[P(guide['note']),P('Источник: '+guide['source']+', pp. '+guide['pages']+'.','small')]
    for sec in guide['sections']:
        story +=[P(sec['title'],'h2'),P(sec['formula'],'formula')]
        story +=[P(para) for para in sec['text'].split('\n\n')]
        story +=[P('Внимание. '+sec['trap'],'trap')]
    story +=[P('Практика по дополнительным темам','h2')]
    for i,problem in enumerate(guide['problems']):story +=[P(f'{i+1}. '+problem['q']),P('Решение: '+problem['solution'],'small')]

def hw_story():
    result=[]
    for guide in homework_guides:
        result +=[P(guide['title'],'h1'),P(guide['note']),P('Источник: '+guide['source']+', p. '+str(guide['source_page'])+'.','small')]
        for problem in guide['problems']:
            result +=[P(str(problem['n'])+'. '+problem['title'],'h2'),P(problem['q'])]
            for i,step in enumerate(problem['steps']):result +=[P(str(i+1)+'. '+step)]
            result +=[P('Главная идея. '+problem['takeaway'],'trap')]
    return result

story +=[PageBreak()]+hw_story()
story +=[PageBreak(),P('Тренировочные варианты','h1'),P('Два варианта содержат 20 новых авторских задач, отличающихся от упражнений глав. Это не копии past papers. Реши с таймером без подсказок, затем сравни ход решения с приложением. Реальные экзамены перечислены в каталоге материалов; их содержание пока не разобрано.')]
for exam in mocks:
    story +=[P(exam['title'],'h2'),P(str(exam['minutes'])+' минут · 100 баллов. '+exam['note'])]
    for i,p in enumerate(exam['problems']):story +=[P(f'{i+1}. '+p['q'])]
    story +=[P('Учебная рубрика на 10 баллов: модель и закон - 3; уравнения и ход решения - 4; число, единицы и проверка - 3. Это не официальная схема оценивания.','small')]

story +=[PageBreak(),P('Решения и самопроверка','h1')]
for ch in chapters:
    story +=[P(f'{ch["n"]:02}. '+ch['title'],'h2')]
    for i,p in enumerate(ch['problems']):story +=[P(f'{ch["n"]}.{i+1}. Подсказка: '+p['hint'],'small'),P(p['solution'])]
    for i,q in enumerate(ch['checks']):story +=[P(f'{ch["n"]}.C{i+1}. '+q['a'])]
story +=[PageBreak(),P('Решения тренировочных вариантов','h1')]
for exam in mocks:
    story +=[P(exam['title'],'h2')]
    for i,p in enumerate(exam['problems']):story +=[P(f'{i+1}. '+p['solution'])]
story +=[PageBreak(),P('Источники и покрытие','h1'),
 P('Источник программы: Blackboard PHY1001:Mechanics_L02L03L04, course_id=_17457_1; Chapter 01, p. 8 (предварительные границы экзаменов), p. 10 (программа), pp. 14-60 (единицы, векторы и их произведения). Учебник, указанный курсом: Young & Freedman, University Physics with Modern Physics, 14th edition. Текст учебника для подготовки этого пособия не скачивался и не воспроизводится.'),
 P('Текстовая выгрузка PDF сохраняет ошибки распознавания формул и порядок символов исходника. Она предназначена для поиска и сверки, а не как математически проверенная замена оригиналу. Формулы в авторском пособии набраны отдельно.'),
 P('Каталог, локальные оригиналы, JSON по страницам и конспект Markdown находятся в папке courses/PHY1001. Полный статус: source/materials.json и COVERAGE.md.'),
 P('Онлайн: https://u1ya.github.io/course-library/courses/PHY1001/site/','small')]

out=ROOT/'notes/PHY1001-Study-Guide.pdf'
doc=GuideDoc(str(out),pagesize=A4,leftMargin=48,rightMargin=48,topMargin=45,bottomMargin=55,
 title='PHY1001 Mechanics - Study Guide',author='Course Library',pageCompression=1)
doc.build(story,onFirstPage=footer,onLaterPages=footer)

hw_pdf=ROOT/'notes/PHY1001-HW01-Guide.pdf'
hw_doc=GuideDoc(str(hw_pdf),pagesize=A4,leftMargin=48,rightMargin=48,topMargin=45,bottomMargin=55,
 title='PHY1001 HW01 - teaching solutions',author='Course Library',pageCompression=1)
hw_doc.build(hw_story(),onFirstPage=footer,onLaterPages=footer)

# Compact two-page reference. All text uses the same checked font fallback as the guide.
sheet=ROOT/'notes/PHY1001-Formula-Sheet.pdf'
cv=canvas.Canvas(str(sheet),pagesize=A4,pageCompression=1)
cv.setTitle('PHY1001 - two-page formula reference')
for page in range(2):
    cv.setFillColor(ink);cv.setFont('StudyBold',20);cv.drawString(33,810,f'PHY1001 / FORMULAS {page+1}/2')
    cv.setFont('Study',8);cv.drawString(33,792,'Учебный лист. Проверь разрешённый формат справочных материалов перед экзаменом.')
    for index,ch in enumerate(chapters[page*8:page*8+8]):
        col=index%2;row=index//2;x=33+col*274;y=768-row*176
        cv.setFillColor(sage);cv.roundRect(x,y-164,258,164,6,fill=1,stroke=0)
        title=P(f'{ch["n"]:02}. '+ch['title'],'tag');w,h=title.wrap(236,40);title.drawOn(cv,x+11,y-10-h)
        text='\n'.join(sec['formula'] for sec in ch['sections'])
        fs=ParagraphStyle('sheet',parent=styles['body'],fontSize=8.2,leading=13,spaceAfter=0)
        para=Paragraph(safe(text),fs);w,h=para.wrap(236,140);para.drawOn(cv,x+11,y-42-h)
    cv.setFont('Study',8);cv.setFillColor(ink);cv.drawString(33,37,'SI · g = 9.8 m/s² · углы в rad · законы сохранения требуют проверки условий')
    cv.showPage()
cv.save()

import pypdfium2 as pdfium
preview=ROOT/'source/.test-output'
preview.mkdir(exist_ok=True)
for file in [out,sheet,hw_pdf]:
    pdf=pdfium.PdfDocument(str(file))
    indices=sorted(set([0,1,min(5,len(pdf)-1),len(pdf)//2,len(pdf)-1]))
    for i in indices:pdf[i].render(scale=1.4).to_pil().save(preview/f'{file.stem}-{i+1}.png')
    print(file.name,len(pdf),'pages')
