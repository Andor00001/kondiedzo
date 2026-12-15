const fs=require('fs');
let bad=0;
for(const f of fs.readdirSync('project').filter(x=>/^(Main|A\d)/.test(x))){
  const src=fs.readFileSync('project/'+f,'utf8');
  const js=src.match(/data-dc-script[^>]*>([\s\S]*?)<\/script>/)[1];
  const C=new Function('DCLogic',js+';return Component;')(class{constructor(p){this.props=p||{}} setState(o){Object.assign(this.state,o)}});
  const body=src.match(/<x-dc>([\s\S]*?)<\/x-dc>/)[1];
  const states=[{}, {goal:'fogy',gym:'minta',days:4,flags:{terd:true,derek:true},maker:'ok',sel:{mell:true,hat:true,comb:true,farizom:true,has:true,vadli:true},art:'a2',calView:'het',finished:true,done:{comb1:true,w2:true}}, {sel:{},m:{suly:'',mag:'',derek:'',mell:'',felkar:'',comb:''}}, {sel:{has:true},days:2,cat:'fogy'}];
  for(const st of states){
    const c=new C({}); Object.assign(c.state,st); const v=c.renderVals();
    const re=/<sc-for list="\{\{\s*([^}]+?)\s*\}\}" as="(\w+)"|<\/sc-for>|\{\{\s*([^}]+?)\s*\}\}/g; let m; const stack=[];
    const res=(path)=>{ const parts=path.split('.'); let o; let found=false; for(let i=stack.length-1;i>=0;i--){ if(stack[i].v===parts[0]){ if(stack[i].skip) return {skip:true}; o=stack[i].s; found=true; break; } } if(!found){ if(parts[0]==='true'||parts[0]==='false') return {ok:true}; o=v[parts[0]]; } for(const p of parts.slice(1)){ if(o==null) return {ok:false}; o=o[p]; } return {ok:o!==undefined,val:o}; };
    while((m=re.exec(body))){
      if(m[1]){ const r=res(m[1]); if(r.skip){stack.push({v:m[2],skip:true});continue;} if(!r.ok||!Array.isArray(r.val)){console.log(f,'LIST?',m[1]);bad++;stack.push({v:m[2],skip:true});continue;} if(!r.val.length){stack.push({v:m[2],skip:true});} else stack.push({v:m[2],s:r.val.find(x=>!x.blank)||r.val[0]}); }
      else if(m[0]==='</sc-for>') stack.pop();
      else { const r=res(m[3]); if(!r.skip&&!r.ok&&m[3]!=='t.cur'){console.log(f,'HOLE?',m[3],JSON.stringify(st).slice(0,40));bad++;} }
    }
    if(stack.length){console.log(f,'unbalanced');bad++;}
  }
  const o=(src.match(/<sc-if/g)||[]).length,cl=(src.match(/<\/sc-if>/g)||[]).length; if(o!==cl){console.log(f,'sc-if',o,cl);bad++;}
  for(const t of ['div','section','article','button','span','p','ul','ol','li','h1','h2','h3','figure','label','nav','header','footer','strong','svg']){const a=(body.match(new RegExp('<'+t+'[\\s>]','g'))||[]).length,b=(body.match(new RegExp('</'+t+'>','g'))||[]).length; if(a!==b){console.log(f,'TAG',t,a,b);bad++;}}
}
console.log('bad',bad);
const src=fs.readFileSync('project/Main.dc.html','utf8');const js=src.match(/data-dc-script[^>]*>([\s\S]*?)<\/script>/)[1];
const C=new Function('DCLogic',js+';return Component;')(class{constructor(p){this.props=p||{}} setState(o){Object.assign(this.state,o)}});
let c=new C({}),v=c.renderVals();console.log(v.today.map(x=>x.n+' | '+x.eqn+' | '+x.stats.map(s=>s.v).join(' / ')).join('\n'));console.log(v.doneTxt,v.timeTxt,v.nextTxt,JSON.stringify(v.calStats),v.legA,v.legB);
console.log(v.cells.filter(x=>x.isDay).map(x=>x.d+x.tag+(x.bg==='#151311'?'K':'')).join(' '));console.log(JSON.stringify(v.tiles),v.wPts,JSON.stringify(v.loadRows),JSON.stringify(v.foodTiles[0]));
c.state.gym='minta';v=c.renderVals();console.log(v.today.map(x=>x.n+' | '+x.eqn).join('\n'));
