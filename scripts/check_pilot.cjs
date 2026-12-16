// Run with Node 18+. Exercise the actual inline script with simulated browser APIs.
const assert = require("node:assert/strict"), fs = require("node:fs"), vm = require("node:vm");
const path = require("node:path"), root = path.resolve(__dirname,"..","pilot");
const page = fs.readFileSync(path.join(root,"PMP.html"),"utf8");
const code = page.split("<script>")[1].split("</script>")[0];
const skill = fs.readFileSync(path.join(root,"SKILL.md"),"utf8").split("# PMP 备考教练")[1].trim().replaceAll("\r\n","\n");
const entry=fs.readFileSync(path.join(root,"..","SKILL.md"),"utf8").replaceAll("\r\n","\n");
assert.equal(entry.split("## 网页生成协议\n")[1]?.trim(),skill,"root and pilot instructions differ");
assert(entry.includes("My_PMP.json")&&entry.includes("pilot/PMP.html"));
assert(!entry.includes("飞书")&&!entry.includes("10-15道"));
assert(fs.existsSync(path.join(root,"..","references","chat-mode.md")));
const store=new Map(), localStorage={getItem:k=>store.get(k)??null,setItem:(k,v)=>store.set(k,v)};
let remembered, permission="granted", disk="", allow=true, fail=false, clip="";
const file={
  name:"My_PMP.json",queryPermission:async()=>permission,requestPermission:async()=>permission,
  getFile:async()=>({size:disk.length,text:async()=>disk}),
  createWritable:async()=>{
    if(fail)throw Error("disk full");
    let next="";
    return {write:async v=>{next=v},close:async()=>{disk=next},abort:async()=>{}}
  }
};
class Element{
  constructor(){this.children=[];this.classList={toggle(){}};this.parentNode={};this.value=""}
  append(n){this.children.push(n)}
  prepend(n){this.children.unshift(n)}
  replaceChildren(){this.children=[]}
  setAttribute(){}
  scrollIntoView(){}
  querySelector(){return new Element()}
}
async function boot(support=true){
  const ids={};
  for(const [,id] of page.split("<script>")[0].matchAll(/ id="([^"]+)"/g)){
    assert(!ids[id],"duplicate id "+id);ids[id]=new Element()
  }
  const document={addEventListener(){},createElement(){return new class extends Element {set id(k){ids[k]=this;this.name=k}get id(){return this.name}}()},getElementById(id){assert(ids[id],"missing "+id);return ids[id]}};
  const window={scrollTo(){},addEventListener(){}};
  if(support)Object.assign(window,{showDirectoryPicker:async()=>({getFileHandle:async()=>file}),showOpenFilePicker:async()=>[file]});
  const ctx=vm.createContext({window,document,localStorage,clearTimeout,setTimeout,navigator:{clipboard:{writeText:v=>{clip=v}}},confirm:()=>allow,mem:v=>{if(v!==undefined)remembered=v;return remembered}});
  const run=s=>vm.runInContext(s,ctx);
  await run(code.replace(/boot\(\)\s*$/,"remember=async v=>mem(v);boot()"));
  const answer=(k,u=false)=>{
    const card=ids.screen.children[1].children;
    card[k+2].onclick();
    const c=card[6].children[0];c.checked=u;c.onchange();
    card.at(-1).onclick()
  };
  return {ids,run,answer}
}
(async()=>{
  let {ids,run,answer}=await boot();
  assert.equal(run("coach"),skill);
  assert.equal(run("new Set(tasks).size"),26);
  ids.exam.value="2027-04-20";ids.bg.value="风险管理";ids.profile.oninput();
  await ids.new.onclick();assert.equal(JSON.parse(disk).profile.background,"风险管理");
  ({ids,run,answer}=await boot());assert.equal(ids.exam.value,"2027-04-20");
  const before=disk;ids.demo.onclick();answer(0);assert.equal(disk,before);
  ({ids,run,answer}=await boot());assert.equal(run("state"),null);
  ids.groups.children[0].onclick();answer(1,true);run("state.reason='断点';save()");await run("flush()");
  ({ids,run,answer}=await boot());assert.equal(run("state.reason"),"断点");assert.equal(run("state.attempts.length"),1);
  assert(run("!!handle"));answer(2);answer(0);await run("flush()");
  assert(ids.screen.children[1].children[0].textContent.includes("3 / 3"));
  const original=disk;allow=false;ids.groups.children[1].onclick();allow=true;
  assert.equal(run("state.attempts.length"),3);
  for(const change of ["p.plan.exam='2027-02-30'","p.plan.stage=5","p.questions[0].answer='AB'","p.questions[0].task='B9'","delete p.questions[0].task","p.questions[1]=p.questions[0]"]){
    run("(()=>{const p=JSON.parse(JSON.stringify(state.pack));"+change+";begin(JSON.stringify(p))})()");
    assert.equal(disk,original);assert(ids.error.textContent)
  }
  for(let i=1;i<4;i++){
    ids.groups.children[i].onclick();
    for(const a of ["DAC","CBD","ABD"][i-1])answer("ABCD".indexOf(a));
    await run("flush()");({ids,run,answer}=await boot());
    assert(run("!!handle"));assert(ids.screen.children[1].children[0].textContent.includes("3 / 3"))
  }
  assert.equal(run("coverage().done.length"),10);
  assert.equal(run("state.history[0].detail.attempts[1].reason"),"断点");
  await run("copy($('report'))");assert(clip.includes("pastMistakesOrDoubts")&&clip.includes("priorTopics"));
  const good=disk;store.clear();remembered=null;
  ({ids,run,answer}=await boot());await ids.open.onclick();
  assert.equal(run("state.history.length"),3);assert.equal(run("coverage().done.length"),10);
  await ids.new.onclick();assert.equal(disk,good);
  permission="prompt";({ids,run,answer}=await boot());assert.equal(run("handle"),null);
  permission="granted";await ids.resume.onclick();assert(run("!!handle"));
  disk="other";ids.groups.children[0].onclick();await run("flush()");assert.equal(disk,"other");assert.equal(run("handle"),null);
  disk=good;await ids.open.onclick();fail=true;ids.groups.children[0].onclick();await run("flush()");fail=false;
  assert.equal(disk,good);assert(run("dirty"));assert.equal(run("handle"),null);
  const old=JSON.parse(good).state;old.history=[{topic:"历史课",date:"2026-12-01",correct:2,uncertain:1}];
  old.pack.questions.forEach(q=>delete q.task);
  store.clear();store.set("pmp.plan.02",JSON.stringify(old));
  ({ids,run,answer}=await boot(false));assert.equal(run("state.history[0].topic"),"历史课");assert(ids.new.hidden);
  store.set(run("key"),"bad data");({ids,run}=await boot(false));assert(run("blocked"));assert.equal(store.get(run("key")),"bad data");
  console.log("PASS: profile / demo / resume / validation / 12 questions / 10 tags / history / portable file / permissions / conflicts / write failure / migration")
})().catch(e=>{console.error(e);process.exitCode=1});
