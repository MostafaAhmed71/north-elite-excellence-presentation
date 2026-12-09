const PW=require('./pwenv');
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({executablePath:PW.CHROME});const p=await b.newPage({viewport:{width:1920,height:1080}});
await p.goto(PW.deckURL(process.env.F||'index.html')+'?static=1#1');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
const n=await p.evaluate(()=>document.querySelectorAll('.slide').length);
for(let i=0;i<n;i++){
 await p.evaluate(i=>window.__go(i),i);await p.waitForTimeout(250);
 const r=await p.evaluate(()=>{
  const sl=document.querySelector('.slide.active');const st=document.getElementById('stage');const sc=st.getBoundingClientRect().width/1920;
  const els=[...sl.querySelectorAll('*')].filter(e=>{if(e.closest('.bframe')||e.closest('svg'))return false;const t=[...e.childNodes].some(c=>c.nodeType==3&&c.textContent.trim().length>1);if(!t)return false;const cs=getComputedStyle(e);return cs.visibility!='hidden'&&cs.display!='none'&&+cs.opacity>0.05;});
  const boxes=els.map(e=>{const rs=[...e.getClientRects()];if(!rs.length)return null;let x1=1e9,y1=1e9,x2=-1e9,y2=-1e9;
    // use text range for tight box
    const rg=document.createRange();rg.selectNodeContents(e);const rr=rg.getBoundingClientRect();
    const fs=parseFloat(getComputedStyle(e).fontSize);return {e,t:e.textContent.trim().slice(0,30),x1:rr.left/sc,y1:rr.top/sc+fs*0.3,x2:rr.right/sc,y2:rr.bottom/sc-fs*0.28,fs}}).filter(b=>b&&b.x2-b.x1>2);
  const out=[];
  for(let a=0;a<boxes.length;a++)for(let c=0;c<boxes.length;c++){if(a==c)continue;const A=boxes[a],B=boxes[c];
    if(A.e.contains(B.e)||B.e.contains(A.e))continue;
    const hx=Math.min(A.x2,B.x2)-Math.max(A.x1,B.x1); if(hx<20)continue;
    // B below A
    const gap=B.y1-A.y2; const ov=Math.min(A.y2,B.y2)-Math.max(A.y1,B.y1);
    if(A.y1<B.y1 && gap<Math.max(6,Math.min(A.fs,B.fs)*0.25)) out.push(`GAP ${gap.toFixed(0)}px: "${A.t}" / "${B.t}"`);
  }
  return [...new Set(out)];
 });
 if(r.length) console.log('#'+(i+1), r.slice(0,6).join(' || '));
}
await b.close()})()
