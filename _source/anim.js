const PW=require('./pwenv');
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({executablePath:PW.CHROME});const p=await b.newPage({viewport:{width:960,height:540}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
for(const n of (process.env.S||'6').split(',')){
await p.goto(PW.deckURL(process.env.F||'index.html')+'#'+(+n-1));await p.goto('about:blank');await p.goto(PW.deckURL(process.env.F||'index.html')+'#'+n);
for(const t of (process.env.T?process.env.T.split(',').map(Number):[150,450,800,1300,2600])){await p.waitForTimeout(t);await p.screenshot({path:`${PW.SHOTS}/a${n}_${t}.jpg`});}}
console.log('errs',errs.join('|'));await b.close()})()
