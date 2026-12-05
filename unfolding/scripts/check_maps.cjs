const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const code=fs.readFileSync(__dirname+'/../html/app.js','utf8').split('const $=')[0];
const sandbox={};vm.createContext(sandbox);vm.runInContext(code+'\nthis.maps=steps;this.map=transform;',sandbox);
const {maps,map}=sandbox;assert.equal(maps.length,22);
function close(a,b){assert.equal(a.length,b.length);a.forEach((v,i)=>assert.ok(Math.abs(v-b[i])<1e-9,`${a} != ${b}`))}
const defaults=s=>Object.fromEntries(s.params.map(p=>[p.key,p.value]));
close(map(2,3,maps[0],defaults(maps[0])),[-3,2]);
close(map(2,3,maps[1],{theta:0}),[2,3]);
const collapse=map(2,3,maps[2],{theta:Math.PI/4});assert.ok(Math.abs(collapse[0]-collapse[1])<1e-9);
close(map(1,0,maps[6],defaults(maps[6])),[Math.cos(Math.log(2)),Math.sin(Math.log(2))]);
close(map(1,0,maps[6],{A:1,arg:Math.PI/2,k:1}),[Math.exp(-Math.PI/2),0]);
close(map(2,3,maps[7],defaults(maps[7])),[2,3]);
close(map(2,3,maps[19],defaults(maps[19])),[2,3]);
close(map(2,3,maps[20],defaults(maps[20])),[2*Math.E+1,3*Math.E]);
let checked=0;for(const s of maps){assert.ok(s.pages.every(p=>fs.existsSync(__dirname+`/../html/assets/page-${String(p).padStart(2,'0')}.png`)));const p=defaults(s);for(const x of [-3,0,3])for(const y of [-3,0,3]){assert.ok(map(x,y,s,p).every(Number.isFinite));checked++}for(const control of s.params)for(const boundary of [control.min,control.max]){assert.ok(map(1,.5,s,{...p,[control.key]:boundary}).every(Number.isFinite));checked++}}
console.log(`PASS: 22 maps, source image links, 8 reference identities and ${checked} finite-value evaluations.`);
