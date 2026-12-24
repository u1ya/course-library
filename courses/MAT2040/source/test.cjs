const vm=require('vm'),fs=require('fs'),assert=require('node:assert/strict')
const scripts=[...fs.readFileSync('../MAT2040.html','utf8').matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m=>m[1])
const ctx=vm.createContext({assert,console,Buffer,document:{compatMode:"CSS1Compat",querySelector(){}}})
for(const s of scripts.slice(0,2))vm.runInContext(s,ctx)
vm.runInContext(scripts[2].trim().replace(/go\('home'\)$/,'')+
`
assert.equal(bank.length,272)
assert.equal(weeks.length,15)
assert.equal(D.notes.length,14)
for(let w=1;w<=14;w++){
 const note=noteSections(w)
 assert.ok(noteTitle(w).length>10)
 assert.ok(note.sections.length>=9)
 assert.ok(note.sections.every(s=>s.title&&s.body))
 for(const s of note.sections){
  const html=noteBlocks(s.body)
  assert.ok(html.length>40)
  assert.ok(!html.includes('**'))
 }
}
assert.equal(files.filter(Boolean).length,63)
assert.equal(new Set(bank.map(q=>q.id)).size,272)
assert.equal(D.pages.flat().length,461)
for(let i=0;i<63;i++){
 assert.equal(Buffer.from(pdfs[i],'base64').subarray(0,4).toString(),'%PDF')
 D.pages[i].forEach((p,j)=>assert.ok(images[i+'-'+j]))
}
for(const q of bank){
 if(q.type==='check'){assert.ok(q.why&&q.hint&&q.answer);assert.ok(num(q.answer)!==null);assert.ok(matches(num(q.answer),q.answer))}
 else {
 assert.ok(images[q.i+'-'+q.page])
 if(q.type==='hw')assert.ok(images[q.id])
 assert.ok(q.why||images[q.a+'-'+q.sol])
 }
}
let formulas=0
for(const s of [D.study,...D.keys,...D.notes]){
 let parts=s.split('$')
 assert.equal(parts.length%2,1)
 for(let i=1;i<parts.length;i+=2){katex.renderToString(parts[i],{throwOnError:true,strict:false});formulas++}
}
console.log('Passed',formulas,'formulas',bank.length,'questions',files.length,'files')
`,ctx)


