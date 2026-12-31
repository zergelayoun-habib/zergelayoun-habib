const fs=require('fs'),vm=require('vm'),assert=require('assert'),path=require('path');
const html=fs.readFileSync(path.join(__dirname,'dashboard.html'),'utf8');
const code=html.match(/<script>([\s\S]*?)<\/script>/)[1];
const nodes=new Map();
const ctx=new Proxy({}, {get:(t,p)=>t[p]??(()=>{}),set:(t,p,v)=>(t[p]=v,true)});
function node(id){if(!nodes.has(id))nodes.set(id,{value:id==='year'?'2026':'all',innerHTML:'',textContent:'',style:{},clientWidth:660,clientHeight:230,append(){},addEventListener(e,cb){this[e]=cb},getContext(){return ctx},setAttribute(){}});return nodes.get(id)}
let exported;
const sandbox={document:{getElementById:node,createElement:()=>({click(){exported=this.download}})},window:{addEventListener(){}},devicePixelRatio:1,Intl,URL:{createObjectURL:()=>'',revokeObjectURL(){}},Blob};
vm.createContext(sandbox);vm.runInContext(code,sandbox);
assert.equal(node('orders').textContent,'328');assert.match(node('revenue').textContent,/102\s389/);assert.match(node('margin').textContent,/42\s668/);
node('region').value='Nord';node('region').change();assert(Number(node('orders').textContent)<328);
node('year').value='2025';node('year').change();assert(Number(node('orders').textContent)>0);
node('cat').value='Sport';node('cat').change();assert(Number(node('orders').textContent)>0);
node('export').click();assert.equal(exported,'ventes-filtrees.csv');
node('reset').click();assert.equal(node('orders').textContent,'328');
console.log('PASS: KPI initialization, region/year/category filters, export and reset (DOM mock).');
