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
