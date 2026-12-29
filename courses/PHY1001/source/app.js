'use strict';
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const KEY='phy1001-study-v1';
let state={version:1,done:[],solved:[],notes:{},last:1};
try{const x=JSON.parse(localStorage.getItem(KEY));if(x&&x.version===1)state={...state,...x};}catch{}
function save(){try{localStorage.setItem(KEY,JSON.stringify(state));}catch{$('#storage-status').textContent='Хранилище браузера недоступно. Экспортируй записи в JSON.';}}
function progress(){
 $('#progress').value=state.done.length;$('#progress-count').textContent=`${state.done.length} / 16`;
 $$('[data-ch]').forEach(a=>a.classList.toggle('done',state.done.includes(Number(a.dataset.ch))));
 $$('.topic-card').forEach(a=>a.classList.toggle('done',state.done.includes(Number(a.hash.slice(4)))));
 $$('[data-done]').forEach(e=>e.checked=state.done.includes(Number(e.dataset.done)));
 $$('.problem').forEach(e=>e.classList.toggle('solved',state.solved.includes(e.dataset.key)));
 $('#continue').href=`#ch-${state.last}`;$('#continue').textContent=state.last===1&&!state.done.length?'Начать с основ →':`Продолжить · глава ${String(state.last).padStart(2,'0')} →`;
}
function route(){
 let id=location.hash.slice(1)||'home';let active=document.getElementById(id);
 if(!active||!active.classList.contains('view')){id='home';active=$('#home');}
 $$('.view').forEach(v=>v.hidden=v!==active);
 $$('a[aria-current]').forEach(a=>a.removeAttribute('aria-current'));
 $$('header nav a,#chapters a').filter(a=>a.hash===`#${id}`).forEach(a=>a.setAttribute('aria-current','page'));
 $('#sidebar').classList.remove('open');$('#menu').setAttribute('aria-expanded','false');
 if(id.startsWith('ch-')){state.last=Number(id.slice(3));save();}
 document.title=`${active.querySelector('h1')?.innerText.replace(/\s+/g,' ')||'PHY1001'} · PHY1001`;
 window.scrollTo({top:0,behavior:'instant'});progress();
}
window.addEventListener('hashchange',route);
$('#menu').addEventListener('click',()=>{$('#sidebar').classList.toggle('open');$('#menu').setAttribute('aria-expanded',String($('#sidebar').classList.contains('open')));});
$('#search').addEventListener('input',e=>{
 const q=e.target.value.trim().toLocaleLowerCase('ru');let count=0;
 $$('[data-ch]').forEach(a=>{const article=$(`#ch-${a.dataset.ch}`);const match=!q||article.textContent.toLocaleLowerCase('ru').includes(q);a.hidden=!match;if(match)count++;});
 $('#search-status').textContent=q?`Найдено глав: ${count}`:'';
});
$$('[data-done]').forEach(e=>e.addEventListener('change',()=>{
 const n=Number(e.dataset.done);state.done=state.done.filter(x=>x!==n);if(e.checked)state.done.push(n);save();progress();
}));
$$('[data-note]').forEach(e=>{e.value=state.notes[e.dataset.note]||'';e.addEventListener('input',()=>{state.notes[e.dataset.note]=e.value;save();});});
function checkProblem(el){
 const input=el.querySelector('input');const raw=input.value.trim().replace(',','.').replace(/−/g,'-');
 const value=raw===''?NaN:Number(raw);const answer=Number(el.dataset.answer),tol=Number(el.dataset.tol);
 const output=el.querySelector('.feedback');output.className='feedback';
 if(!Number.isFinite(value)){output.textContent='Введи число без единиц. Например: 2.5 или 2,5.';input.focus();return;}
 const ok=Math.abs(value-answer)<=Math.max(.00001,Math.abs(answer)*tol);
 output.textContent=ok?'Верно. Теперь объясни, почему выбран этот закон.':'Пока не совпало. Проверь единицы, знаки и условия применения формулы.';
 output.classList.add(ok?'success':'retry');
 if(ok&&!state.solved.includes(el.dataset.key)){state.solved.push(el.dataset.key);save();progress();}
}
$$('.problem').forEach(el=>{el.querySelector('.check').addEventListener('click',()=>checkProblem(el));el.querySelector('input').addEventListener('keydown',e=>{if(e.key==='Enter')checkProblem(el);});});
const flash=JSON.parse($('#flash-data').textContent);let flashIndex=0;
function flashNext(){flashIndex=(flashIndex+1+Math.floor(Math.random()*(flash.length-1)))%flash.length;const f=flash[flashIndex];$('#flash-question').textContent=`Глава ${f.ch}. ${f.q}`;$('#flash-answer').textContent=f.a;$('#flash-answer').hidden=true;$('#flash-reveal').hidden=false;}
$('#flash-next').addEventListener('click',flashNext);$('#flash-reveal').addEventListener('click',()=>{$('#flash-answer').hidden=false;$('#flash-reveal').hidden=true;});flashNext();
$('#export-progress').addEventListener('click',()=>{
 const blob=new Blob([JSON.stringify({...state,exported:new Date().toISOString()},null,2)],{type:'application/json'});
 const link=document.createElement('a');link.href=URL.createObjectURL(blob);link.download='PHY1001-progress.json';link.click();setTimeout(()=>URL.revokeObjectURL(link.href),1000);
});
$('#import-progress').addEventListener('change',async e=>{
 const file=e.target.files[0];if(!file)return;
 try{if(file.size>2000000)throw Error();const x=JSON.parse(await file.text());
 if(x.version!==1||!Array.isArray(x.done)||!Array.isArray(x.solved)||typeof x.notes!=='object'||x.notes===null)throw Error();
 state={version:1,done:[...new Set(x.done.filter(n=>Number.isInteger(n)&&n>=1&&n<=16))],solved:x.solved.filter(s=>typeof s==='string'),notes:{},last:Math.min(16,Math.max(1,Number(x.last)||1))};
 for(let n=1;n<=16;n++){if(typeof x.notes[n]==='string')state.notes[n]=x.notes[n].slice(0,100000);}
 save();progress();$$('[data-note]').forEach(el=>el.value=state.notes[el.dataset.note]||'');$('#storage-status').textContent='Прогресс и заметки импортированы.';
 }catch{$('#storage-status').textContent='Не удалось импортировать: нужен файл PHY1001-progress.json подходящего формата.';}
 e.target.value='';
});
const timers=new Map();
function formatTime(ms){const sec=Math.max(0,Math.ceil(ms/1000));return `${Math.floor(sec/60)}:${String(sec%60).padStart(2,'0')}`;}
$$('[data-start]').forEach(button=>button.addEventListener('click',()=>{
 const id=button.dataset.start;if(timers.has(id))return;const end=Date.now()+Number(button.dataset.minutes)*60000;button.disabled=true;
 const tick=()=>{const remaining=end-Date.now();$(`#timer-${id}`).textContent=remaining<=0?'Время вышло':formatTime(remaining);if(remaining<=0){clearInterval(timers.get(id));timers.delete(id);button.disabled=false;}};
 timers.set(id,setInterval(tick,500));tick();
}));
$$('[data-reset]').forEach(button=>button.addEventListener('click',()=>{const id=button.dataset.reset;clearInterval(timers.get(id));timers.delete(id);const start=$(`[data-start="${id}"]`);start.disabled=false;$(`#timer-${id}`).textContent=`${start.dataset.minutes}:00`;}));
function trajectory(){
 const angle=Number($('#angle').value),v=Number($('#speed').value),theta=angle*Math.PI/180,g=9.8;
 const t=2*v*Math.sin(theta)/g,range=v*v*Math.sin(2*theta)/g,height=v*v*Math.sin(theta)**2/(2*g);
 $('#angle-value').textContent=`${angle}°`;$('#speed-value').textContent=`${v} m/s`;
 $('#range-result').textContent=range.toFixed(2);$('#height-result').textContent=height.toFixed(2);$('#time-result').textContent=t.toFixed(2);
 const xPx=x=>50+x*7,yPx=y=>320-y*5.5;
 let grid='';for(let x=0;x<=100;x+=20){grid+=`<path d="M${xPx(x)} 35V320" stroke="#e4e9dc"/><text x="${xPx(x)}" y="343" text-anchor="middle">${x}</text>`;}
 for(let y=0;y<=50;y+=10){grid+=`<path d="M50 ${yPx(y)}H750" stroke="#e4e9dc"/><text x="40" y="${yPx(y)+4}" text-anchor="end">${y}</text>`;}
 const points=Array.from({length:101},(_,i)=>{let ti=t*i/100;return `${xPx(v*Math.cos(theta)*ti)},${yPx(v*Math.sin(theta)*ti-g*ti*ti/2)}`;}).join(' ');
 $('#trajectory').innerHTML=`<g fill="#738777" font-size="11" font-family="Arial">${grid}<text x="760" y="343">x, m</text><text x="15" y="22">y, m</text></g><path d="M50 35V320H750" fill="none" stroke="#758d7c"/><polyline points="${points}" fill="none" stroke="#c3623e" stroke-width="3"/><circle cx="${xPx(range/2)}" cy="${yPx(height)}" r="6" fill="#19353f"/>`;
 $('#trajectory').setAttribute('aria-label',`Бросок: угол ${angle} градусов, скорость ${v} метров в секунду, дальность ${range.toFixed(2)} метра, высота ${height.toFixed(2)} метра, время ${t.toFixed(2)} секунды.`);
}
$('#angle').addEventListener('input',trajectory);$('#speed').addEventListener('input',trajectory);trajectory();route();
