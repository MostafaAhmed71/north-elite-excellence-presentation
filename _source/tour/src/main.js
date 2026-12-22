import * as THREE from 'three';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
import {img} from './kit.js';import {exterior,lobby,wing} from './world.js';import {STEPS} from './steps.js';import {Mirror,Post,Star,Dust,U,HIDE} from './fx.js';import {FLAT} from './kit.js';import {buildWings,outcomesExtra,UP as UPD} from './wings.js';
const $=s=>document.querySelector(s),gsap=window.gsap,q=new URLSearchParams(location.search),STATIC=q.has('static');
const fail=()=>{document.body.classList.add('nogl');};
async function boot(){
  await Promise.all([document.fonts.load('800 40px Cairo','نخبة'),document.fonts.load('700 40px Cairo','نخبة'),document.fonts.load('400 40px Cairo','نخبة')]);
  let r;try{r=new THREE.WebGLRenderer({canvas:$('#gl'),antialias:false,powerPreference:'high-performance'});}catch(e){return fail();}
  r.toneMapping=THREE.NeutralToneMapping;r.toneMappingExposure=1;r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFShadowMap;r.shadowMap.autoUpdate=false;
  const T={logo:img('logo'),h:[1,2,3,4].map(i=>img('h'+i)),s:[1,2,3,4].map(i=>img('s'+i)),c:[1,2,4,5,6,7,8].map(i=>img('c'+i)),d:[1,2,3].map(i=>img('d'+i)),m:[1,2,3].map(i=>img('m'+i)),a:[1,2,4].map(i=>img('a'+i)),q:[1,2].map(i=>img('q'+i)),p:Object.fromEntries(Object.keys(window.TOUR_IMG).filter(k=>k.length>2&&k!=='logo').map(k=>[k,img(k)]))};await Promise.all(img.wait);
  const scene=new THREE.Scene();scene.background=new THREE.Color('#e9f1ee');const pm=new THREE.PMREMGenerator(r);scene.environment=pm.fromScene(new RoomEnvironment(),.04).texture;
  const cam=new THREE.PerspectiveCamera(42,16/9,.1,600);
  const X=exterior(T),B=lobby(T),W=wing(T);const ap=14*Math.cos(Math.PI/10);const WG=buildWings(T);WG[3]={G:W.G,H:[[W.S,-48],...outcomesExtra(W.G,T)]};for(let i=1;i<5;i++){const a=[54,18,-18,-54][i-1]*Math.PI/180,g=WG[i].G;g.rotation.y=-a;g.position.set(Math.sin(a)*ap,0,-30-Math.cos(a)*ap);scene.add(g);}scene.add(X.G,B.G);scene.updateMatrixWorld(true);
  FLAT.forEach(b=>HIDE.push(b));const mirror=new Mirror(),post=new Post(r,scene,cam),star=new Star(scene),dust=new Dust(scene);const key=new THREE.SpotLight('#ffe2b0',0,34,.62,.75,1.1);key.castShadow=true;key.shadow.mapSize.set(1024,1024);key.shadow.bias=-.0006;key.shadow.normalBias=.03;key.shadow.radius=4;scene.add(key,key.target);const hemi=new THREE.HemisphereLight('#fff7e8','#d8c4a0',1);const sun=new THREE.DirectionalLight('#ffe0b0',3);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);sun.shadow.bias=-.0004;sun.shadow.normalBias=.04;scene.add(hemi,sun,sun.target);
  const sc=sun.shadow.camera;
  const LT={ext:{s:[-20,24,24],h:34,k:3,col:'#ffd29a',he:.5,env:.28,exp:1,key:0},day:{s:[2.5,30,5],h:27,k:3.4,col:'#ffdca6',he:.95,env:.42,exp:1.02,key:17},dark:{s:[5,24,16],h:22,k:.5,col:'#fff3dc',he:.5,env:.4,exp:1.05,key:24}};
  let zone='',keyI=0;const setZone=(key,type,c,w)=>{const id=key+type;if(id===zone)return;zone=id;const o=LT[type];const v=new THREE.Vector3(...c);if(w)WG[w].G.localToWorld(v);const d=new THREE.Vector3(...o.s);if(w)d.applyAxisAngle(new THREE.Vector3(0,1,0),WG[w].G.rotation.y);sun.target.position.copy(v);sun.position.copy(v).add(d);sun.intensity=o.k;sun.color.set(o.col);hemi.intensity=o.he;scene.environmentIntensity=o.env;r.toneMappingExposure=o.exp;keyI=o.key;sc.left=sc.bottom=-o.h;sc.right=sc.top=o.h;sc.near=1;sc.far=110;sc.updateProjectionMatrix();r.shadowMap.needsUpdate=true;};
  // ---- animated state
  const base={};STEPS.forEach(s=>Object.keys(s.st||{}).forEach(k=>base[k]=0));
  const ST=[];let acc={...base};STEPS.forEach(s=>{acc={...acc,...(s.st||{})};ST.push({...acc});});
  const S={...base},o3=new THREE.Object3D(),col=new THREE.Color(),grey=new THREE.Color('#d9d2c2'),cl=(v)=>Math.min(1,Math.max(0,v)),ez=v=>1-Math.pow(1-cl(v),3);
  function apply(){
    X.gates.forEach(g=>g.rotation.y=g.userData.s*S.gate*1.5);X.leaf.forEach(g=>g.rotation.y=-g.userData.s*S.door*1.55);
    B.fills.forEach((f,i)=>{const h=Math.max(.01,f.userData.h*ez(S.gauge*1.3-i*.3));f.scale.y=h;f.position.y=.4+h/2;});
    B.doors.forEach((d,i)=>{const o=S['d'+(i+1)]||0,k=S['k'+(i+1)]||0;d.lv.forEach(p=>p.rotation.y=p.userData.s*o*1.75);[d.med,d.ring].forEach(m=>m.visible=o<.02);d.mt.visible=o<.02&&k<.5;d.ok.visible=o<.02&&k>=.5;d.niche.visible=o<.02;});B.ch.set([S.k1||0,S.k2||0,S.k3||0,S.k4||0]);UPD.forEach(f=>f(S));
    W.bars.forEach((b,i)=>{const h=Math.max(.01,b.h*ez(S.naf*2-i*.11));b.m.scale.y=h;b.m.position.y=.98+h/2;b.T.position.y=.98+h+.27;b.T.position.z=.42;b.T.material.opacity=ez(S.naf*2-i*.11);});
    W.ranks.forEach((k,i)=>{const e=ez(S.rank*1.4-i*.4);k.m.scale.setScalar(.3+.7*e);k.m.position.y=k.y-.45*(1-e);});
    W.tiles.forEach((t,i)=>{const a=ez(S.split*1.7-t.d*.7),f=cl(S.fly*1.7-t.d*.7),e=f*f*(3-2*f);const x=t.px+(t.x-t.px)*a,y=t.py+(t.y-t.py)*a,z=-12+t.pz*(1-a)+Math.sin(a*Math.PI)*(1.4+t.d*1.6);
      o3.position.set(x+(t.cx-x)*e,y+(8.35-y)*e,z+(t.cz-z)*e);o3.rotation.set(Math.PI/2*e+Math.sin(a*Math.PI)*(t.d-.5)*2,Math.sin(a*Math.PI)*(t.d-.3)*2.4,0);o3.scale.setScalar(1-.1*a);o3.updateMatrix();W.im.setMatrixAt(i,o3.matrix);W.im.setColorAt(i,col.copy(grey).lerp(new THREE.Color(t.c),a));});
    W.im.instanceMatrix.needsUpdate=true;W.im.instanceColor.needsUpdate=true;W.one.material.opacity=1-cl(S.split*4);W.tl.forEach(l=>l.material.opacity=cl(S.split*3-2)*(1-cl(S.fly*4)));
    W.scr.forEach((m,i)=>{m.material.opacity=S.scr<=.01?0:cl(1-Math.abs(Math.max(1,S.scr)-1-i))*cl(S.scr);m.visible=m.material.opacity>.003;m.position.z=.01+i*.004;});
    W.res.forEach((b,i)=>{const h=Math.max(.01,b.h*ez(S.res*1.5-i*.5));b.m.scale.y=h;b.m.position.y=.45+h/2;b.T.position.set(b.m.position.x,.45+h-.75,.78);b.T.material.opacity=ez(S.res*1.5-i*.5);});W.line.scale.x=Math.max(.001,ez(S.res*2-1));W.lt.material.opacity=cl(S.res*4-3);
    W.E.visible=S.ev>.001;W.Rz.visible=S.res>.001;W.ev.forEach((g,i)=>{const e=ez(S.ev*2-i*.1);g.position.z=.12+(1-e)*1.6;g.visible=e>.01;g.rotation.y=(1-e)*1.2;});
    r.shadowMap.needsUpdate=true;}
  // ---- camera
  const wp=(p,l)=>l?WG[l].G.localToWorld(new THREE.Vector3(...p)):new THREE.Vector3(...p);const m4=new THREE.Matrix4(),UP=new THREE.Vector3(0,1,0);
  const P=STEPS.map(s=>{const p=wp(s.cam,s.w),l=wp(s.look,s.w);return{p,q:new THREE.Quaternion().setFromRotationMatrix(m4.lookAt(p,l,UP)),l};});
  const kt=P[0].l.clone(),kp=P[0].p.clone(),ks=new THREE.Vector3(),sv=new THREE.Vector3(),NC=new THREE.Color('#8fb4e8'),lead={on:false,p:new THREE.Vector3()};let Q=q.has('lq')?+q.get('lq'):3,fc=0,ft=0;post.level(Q);const pos=P[0].p.clone(),quat=P[0].q.clone();let lastW=0,cur=-1,tw=null,moving=false,t0=performance.now();
  function frame(){const t=(performance.now()-t0)/1000,a=STATIC?0:1;cam.position.copy(pos);cam.quaternion.copy(quat);cam.translateX(Math.sin(t*.27)*.10*a);cam.translateY(Math.sin(t*.21+1)*.05*a);cam.rotateY(Math.sin(t*.19)*.0035*a);
    const cw=(STEPS[cur]&&STEPS[cur].w)||lastW||3;if(STEPS[cur]&&STEPS[cur].w)lastW=STEPS[cur].w;const il=WG[cw].G.worldToLocal(pos.clone()),inW=pos.z<-16&&il.z<1&&Math.abs(il.x)<9.5;
    X.G.visible=pos.z>.2;B.skyP.visible=pos.z<2;B.G.visible=pos.z<13&&!(inW&&il.z<-14);
    for(let i=1;i<5;i++)WG[i].G.visible=i===cw&&(S['d'+i]||0)>.01;WG[cw].H.forEach(([h,z],i)=>h.visible=il.z<z+(i?6:62)&&il.z>z-36);
    if(pos.z>-.1)setZone('ext','ext',[0,0,4]);else if(!inW){setZone('hall','day',[0,0,-22]);keyI=6;}else{const dk=WG[cw].H.some(([h,z])=>il.z<z+2&&il.z>z-36);const zc=STEPS[cur]&&STEPS[cur].w?STEPS[cur].cam[2]:il.z;setZone(cw+'_'+Math.round(zc),dk?'dark':'day',[0,0,dk?Math.min(zc,-56)-3:zc-(zc>-4?20:0)],cw);}
    const T=(performance.now()-t0)/1000,dt=STATIC?0:Math.min(.1,T-(frame.p||0));frame.p=T;const snap=STATIC;
    const ext=zone.startsWith('ext'),N=S.night||0;X.sky.material.uniforms.n.value=N;if(ext){sun.intensity=3*(1-N)+.35*N;sun.color.set('#ffd29a').lerp(NC,N);hemi.intensity=.5*(1-N)+.22*N;scene.environmentIntensity=.28*(1-N)+.08*N;}X.lamps.forEach(m=>m.emissiveIntensity=N*2.2);X.glow.visible=N>.01;X.glow.children.forEach(l=>{if(l.isLight)l.intensity=l.userData.i*N;});
    // key light follows the framed subject
    const st=P[Math.max(0,cur)];kt.lerp(st.l,snap?1:1-Math.exp(-dt*4));ks.copy(st.p).lerp(st.l,.42);ks.y=6.7;kp.lerp(ks,snap?1:1-Math.exp(-dt*4));if(snap||key.position.distanceToSquared(kp)>.0004)r.shadowMap.needsUpdate=true;key.position.copy(kp);key.target.position.copy(kt);key.target.updateMatrixWorld();key.intensity+=((ext?0:keyI)-key.intensity)*(snap?1:1-Math.exp(-dt*4));key.visible=key.intensity>.5;
    // North Star
    const id=STEPS[cur]&&STEPS[cur].id||'';let sg=1;if(STEPS[cur]&&STEPS[cur].star){sv.set(...STEPS[cur].star);sg=STEPS[cur].sg||1;}else if(id.startsWith('doors')){sv.set(0,7,-29.3);sg=.01;}else{const z=6;sv.set(.115*z*2*.384*cam.aspect*.98,.375*z*2*.384*1.02,-z).applyQuaternion(cam.quaternion).add(cam.position);sg=.62;}
    if(lead.on){sv.copy(lead.p);sg=.9;}star.hide(ext&&!STEPS[cur].star&&!lead.on);star.to(sv,dt,snap,sg);star.spin(T,cam);dust.m.visible=!ext;dust.up(T,cam);
    U.kR.value=Q>=2&&!ext?1:0;if(U.kR.value)mirror.render(r,scene,cam);if(Q>=1)post.render();else r.render(scene,cam);
    if(!STATIC&&!q.has('hq')){fc++;ft+=dt;if(fc>=50){const ms=ft/fc*1000;if(ms>34&&T>2.5&&Q>0){Q--;post.level(Q);if(Q<2)size();}fc=0;ft=0;}}}
  function size(){const w=innerWidth,h=innerHeight;const pr=Math.min(devicePixelRatio,Q>=3?1.5:Q>=2?1.25:1)*(+q.get('q')||1);r.setPixelRatio(pr);r.setSize(w,h,false);post.size(w,h,pr);cam.aspect=w/h;cam.fov=w/h<16/9?2*Math.atan(Math.tan(21*Math.PI/180)*(16/9)/(w/h))*180/Math.PI:42;cam.updateProjectionMatrix();const s=Math.min(w/1920,h/1080);document.documentElement.style.setProperty('--s',s);}
  addEventListener('resize',size);size();
  // ---- UI
  const ui=$('#ui'),panels=STEPS.map((s,i)=>{const d=document.createElement('section');d.className='p '+(s.cls||'');d.innerHTML=s.html;ui.appendChild(d);return d;});
  const count=(d,now)=>d.querySelectorAll('[data-n]').forEach(e=>{const v=+e.dataset.n,f=e.dataset.f|0,sp=e.dataset.sep,F=x=>sp?Math.round(x).toLocaleString('en-US'):x.toFixed(f);if(now)return e.textContent=F(v);const o={v:0};gsap.to(o,{v,duration:1.5,ease:'power2.out',delay:.25,onUpdate:()=>e.textContent=F(o.v)});});
  function show(i,now){panels.forEach((d,k)=>{if(k!==i&&d.classList.contains('on')){d.classList.remove('on');}});const d=panels[i],s=STEPS[i];d.classList.add('on');document.body.dataset.scrim=s.scrim||'';document.body.classList.toggle('dk',!!s.dk);
    $('#pill').innerHTML=s.pill||'';$('#pill').classList.toggle('on',!!s.pill);document.querySelectorAll('#dots b').forEach((b,k)=>{b.classList.toggle('cur',s.dom===k+1);b.classList.toggle('ok',(ST[i]['k'+(k+1)]||0)>0);});$('#hud').classList.toggle('on',i>=5);
    count(d,now);if(!now)gsap.fromTo(d.querySelectorAll('.a'),{opacity:0,y:34},{opacity:1,y:0,duration:.85,stagger:.09,ease:'power3.out'});else d.querySelectorAll('.a').forEach(e=>{e.style.opacity=1;e.style.transform='none';});}
  function go(i,now){if(i<0||i>=STEPS.length||i===cur)return;const s=STEPS[i],from=cur;cur=i;history.replaceState(null,'','#'+(i+1));if(tw)tw.kill();lead.on=false;gsap.killTweensOf(S);document.body.classList.toggle('real',!!s.real);if(s.real){const v=$('#real');v.currentTime=0;v.play().catch(()=>{});}
    if(now||STATIC){pos.copy(P[i].p);quat.copy(P[i].q);Object.assign(S,ST[i]);apply();show(i,true);frame();return;}
    const fwd=i===from+1,jump=Math.abs(i-from)>1||(!fwd&&(STEPS[from].via||STEPS[from].fade))||(fwd&&s.fade);panels.forEach(d=>d.classList.remove('on'));document.body.dataset.scrim='';
    if(jump){tw=gsap.timeline();tw.to('#veil',{opacity:1,duration:.45,ease:'power2.in'}).add(()=>{pos.copy(P[i].p);quat.copy(P[i].q);Object.assign(S,ST[from]||base);const a={...ST[i]};if(!s.replay){Object.assign(S,a);}apply();}).to('#veil',{opacity:0,duration:.7}).add(()=>show(i),'-=.55');if(s.replay)tw.to(S,{...ST[i],duration:1.8,ease:'power1.inOut',onUpdate:apply},'-=.4');return;}
    const A=pos.clone(),Q0=quat.clone(),pts=[A,...(fwd&&s.via||[]).map(v=>wp(v,s.w)),P[i].p.clone()],cv=new THREE.CatmullRomCurve3(pts,false,'centripetal'),k={t:0},dur=s.dur||2.4;const wv=new THREE.Vector3(),wt=new THREE.Vector3();const lk=fwd&&s.via&&s.vlook?wp(s.vlook,s.w):null;const Q1=new THREE.Quaternion();
    tw=gsap.timeline();tw.to(k,{t:1,duration:dur,ease:'power2.inOut',onStart:()=>{lead.on=true},onComplete:()=>{lead.on=false},onUpdate:()=>{cv.getPoint(k.t,pos);{const u=Math.min(1,k.t+.16);cv.getPoint(u,lead.p);const g=wv.copy(P[i].l).sub(P[i].p).normalize();cv.getTangent(Math.min(.98,u),wt);wt.lerp(g,Math.pow(k.t,1.5)).normalize();lead.p.addScaledVector(wt,4.6);lead.p.y=Math.min(lead.p.y+.9,6.3);if(k.t>.8)lead.on=false;}if(lk){m4.lookAt(pos,lk,UP);Q1.setFromRotationMatrix(m4);const a=Math.min(1,k.t/.3),b=Math.max(0,(k.t-.55)/.45);quat.copy(Q0).slerp(Q1,a*a*(3-2*a)).slerp(P[i].q,b*b*(3-2*b));}else{const e=k.t*k.t*(3-2*k.t);quat.copy(Q0).slerp(P[i].q,e);}}},0);
    const early=s.early||{},late={...ST[i]};Object.keys(early).forEach(n=>{delete late[n];tw.to(S,{[n]:early[n],duration:dur*.5,ease:'power2.inOut',onUpdate:apply},0);});
    tw.to(S,{...late,duration:s.late||1.7,ease:'power1.inOut',onUpdate:apply},Math.max(0,dur*.62));tw.add(()=>show(i),Math.max(.1,dur-.9));}
  // ---- appendix (original slides)
  const app=$('#app'),fr=$('#app iframe');const openApp=h=>{fr.src=(location.protocol==='file:'?'../index.html?deck=1#':'../?deck=1#')+h;app.classList.add('on');$('#app button').focus();},closeApp=()=>{app.classList.remove('on');setTimeout(()=>fr.src='about:blank',400);window.focus();};$('#app button').onclick=e=>{e.stopPropagation();closeApp();};
  addEventListener('keydown',e=>{if(app.classList.contains('on')){if(e.key==='Escape'||e.key==='Backspace'){e.preventDefault();closeApp();}return;}
    const k=e.key;if(['ArrowLeft','ArrowDown','PageDown',' ','Enter'].includes(k)){e.preventDefault();go(cur+1);}else if(['ArrowRight','ArrowUp','PageUp','Backspace'].includes(k)){e.preventDefault();go(cur-1);}
    else if(k==='Home'||e.code==='KeyW')go(0);else if(k==='End')go(STEPS.length-1);else if(e.code==='KeyM'){let j=cur;while(j>5&&!(STEPS[j].id||'').startsWith('doors'))j--;go(Math.max(5,j));}else if(/^Digit[1-4]$/.test(e.code))go(STEPS.findIndex(s=>s.enter===+e.code[5]));else if(e.code==='KeyF')document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen();});
  const ray=new THREE.Raycaster(),mp=new THREE.Vector2(),hit=e=>{mp.set(e.clientX/innerWidth*2-1,1-e.clientY/innerHeight*2);ray.setFromCamera(mp,cam);if((STEPS[cur].id||'').startsWith('doors')){const h=B.doors.findIndex(d=>ray.intersectObject(d.g,true).length);return h<0?null:()=>go(STEPS.findIndex(s=>s.enter===h+1));}if(STEPS[cur].id==='ev'&&W.ev.some(g=>ray.intersectObject(g,true).length))return()=>openApp('sd-20');return null;};
  addEventListener('pointermove',e=>{document.body.style.cursor=hit(e)?'pointer':'';});
  addEventListener('click',e=>{const a=e.target.closest('[data-app]');if(a)return openApp(a.dataset.app);if(app.classList.contains('on'))return;const g=e.target.closest('[data-step]');if(g)return go(+g.dataset.step);const h=hit(e);if(h)return h();if(e.clientX>innerWidth*.8)go(cur-1);else go(cur+1);});
  addEventListener('contextmenu',e=>{e.preventDefault();go(cur-1);});
  const st=Math.min(STEPS.length,Math.max(1,+(location.hash.slice(1))||1))-1;Object.assign(S,ST[st]);apply();
  if(STATIC){window.__tour={n:STEPS.length,go:i=>go(i,true),r,size};go(st,true);}
  else{pos.copy(P[st].p);quat.copy(P[st].q);cur=st;r.compile(scene,cam);r.setAnimationLoop(frame);window.__tour={go,r,get cur(){return cur}};show(st);}
  document.body.classList.toggle('real',!!STEPS[cur].real);if(STEPS[cur].real&&!STATIC)$('#real').play().catch(()=>{});document.body.classList.add('ready');
}
boot().catch(e=>{console.error(e);fail();});
