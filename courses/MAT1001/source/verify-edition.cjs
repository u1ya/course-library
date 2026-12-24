const fs=require('fs'),path=require('path'),vm=require('vm'),assert=require('node:assert/strict');
const root=path.resolve(__dirname,'..'),site=path.join(root,'site'),html=fs.readFileSync(path.join(site,'index.html'),'utf8');
const scripts=[...html.matchAll(/<script[^>]*>([^]*?)<\/script>/g)].map(m=>m[1]);
scripts.forEach((s,i)=>new vm.Script(s,{filename:'site-script-'+i}));
const context=vm.createContext({assert,console,document:{compatMode:'CSS1Compat'}});
vm.runInContext(scripts[0],context);vm.runInContext(scripts[1],context);
vm.runInContext(`assert.equal(E.statements.length,159);assert.equal(E.statementAudit.markers.length,88);assert.ok(E.statementAudit.markers.every(m=>m.matched));assert.equal(E.statementAudit.sections.length,48);assert.equal(E.statements.filter(s=>s.supplement).length,1);assert.deepEqual(E.pastExams.map(e=>e.questions.length),[15,14,13]);assert.deepEqual(E.pastExams.map(e=>e.total),[148,162,232]);assert.equal(D.theorems.length,71);assert.equal(D.sections.length,48);`,context);
const edition=JSON.parse(fs.readFileSync(path.join(__dirname,'edition-data.json')));
for(const s of edition.statements){assert.ok(fs.existsSync(path.join(site,s.image)));assert.ok(s.title.length>3);if(s.context)assert.ok(fs.existsSync(path.join(site,s.context.image)));}
for(const e of edition.pastExams){assert.equal(e.questions.reduce((a,q)=>a+q.points,0),e.total);assert.ok(fs.existsSync(path.join(site,e.pdf)));for(const q of e.questions)for(const p of q.pages)assert.ok(fs.existsSync(path.join(site,p.image)));}
console.log('Content passed: 159 statement frames; all 88 labels accounted for; 42 questions; point totals; all assets.');
const {chromium}=require(process.env.PLAYWRIGHT_MODULE||'playwright');
(async()=>{
const browser=await chromium.launch({headless:true,executablePath:process.env.CHROME_PATH||'C:/Program Files/Google/Chrome/Application/chrome.exe'});
const page=await browser.newPage({viewport:{width:1440,height:1000}}),errors=[];
page.on('pageerror',e=>errors.push(e.message));page.on('dialog',d=>d.accept());
const url='file:///'+path.join(site,'index.html').replaceAll('\\','/');
await page.goto(url+'#/statements',{waitUntil:'load'});
assert.equal(await page.locator('#statementHits article').count(),159);
await page.locator('#statementQuery').fill('meam value');assert.equal(await page.locator('#statementHits article').count(),3);
await page.getByRole('button',{name:'Mean Value Theorem',exact:true}).click();
assert.ok((await page.locator('h1').textContent()).includes('Mean Value Theorem'));
await page.locator('.original-statement img').evaluate(i=>i.decode());
await page.reload();assert.ok((await page.locator('h1').textContent()).includes('Mean Value Theorem'));
await page.evaluate(()=>{go('notes','2.2')});assert.equal(await page.locator('.section-originals details').count(),4);
await page.getByRole('button',{name:'Precise Definition of a Limit (ε–δ)',exact:true}).click();
assert.ok((await page.locator('h1').textContent()).includes('ε–δ'));
await page.evaluate(()=>{go('notes','5.3')});await page.getByText('Properties of Definite Integrals',{exact:false}).first().click();
assert.ok(await page.getByRole('heading',{name:'Table 5.6 — Rules Satisfied by Definite Integrals'}).count());
const images=await page.evaluate(()=>E.statements.flatMap(s=>[s.image,...(s.context?[s.context.image]:[])]).concat(E.pastExams.flatMap(e=>[...e.pages,...e.questions.flatMap(q=>q.pages.map(p=>p.image))])));
const failed=await page.evaluate(async srcs=>{const bad=[];await Promise.all(srcs.map(src=>new Promise(resolve=>{const im=new Image();im.onload=()=>resolve();im.onerror=()=>{bad.push(src);resolve()};im.src=src})));return bad},images);assert.deepEqual(failed,[]);
for(const year of [2022,2023,2024]){
 await page.evaluate(y=>pastExamHome(y),year);await page.getByRole('button',{name:'Начать с таймером',exact:true}).click();
 await page.locator('#pastAnswer').fill('Draft '+year);await page.reload();assert.equal(await page.locator('#pastAnswer').inputValue(),'Draft '+year);
 assert.ok(await page.locator('#pastTime').textContent());
 await page.evaluate(y=>pastQuestion(y,pastByYear[y].questions.length-1),year);
 await page.getByRole('button',{name:'Завершить попытку',exact:true}).first().click();assert.ok((await page.locator('h1').textContent()).includes('завершён'));
 const first=page.getByRole('spinbutton').first();await first.fill('5');assert.ok((await page.locator('#pastScore').textContent()).startsWith('5 /'));
}
await page.evaluate(()=>{const clean=importPastRuns(state.pastRuns);window._importOK=clean[2022].answers['1']==='Draft 2022'&&clean[2023].scores['1']===5});assert.equal(await page.evaluate(()=>window._importOK),true);
await page.evaluate(()=>open2025());assert.ok((await page.locator('h1').textContent()).includes('2025'));assert.equal(await page.locator('.grid .panel').count(),30);
await page.evaluate(()=>{go('search');query='epsilon delta';results()});assert.ok((await page.locator('#hits').textContent()).includes('ε–δ'));
await page.evaluate(()=>{go('statements');statementQuery='';statementResults()});
fs.mkdirSync(path.join(root,'.test-output'),{recursive:true});
await page.screenshot({path:path.join(root,'.test-output/statements-desktop.png')});
await page.setViewportSize({width:390,height:844});
assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
await page.screenshot({path:path.join(root,'.test-output/statements-mobile.png')});
await page.evaluate(()=>{pastQuestion(2024,7)});assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
await page.screenshot({path:path.join(root,'.test-output/final-2024-mobile.png')});
await page.evaluate(()=>{state.pastRuns[2022].done=false;state.pastRuns[2022].end=Date.now()-1000;tickPast()});assert.equal(await page.evaluate(()=>state.pastRuns[2022].expired),true);
assert.deepEqual(errors,[]);console.log('UI passed: direct routes, search, all images, notes, MVT, epsilon–delta, Table 5.6, 3 exams, timers, saved drafts, reload, self-grading, import data, Final 2025, mobile layout.');
await browser.close();
})().catch(e=>{console.error(e);process.exit(1)});
