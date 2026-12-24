const $=s=>document.querySelector(s),app=$('#app'),esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;')
const math=s=>s.split('$').map((v,i)=>i%2?katex.renderToString(v,{throwOnError:false}):esc(v)).join('')
const icons={home:'M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z',practice:'M12 22a10 10 0 1 1 0-20 10 10 0 0 1 0 20M12 17a5 5 0 1 1 0-10 5 5 0 0 1 0 10M12 12l9-9',exam:'M12 22a9 9 0 1 1 0-18 9 9 0 0 1 0 18M12 8v5l3 2M9 1h6',save:'M5 3h14v18l-7-5-7 5z',notes:'M12 6Q8 3 2 4v15q6-1 10 2 4-3 10-2V4q-6-1-10 2v15',hw:'M5 2h10l4 4v16H5zM8 10h8M8 14h8M8 18h5',tut:'M2 3h20v13H2zM12 16v6m-5 0 5-6 5 6M6 12l4-4 4 3 4-5',lect:'M3 3h4v18H3zM10 3h3v18h-3zM16 4l3-1 4 17-3 1z',moon:'M20 15A9 9 0 0 1 9 3a9 9 0 1 0 11 12',arrow:'M4 12h16m-6-6 6 6-6 6',check:'M4 12l5 5L20 6',search:'M10 18a8 8 0 1 1 0-16 8 8 0 1 1 0 16m6-2 6 6',reset:'M3 10a9 9 0 1 1 2 8M3 4v6h6'}
const icon=k=>`<svg aria-hidden="true" class="icon" viewBox="0 0 24 24"><path d="${icons[k]}"/></svg>`,btn=(label,code,c='')=>`<button class="${c}" onclick="${esc(code)}">${label}</button>`,pad=n=>String(n).padStart(2,'0'),join=a=>a.join(''),range=n=>Array.from({length:n},(_,i)=>i)
let state={p:{},saved:{},draft:{},theme:false,history:[]},storage=true
try{Object.assign(state,JSON.parse(localStorage.getItem('la2040-v1')||'{}'))}catch{storage=false}
function save(){try{localStorage.setItem('la2040-v1',JSON.stringify(state))}catch{storage=false}}
const weeks=[null],bank=[],files=[],labels={home:'Обзор',practice:'Практика',exam:'Пробные тесты',save:'Повторение',notes:'Конспекты',lect:'Lecture notes',hw:'Assignments',tut:'Tutorial slides',search:'Поиск'}
D.study.trim().split(/^#/m).filter(Boolean).forEach((s,i)=>{
 const [head,a,b,...tasks]=s.trim().split(/\r?\n/),[title,en]=head.split('|'),w=i+1
 weeks.push({title,en,a,b,w})
 tasks.forEach((task,j)=>{let [text,answer,hint,why]=task.split('|');bank.push({id:`c${w}_${j}`,w,text,answer,hint,why,type:'check',title:`Неделя ${w} · № ${j+1}`})})
})
D.names.forEach((title,j)=>files[j+39]=`Ch. ${j+1} · ${title}`)
D.sets.forEach(({title,i,a,weeks:ws})=>{
 files[i]=title+' · Questions'
 if(a!=null)files[a]=title+' · Solutions'
 ws.forEach((w,j)=>{
 let n=j+1
 if((i===4||i===6)&&n===1)return
 let type=i<16?'hw':'tut',page=D.marks[i][n],sol=a==null?null:D.marks[a][n]
 bank.push({id:`q${i}-${n}`,type,i,a,w,n,page,sol,title:`${title} · Q${n}`,why:a==null?D.keys[({14:0,15:18,38:31})[i]+j]:null})
 })
})
const byId=Object.fromEntries(bank.map(q=>[q.id,q])),correct=q=>state.p[q.id]===1,wrong=q=>state.p[q.id]===-1,review=q=>wrong(q)||state.saved[q.id],total=a=>a.filter(correct).length,bar=a=>`<div class="bar"><i style="width:${100*total(a)/(a.length||1)}%"></i></div>`,wbank=w=>bank.filter(q=>q.w===w),choose=(a,k)=>a.filter(q=>q.type===k)
let view='home',filter={w:0,type:'all',mode:'all'},queue=[],at=0,reveal=false,timer,exam=null,reader=null,back=null,query='',picked=1
function sidebar(){
 document.body.classList.toggle('dark',state.theme)
 const counts={save:bank.filter(review).length,lect:24,hw:9,tut:12}
 $('nav').innerHTML=join(Object.entries(labels).map(([k,v])=>(k==='home'?'<label>Подготовка</label>':k==='lect'?'<label>Материалы курса</label>':'')+btn(icon(k)+v+(counts[k]?`<span>${counts[k]}</span>`:''),`go('${k}')`,view===k?'active':'')))
 $('footer').innerHTML=`<div>${storage?'Прогресс на этом устройстве':'Хранилище недоступно'}</div>`+btn(icon('moon')+(state.theme?'Светлая тема':'Тёмная тема'),'state.theme=!state.theme;save();sidebar()')+btn(icon('reset')+'Сбросить прогресс','resetAll()')
}
function resetAll(){if(confirm('Удалить результаты, черновики, закладки и историю тестов на этом устройстве?')){state={p:{},draft:{},saved:{},history:[],theme:state.theme};save();exam=null;go('home')}}
function pageTitle(title,sub='MAT2040   /   LINEAR ALGEBRA'){return `<div class="eyebrow">${sub}</div><h1>${title}</h1>`}
function go(k,w){
 if(exam&&!exam.done&&k!=='exam'&&!confirm('Выйти из теста? Текущие ответы не сохранятся.'))return
 clearInterval(timer);exam=null;reader=null;view=k;sidebar();window.scrollTo(0,0)
 if(k==='practice'||k==='save'){filter={w:w||0,type:'all',mode:'all'};start();return}
 if(k==='notes')picked=w||picked
 ;({home:dashboard,notes:notes,exam:tests,search:searchPage,lect:library,hw:library,tut:library})[k]()
}
function art(){
 let grid='',P=(x,y,z=0)=>`${223+31*x-23*y},${157+10*x+15*y-33*z}`,line=(a,b,c='#8ad4bf',o=.28)=>`<path d="M${a}L${b}" stroke="${c}" opacity="${o}"/>`
 for(let i=-12;i<13;i++)grid+=line(P(i,-12),P(i,12),'#76ceb3',.17)+line(P(-12,i),P(12,i),'#76ceb3',.17)
 return `<svg class="art" viewBox="0 0 450 260" preserveAspectRatio="xMidYMid slice"><defs><linearGradient id="fade"><stop stop-color="#0b3936"/><stop offset=".32" stop-color="#0b3936" stop-opacity="0"/></linearGradient><marker id="arr" markerWidth="6" markerHeight="6" refX="4" refY="3" orient="auto"><path d="M0 0L6 3L0 6" fill="#b4ffdf"/></marker></defs>${grid}<g stroke="#a0efd0" stroke-width="1.4"><path d="M223 157L316 187L247 232L154 202Z" fill="#6ce7b1" fill-opacity=".17"/><path d="M154 202L154 103L247 133V232Z" fill="#5ad5a3" fill-opacity=".27"/><path d="M247 133L316 88V187L247 232Z" fill="#8debbf" fill-opacity=".46"/><path d="M154 103L223 58L316 88L247 133Z" fill="#aaffdc" fill-opacity=".7"/></g><path d="M223 157L223 25M223 157L382 208M223 157L104 234" stroke="#b4ffdf" stroke-width="2" marker-end="url(#arr)"/><path d="M223 157L340 44" stroke="#ffc173" stroke-width="3"/><circle cx="340" cy="44" r="5" fill="#ffc173"/><circle cx="223" cy="157" r="4" fill="white"/><g font-family="Georgia" font-size="18" font-style="italic" fill="#bdffe3"><text x="389" y="215">x</text><text x="87" y="238">y</text><text x="207" y="30">z</text><text x="352" y="46" fill="#ffc173">Av</text></g><rect width="450" height="260" fill="url(#fade)"/></svg>`
}
function dashboard(){
 const done=total(bank),bad=bank.filter(wrong).length,tried=done+bad,w=bank.find(q=>!correct(q))?.w||1,t=weeks[w]
 app.innerHTML=`<div class="between"><div>${pageTitle('Линейная алгебра','CUHK-SZ &nbsp; / &nbsp; MAT2040 &nbsp; / &nbsp; FALL 2026')}</div>${btn(icon('search')+'Поиск','go("search")','sm')}</div>
 <div class="hero">${art()}<div class="eyebrow">${tried?'Продолжить':'Начать курс'} &nbsp; / &nbsp; Неделя ${pad(w)}</div><h2>${t.title}</h2><p>${t.en}</p><div class="row">${btn('К задачам '+icon('arrow'),`go('practice',${w})`)}${btn('Конспект',`go('notes',${w})`)}</div></div>
 <div class="stats">${join([['check','Решено',done,`из ${bank.length}`],['practice','Верно сейчас',tried?Math.round(done/tried*100)+'%':'—',''],['reset','Ошибки',bad,''],['save','Закладки',bank.filter(q=>state.saved[q.id]).length,'']].map(([k,t,v,s])=>`<div><div class="row">${icon(k)}${t}</div><div class="stat">${v} <small>${s}</small></div></div>`))}</div>
 <div class="between space"><h2>Программа курса</h2>${btn('Смешанный тест '+icon('arrow'),'go("exam")','flat sm')}</div><div class="list">${join(weeks.slice(1).map(({w,title,en})=>{let a=wbank(w);return `<div class="item"><div class="num">${pad(w)}</div><div><b>${title}</b><small>${en}</small></div><div class="progress"><small>${total(a)} / ${a.length}</small>${bar(a)}</div><div class="row">${btn('Теория',`go('notes',${w})`,'flat sm')}${btn('Решать',`go('practice',${w})`,'sm')}</div></div>`}))}</div><p class="section muted">84 вопроса с автопроверкой и ${bank.length-84} задач курса с самопроверкой. Статистика учитывает последний результат каждой задачи.</p>`
}
function options(entries,val,code,label){return `<select aria-label="${label}" onchange="${code}">${join(entries.map(([k,v])=>`<option value="${k}" ${val==k?'selected':''}>${v}</option>`))}</select>`}
const weekOpts=()=>weeks.slice(1).map(t=>[t.w,`${pad(t.w)} · ${t.title}`])
const noteTitle=w=>D.notes[w-1].split('\n')[0].trim()
function richNote(s){
 return s.split(/(\*\*[\s\S]*?\*\*)/g).map(part=>part.startsWith('**')?'<strong>'+math(part.slice(2,-2))+'</strong>':math(part)).join('')
}
function noteSections(w){
 const [intro,...sections]=D.notes[w-1].split(/^## /m)
 return {intro,sections:sections.map(part=>{const [title,...lines]=part.trim().split('\n');return {title,body:lines.join('\n')}})}
}
function noteBlocks(s){
 return s.trim().split(/\n\s*\n/).map(block=>{
  if(block.split('\n').every(line=>line.startsWith('- ')))return '<ul>'+block.split('\n').map(line=>'<li>'+richNote(line.slice(2))+'</li>').join('')+'</ul>'
  return '<p>'+richNote(block)+'</p>'
 }).join('')
}
function jumpNote(id){document.getElementById(id).scrollIntoView({behavior:'smooth',block:'start'})}
function notes(){
 let t=weeks[picked],{intro,sections}=noteSections(picked),sources=D.chap.map((w,i)=>w===picked?i+39:null).filter(i=>i!==null)
 const menus=D.notes.map((s,i)=>[i+1,pad(i+1)+' · '+noteTitle(i+1)])
 const toc=join(sections.map((s,j)=>btn(s.title,`jumpNote('note-${picked}-${j}')`,'toc-link')))
 const content=join(sections.map((s,j)=>`<section class="note-section" id="note-${picked}-${j}"><h3>${esc(s.title)}</h3>${noteBlocks(s.body)}</section>`))
 app.innerHTML=pageTitle('Detailed Course Notes')+`<p class="muted">English terminology · объяснения на русском · определения, теоремы, proofs и worked examples</p>
 <div class="between space">${options(menus,picked,'picked=+this.value;notes();window.scrollTo(0,0)','Note topic')}${btn('Practice '+icon('arrow'),`go('practice',${picked})`,'primary')}</div>
 <div class="notes-grid"><div class="notes-content"><article class="panel prose detailed-notes"><div class="eyebrow">Week ${pad(picked)} · ${sections.length} sections</div><h2>${esc(noteTitle(picked))}</h2><p class="note-keywords">${esc(intro.trim().split('\n').slice(1).join(' ').trim())}</p><details class="mobile-toc"><summary>Contents · ${sections.length} sections</summary>${toc}</details>${content}
 <section class="note-section"><h3>Self-check</h3><details><summary>${math(wbank(picked)[5].text)}</summary><p>${math(wbank(picked)[5].why)}</p></details></section></article>
 <div class="panel"><h3>Lecture notes &amp; practice</h3><p class="muted section">Конспект объединяет указанные главы курса с темами из assignments и tutorials.</p><div class="row">${join(sources.map(i=>btn(files[i],`read(${i})`,'sm')))}${join(D.sets.filter(s=>s.weeks.includes(picked)).map(s=>btn(s.title,`setRun(${s.i})`,'sm')))}</div></div>
 <div class="between space">${picked>1?btn('← Previous topic',`go("notes",${picked-1})`):'<span></span>'}${picked<14?btn('Next topic →',`go("notes",${picked+1})`):btn('Final review','go("exam")')}</div></div>
 <div class="note-toc"><div class="eyebrow">Contents</div>${toc}</div></div>`
}


function library(){
 const isL=view==='lect'
 app.innerHTML=pageTitle(labels[view])+`<p class="muted">${isL?'24 рукописные главы. Поиск по названиям и темам.':view==='hw'?'Девять работ. Для HW8 и HW9 доступны авторские разборы в практике. Внешние опросы HW3 и HW4 остались в PDF.':'В Blackboard нет Tutorial 12. Для Tutorial 13 доступны авторские разборы в практике.'}</p><div class="grid">`+
 (isL?join(D.names.map((name,j)=>`<div class="panel"><div class="eyebrow">Chapter ${pad(j+1)} · ${D.pages[j+39].length} стр.</div><h3>${name}</h3><small>${weeks[D.chap[j]].title}</small><div class="row">${btn('Читать',`read(${j+39})`,'primary sm')}${btn('Теория',`go('notes',${D.chap[j]})`,'sm')}</div></div>`)):join(D.sets.filter(s=>(s.i<16)===(view==='hw')).map(({i,a,title,weeks:ws})=>{
 let set=bank.filter(q=>q.i===i)
 return `<div class="panel"><div class="between"><h3>${title}</h3><span class="chip">${total(set)} / ${set.length}</span></div><small>${[...new Set(ws)].map(w=>weeks[w].title).join(' · ')}</small>${bar(set)}<div class="row">${btn('Решать',`setRun(${i})`,'primary sm')}${btn('Условия',`read(${i})`,'sm')}${a!=null?btn('Ответы',`read(${a})`,'sm'):''}</div></div>`
 })))+'</div>'
}
function searchPage(){
 app.innerHTML=pageTitle('Поиск по курсу')+`<input type="search" id="query" class="space" style="width:100%" placeholder="Например, rank, Gram–Schmidt или ядро" value="${esc(query)}" oninput="query=this.value;results()"><p class="muted">Конспекты, тренажёр, названия лекций и распознанный текст PDF. Рукописные страницы индексированы по темам. Формулы лучше смотреть в оригинале.</p><div id="hits" class="section list"></div>`;results();$('#query').focus()
}
function results(){
 const norm=s=>s.toLowerCase().replace(/[\s\-–—]/g,''),v=norm(query),hits=[]
 function hit(name,s,code){if(norm(name+' '+s).includes(v))hits.push(`<div class="between searchline"><b>${esc(name)}</b>${btn('Открыть',code,'sm')}</div>`)}
 weeks.slice(1).forEach(t=>hit('Неделя '+t.w+' · '+t.title,t.en+t.a+t.b+D.notes[t.w-1],`go("notes",${t.w})`))
 if(v){
 bank.filter(q=>q.text).forEach(q=>hit(q.title+' · '+weeks[q.w].title,q.text+q.why,`single('${q.id}')`))
 files.forEach((name,i)=>{
 if(i>=39){let t=weeks[D.chap[i-39]];hit(name,t.title+t.en,`read(${i})`)}
 else if(norm(name).includes(v))hit(name,'',`read(${i})`)
 else D.pages[i].forEach((s,j)=>hit(name+' · стр. '+(j+1),s,`read(${i},${j})`))
 })
 }
 $('#hits').innerHTML=join(hits)||'<p class="searchline">Совпадений нет. Попробуй более короткий запрос.</p>'
}
const img=(key,alt,cls='')=>`<img class="${cls}" alt="${esc(alt)}" src="data:image/webp;base64,${images[key]}">`
function read(i,p=0){
 if(!reader)back={y:window.scrollY,render:({practice:stage,save:stage,notes:notes,search:searchPage})[view]||library}
 reader={i,p,zoom:100};showPage();window.scrollTo(0,0)
}
function closeRead(){reader=null;back.render();window.scrollTo(0,back.y)}
function showPage(){
 const {i,p,zoom}=reader,N=D.pages[i].length
 app.innerHTML=`<div class="reader"><div class="between">${btn('← Назад','closeRead()','sm')}${btn('Скачать PDF',`downloadPDF(${i})`,'sm')}</div><h2 class="section">${files[i]}</h2><div class="between"><div class="row">${p?btn('←','reader.p--;showPage()','sm'):''}${options(range(N).map(j=>[j,`Стр. ${j+1} / ${N}`]),p,'reader.p=+this.value;showPage()','Страница')}${p<N-1?btn('→','reader.p++;showPage()','sm'):''}</div>${options([75,100,125,150,200,250].map(n=>[n,n+'%']),zoom,'reader.zoom=+this.value;showPage()','Масштаб')}</div><div class="viewer">${img(i+'-'+p,files[i])}</div></div>`
 $('.viewer img').style.width=zoom+'%'
}
function downloadPDF(i){
 let url=URL.createObjectURL(new Blob([Uint8Array.from(atob(pdfs[i]),c=>c.charCodeAt(0))],{type:'application/pdf'})),a=document.createElement('a')
 a.href=url;a.download=files[i].replaceAll('·','-')+'.pdf';a.click();setTimeout(()=>URL.revokeObjectURL(url),30000)
}
function shuffle(a){for(let j=a.length-1;j>0;j--){let k=Math.floor(Math.random()*(j+1));[a[j],a[k]]=[a[k],a[j]]}return a}
function setRun(i){go('practice');filter.set=i;start()}
function single(id){go('practice');filter.type='check';filter.w=byId[id].w;start();jump(queue.indexOf(byId[id]))}
function start(mix=false){
 queue=bank.filter(q=>(view!=='save'||review(q))&&(!filter.w||q.w===filter.w)&&(filter.set==null||filter.set===q.i)&&(filter.type==='all'||filter.type===q.type)&&(filter.mode==='all'||(filter.mode==='new'?!state.p[q.id]:filter.mode==='wrong'?wrong(q):state.saved[q.id])))
 if(mix)shuffle(queue)
 jump(0)
}
function jump(i){at=i;reveal=false;stage();window.scrollTo(0,0)}
function picker(a,index,fn,isTest=false){return `<div class="row picker section">${join(a.map((q,j)=>btn(isTest?j+1:(filter.set!=null?q.n:j+1),fn+'('+j+')','sm '+(index===j?'current ':'')+(isTest?(exam.values[j]?'ok':''):correct(q)?'ok':wrong(q)?'bad':''))))}</div>`}

function stage(){
 let q=queue[at],h=pageTitle(labels[view])
 h+='<div class="row section">'+(filter.set!=null?`<b>${files[filter.set]}</b>`+btn('Все задачи','go("practice")','sm'):options([[0,'Все недели'],...weekOpts()],filter.w,'filter.w=+this.value;start()','Неделя')+options([['all','Все источники'],['check','Автопроверка'],['hw','Assignments'],['tut','Tutorials']],filter.type,'filter.type=this.value;start()','Источник'))+options([['all','Все статусы'],['new','Без ответа'],['wrong','Ошибки'],['saved','Закладки']],filter.mode,'filter.mode=this.value;start()','Статус')+btn('Перемешать','start(true)','sm')+'</div>'
 if(!q){app.innerHTML=h+`<div class="panel">Здесь пока нет задач. ${btn('Вся практика','go("practice")','flat')}</div>`;return}
 let saved=state.saved[q.id]
 app.innerHTML=h+`<div class="between"><small id="counter">${at+1} из ${queue.length} · ${total(queue)} решено</small><div class="row">${at?btn('←','jump(at-1)','sm'):''}${at<queue.length-1?btn('Далее →','jump(at+1)','sm'):btn('К обзору','go("home")','sm')}</div></div>
 <div class="panel"><div class="between"><b>${q.title}</b><div class="row"><span id="status"></span>${btn(icon('save')+(saved?'В закладках':'Сохранить'),'bookmark(this)',saved?'selected sm':'sm')}</div></div>
 ${btn(weeks[q.w].title,`go("notes",${q.w})`,'flat sm')}
 ${q.text?`<div class="q">${math(q.text)}</div><div class="row">${control(q)}${q.answer==='да'||q.answer==='нет'?'':btn('Проверить','checkInput()','primary')}</div><details class="section"><summary>Подсказка</summary>${math(q.hint)}</details>`:img(q.type==='hw'?q.id:`${q.i}-${q.page}`,q.title,'qimg')+`<div class="row">${btn('Полная страница',`read(${q.i},${q.page})`,'sm')}</div>`}
 <details class="section" ${state.draft[q.id]?'open':''}><summary>Мой черновик</summary><textarea rows="4" placeholder="Запиши ход решения…" oninput="state.draft['${q.id}']=this.value;save()">${esc(state.draft[q.id]||'')}</textarea></details>
 <div id="feedback" aria-live="polite"></div><div class="row">${btn(q.text?'Разбор':'Сверить решение','solution()',q.text?'sm':'primary')}${!q.text?btn('Получилось','record(1)','sm')+btn('Повторить','record(-1)','sm'):''}</div>
 <div id="why" class="prose"></div></div><details class="section" ${queue.length<=20?'open':''}><summary>Перейти к задаче</summary>${picker(queue,at,'jump')}</details>`
 statusTag();if(reveal)solution()
}
function statusTag(){let q=queue[at];$('#status').innerHTML=correct(q)?'<span class="chip">Решено</span>':wrong(q)?'<span class="chip bad">Повторить</span>':''}
function bookmark(el){let q=queue[at];state.saved[q.id]=!state.saved[q.id];save();sidebar();el.innerHTML=icon('save')+(state.saved[q.id]?'В закладках':'Сохранить');el.classList.toggle('selected')}
function record(v){state.p[queue[at].id]=v;save();sidebar();statusTag();$('.picker').outerHTML=picker(queue,at,'jump');$('#counter').textContent=`${at+1} из ${queue.length} · ${total(queue)} решено`}
function control(q,test=false){
 let fn=test?'testInput':'checkInput',val=test?exam.values[exam.at]||'':''
 if(['да','нет'].includes(q.answer))return join(['да','нет'].map(s=>btn(s==='да'?'Да':'Нет',`${fn}('${s}')`,s===val?'selected':'')))
 return `<input aria-label="Ответ" class="wide" id="answer" placeholder="Число или дробь, например −3/4" value="${esc(val)}" ${test?'oninput="testInput(this.value)"':`onkeydown="if(event.key==='Enter')checkInput()"`}>`
}
function num(s){
 s=s.trim().replaceAll('−','-').replaceAll(',','.').replace(/\s*\/\s*/g,'/')
 if(s==='да'||s==='нет')return s
 const parts=s.split('/')
 if(parts.length>2||!parts.every(v=>/^[+-]?(?:\d+\.?\d*|\.\d+)$/.test(v)))return null
 let r=+parts[0]/(parts.length===1?1:+parts[1]);return Number.isFinite(r)?r:null
}
function matches(v,a){return v===a||typeof v==='number'&&Math.abs(v-num(a))<0.00001}
function checkInput(s=$('#answer').value){
 const q=queue[at],v=num(s),ok=matches(v,q.answer)
 $('#feedback').innerHTML=`<div class="feedback ${ok?'':'bad'}">${v===null?'Введи число или дробь с ненулевым знаменателем.':ok?'Верно!':'Пока неверно. Попробуй ещё раз или открой разбор.'}</div>`
 if(v!==null)record(ok?1:-1)
 if(ok)solution()
}
function solution(){
 reveal=true
 let q=queue[at],h=''
 if(q.why)h=`<h3 class="space">${q.text?'Решение':'Авторский разбор · неофициальный'}</h3><p>${math(q.why)}</p>`
 else{
 let end=D.marks[q.a][q.n+1]??D.pages[q.a].length
 if(q.type==='hw'&&end<D.pages[q.a].length)end++
 h=`<div class="between space"><h3>Blackboard · Question ${q.n}</h3>${btn('Открыть файл',`read(${q.a},${q.sol})`,'sm')}</div>`+join(range(end-q.sol).map(j=>img(q.a+'-'+(q.sol+j),`Страница ${q.sol+j+1}`,'qimg')))
 }
 $('#why').innerHTML=h
}

function tests(){
 app.innerHTML=pageTitle('Пробные тесты')+`<p class="muted">Авторские варианты из вопросов с автопроверкой. По два случайных вопроса за каждую неделю. Разборы появятся после сдачи.</p><div class="grid">${join([8,14].map(n=>`<div class="panel"><div class="eyebrow">Недели 1–${n}</div><h2>${n===8?'Midterm':'Final review'}</h2><p>${2*n} вопросов · ${n*3} мин</p><div class="row">${btn('С таймером',`begin(${n},true)`,'primary')}${btn('Без таймера',`begin(${n},false)`)}</div></div>`))}</div>`+(state.history.length?`<h2 class="space">История</h2><div class="list">${join(state.history.map(s=>`<div class="searchline">${esc(s)}</div>`))}</div>`:'')
}
function begin(n,timed){
 exam={at:0,values:{},list:shuffle(range(n).flatMap(i=>shuffle(choose(wbank(i+1),'check')).slice(0,2))),end:timed?Date.now()+n*180000:0}
 testJump(0);if(timed)timer=setInterval(tick,500)
}
function tick(){
 if(!exam?.end||exam.done)return
 let t=Math.ceil((exam.end-Date.now())/1000)
 if(t<=0)return finish()
 $('.timer').textContent=pad(Math.floor(t/60))+':'+pad(t%60)
}
function testJump(j){
 exam.at=j;let q=exam.list[j]
 app.innerHTML=`<div class="between test"><b>Вопрос ${j+1} из ${exam.list.length}</b><span class="timer">Без таймера</span>${btn('Сдать тест','if(confirm("Завершить тест и проверить ответы?"))finish()','primary sm')}</div><div class="panel"><small>${weeks[q.w].title}</small><div class="q">${math(q.text)}</div><div class="row">${control(q,true)}</div><div class="between space">${j?btn('← Назад',`testJump(${j-1})`):'<span></span>'}${j+1<exam.list.length?btn('Далее →',`testJump(${j+1})`):''}</div></div>${picker(exam.list,j,'testJump',true)}`
 tick()
}
function testInput(v){
 exam.values[exam.at]=v
 if(v==='да'||v==='нет')testJump(exam.at)
 else $('.picker').outerHTML=picker(exam.list,exam.at,'testJump',true)
}
function finish(){
 clearInterval(timer);exam.done=true;let score=0
 let report=join(exam.list.map((q,j)=>{
 const val=exam.values[j]||'',ok=matches(num(val),q.answer)
 if(ok)score++
 state.p[q.id]=ok?1:-1
 return `<div class="panel"><span class="chip ${ok?'':'bad'}">${j+1} · ${ok?'Верно':'Повторить'}</span><div class="q">${math(q.text)}</div><p>Твой ответ — ${esc(val||'пропуск')} · Верный ответ — ${q.answer}</p><p class="prose">${math(q.why)}</p></div>`
 }))
 let res=`${score} / ${exam.list.length}`
 state.history.unshift(`${new Date().toLocaleString('ru')} · ${exam.list.length===16?'Midterm':'Final review'} · ${res}`);save();sidebar()
 app.innerHTML=pageTitle(res,'Результат теста')+btn('К тестам','go("exam")')+report;window.scrollTo(0,0)
}
go('home')

