const PW=require('./pwenv');
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({executablePath:PW.CHROME});const p=await b.newPage({viewport:{width:1920,height:1080}});
await p.goto(PW.deckURL(process.env.F||'index.html')+'?static=1#1');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
const [s0,s1]=(process.env.R||'1-999').split('-').map(Number);
const n=await p.evaluate(()=>document.querySelectorAll('.slide').length);
for(let i=s0-1;i<Math.min(n,s1);i++){
 await p.evaluate(i=>window.__go(i),i);await p.waitForTimeout(200);
 const r=await p.evaluate(()=>{const sl=document.querySelector('.slide.active');const sc=document.getElementById('stage').getBoundingClientRect().width/1920;
  const tn=[];const w=document.createTreeWalker(sl,NodeFilter.SHOW_TEXT);let x;while(x=w.nextNode()){if(x.textContent.trim().length<2)continue;const e=x.parentElement;if(e.closest('svg'))continue;const cs=getComputedStyle(e);if(+cs.opacity<.05)continue;
   const rg=document.createRange();rg.selectNodeContents(x);for(const rr of rg.getClientRects()){const fs=parseFloat(cs.fontSize);tn.push({e,t:x.textContent.trim().slice(0,25),x1:rr.left/sc,x2:rr.right/sc,y1:rr.top/sc+fs*.22,y2:rr.bottom/sc-fs*.22})}}
  const out=[];for(let a=0;a<tn.length;a++)for(let c=a+1;c<tn.length;c++){const A=tn[a],B=tn[c];if(A.e==B.e)continue;
   const ox=Math.min(A.x2,B.x2)-Math.max(A.x1,B.x1),oy=Math.min(A.y2,B.y2)-Math.max(A.y1,B.y1);if(ox>4&&oy>2)out.push(`"${A.t}" × "${B.t}" (${oy.toFixed(0)}px)`)}
  // overflow out of slide
  return [...new Set(out)]});
 if(r.length)console.log('#'+(i+1),r.slice(0,5).join(' | '));}
await b.close()})()
