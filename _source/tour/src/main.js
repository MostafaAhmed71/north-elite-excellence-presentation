import * as THREE from 'three';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
import {img} from './kit.js';import {exterior,lobby,wing} from './world.js';import {STEPS} from './steps.js';
const $=s=>document.querySelector(s),gsap=window.gsap,q=new URLSearchParams(location.search),STATIC=q.has('static');
const fail=()=>{document.body.classList.add('nogl');};
async function boot(){
  await Promise.all([document.fonts.load('800 40px Cairo','نخبة'),document.fonts.load('700 40px Cairo','نخبة'),document.fonts.load('400 40px Cairo','نخبة')]);
  let r;try{r=new THREE.WebGLRenderer({canvas:$('#gl'),antialias:true,powerPreference:'high-performance'});}catch(e){return fail();}
  r.toneMapping=THREE.NeutralToneMapping;r.toneMappingExposure=1;r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFShadowMap;r.shadowMap.autoUpdate=false;
  const T={logo:img('logo'),h:[1,2,3,4].map(i=>img('h'+i)),s:[1,2,3,4].map(i=>img('s'+i))};await Promise.all(img.wait);
  const scene=new THREE.Scene();scene.background=new THREE.Color('#e9f1ee');const pm=new THREE.PMREMGenerator(r);scene.environment=pm.fromScene(new RoomEnvironment(),.04).texture;
  const cam=new THREE.PerspectiveCamera(42,16/9,.1,600);
  const X=exterior(T),B=lobby(T),W=wing(T);const phi=18*Math.PI/180,ap=14*Math.cos(Math.PI/10);W.G.rotation.y=phi;W.G.position.set(-Math.sin(phi)*ap,0,-30-Math.cos(phi)*ap);scene.add(X.G,B.G,W.G);scene.updateMatrixWorld(true);
  const hemi=new THREE.HemisphereLight('#fff7e8','#d8c4a0',1);const sun=new THREE.DirectionalLight('#ffe0b0',3);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);sun.shadow.bias=-.0004;sun.shadow.normalBias=.04;scene.add(hemi,sun,sun.target);
  const sc=sun.shadow.camera;
  const Z={ext:{c:[0,0,4],s:[-20,24,24],h:34,k:3.0,col:'#ffd29a',he:.5,env:.28,exp:1},hall:{c:[0,0,-22],s:[9,30,9],h:26,k:2.1,col:'#ffe3b4',he:.78,env:.34,exp:1},w1:{l:[0,0,-24],s:[9,30,9],h:27,k:2.1,col:'#ffe3b4',he:.95,env:.36,exp:1.04},w2:{l:[0,0,-64],s:[9,24,16],h:22,k:1.7,col:'#fff3dc',he:1.15,env:.6,exp:1.08}};
  let zone='';const setZone=z=>{if(z===zone)return;zone=z;const o=Z[z];const c=o.c?new THREE.Vector3(...o.c):W.G.localToWorld(new THREE.Vector3(...o.l));sun.target.position.copy(c);sun.position.copy(c).add(new THREE.Vector3(...o.s));sun.intensity=o.k;sun.color.set(o.col);hemi.intensity=o.he;scene.environmentIntensity=o.env;r.toneMappingExposure=o.exp;sc.left=sc.bottom=-o.h;sc.right=sc.top=o.h;sc.near=1;sc.far=110;sc.updateProjectionMatrix();r.shadowMap.needsUpdate=true;};
  // ---- animated state
  const base={gate:0,door:0,gauge:0,d3:0,naf:0,rank:0,split:0,fly:0,scr:0,res:0,ev:0,done:0};
  const ST=[];let acc={...base};STEPS.forEach(s=>{acc={...acc,...(s.st||{})};ST.push({...acc});});
  const S={...base},o3=new THREE.Object3D(),col=new THREE.Color(),grey=new THREE.Color('#d9d2c2'),cl=(v)=>Math.min(1,Math.max(0,v)),ez=v=>1-Math.pow(1-cl(v),3);
  function apply(){
    X.gates.forEach(g=>g.rotation.y=g.userData.s*S.gate*1.5);X.leaf.forEach(g=>g.rotation.y=-g.userData.s*S.door*1.55);
    B.fills.forEach((f,i)=>{const h=Math.max(.01,f.userData.h*ez(S.gauge*1.3-i*.3));f.scale.y=h;f.position.y=.4+h/2;});
    const d=B.doors[2];d.lv.forEach(p=>p.rotation.y=p.userData.s*S.d3*1.75);[d.med,d.mt,d.ring].forEach(m=>{m.visible=S.d3<.02;});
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
  const wp=(p,l)=>l?W.G.localToWorld(new THREE.Vector3(...p)):new THREE.Vector3(...p);const m4=new THREE.Matrix4(),UP=new THREE.Vector3(0,1,0);
  const P=STEPS.map(s=>{const p=wp(s.cam,s.w),l=wp(s.look,s.w);return{p,q:new THREE.Quaternion().setFromRotationMatrix(m4.lookAt(p,l,UP)),l};});
  const pos=P[0].p.clone(),quat=P[0].q.clone();let cur=-1,tw=null,moving=false,t0=performance.now();
  function frame(){const t=(performance.now()-t0)/1000,a=STATIC?0:1;cam.position.copy(pos);cam.quaternion.copy(quat);cam.translateX(Math.sin(t*.27)*.10*a);cam.translateY(Math.sin(t*.21+1)*.05*a);cam.rotateY(Math.sin(t*.19)*.0035*a);
    const il=W.G.worldToLocal(pos.clone());const inW=pos.z<-20&&il.z<1;
    X.G.visible=pos.z>.2;B.skyP.visible=pos.z<2;B.G.visible=pos.z<13&&!(inW&&il.z<-14);W.G.visible=S.d3>.01;W.S.visible=il.z<-20||S.d3>.5;setZone(pos.z>-.1?'ext':!inW?'hall':il.z>-46?'w1':'w2');r.render(scene,cam);}
  function size(){const w=innerWidth,h=innerHeight;r.setPixelRatio(Math.min(devicePixelRatio,1.5)*(+q.get('q')||1));r.setSize(w,h,false);cam.aspect=w/h;cam.fov=w/h<16/9?2*Math.atan(Math.tan(21*Math.PI/180)*(16/9)/(w/h))*180/Math.PI:42;cam.updateProjectionMatrix();const s=Math.min(w/1920,h/1080);document.documentElement.style.setProperty('--s',s);}
  addEventListener('resize',size);size();
  // ---- UI
  const ui=$('#ui'),panels=STEPS.map((s,i)=>{const d=document.createElement('section');d.className='p '+(s.cls||'');d.innerHTML=s.html;ui.appendChild(d);return d;});
  const count=(d,now)=>d.querySelectorAll('[data-n]').forEach(e=>{const v=+e.dataset.n,f=e.dataset.f|0;if(now)return e.textContent=v.toFixed(f);const o={v:0};gsap.to(o,{v,duration:1.5,ease:'power2.out',delay:.25,onUpdate:()=>e.textContent=o.v.toFixed(f)});});
  function show(i,now){panels.forEach((d,k)=>{if(k!==i&&d.classList.contains('on')){d.classList.remove('on');}});const d=panels[i],s=STEPS[i];d.classList.add('on');document.body.dataset.scrim=s.scrim||'';document.body.classList.toggle('dk',!!s.dk);
    $('#pill').innerHTML=s.pill||'';$('#pill').classList.toggle('on',!!s.pill);document.querySelectorAll('#dots b').forEach((b,k)=>{b.classList.toggle('cur',s.dom===k+1);b.classList.toggle('ok',(s.st&&s.st.done||0)>0&&k===2);});$('#hud').classList.toggle('on',i>=4);
    count(d,now);if(!now)gsap.fromTo(d.querySelectorAll('.a'),{opacity:0,y:34},{opacity:1,y:0,duration:.85,stagger:.09,ease:'power3.out'});else d.querySelectorAll('.a').forEach(e=>{e.style.opacity=1;e.style.transform='none';});}
  function go(i,now){if(i<0||i>=STEPS.length||i===cur)return;const s=STEPS[i],from=cur;cur=i;history.replaceState(null,'','#'+(i+1));if(tw)tw.kill();gsap.killTweensOf(S);
    if(now||STATIC){pos.copy(P[i].p);quat.copy(P[i].q);Object.assign(S,ST[i]);apply();show(i,true);frame();return;}
    const fwd=i===from+1,jump=Math.abs(i-from)>1||(!fwd&&(STEPS[from].via||STEPS[from].fade))||(fwd&&s.fade);panels.forEach(d=>d.classList.remove('on'));document.body.dataset.scrim='';
    if(jump){tw=gsap.timeline();tw.to('#veil',{opacity:1,duration:.45,ease:'power2.in'}).add(()=>{pos.copy(P[i].p);quat.copy(P[i].q);Object.assign(S,ST[from]||base);const a={...ST[i]};if(!s.replay){Object.assign(S,a);}apply();}).to('#veil',{opacity:0,duration:.7}).add(()=>show(i),'-=.55');if(s.replay)tw.to(S,{...ST[i],duration:1.8,ease:'power1.inOut',onUpdate:apply},'-=.4');return;}
    const A=pos.clone(),Q0=quat.clone(),pts=[A,...(fwd&&s.via||[]).map(v=>wp(v,s.w)),P[i].p.clone()],cv=new THREE.CatmullRomCurve3(pts,false,'centripetal'),k={t:0},dur=s.dur||2.4;const lk=fwd&&s.via&&s.vlook?wp(s.vlook,s.w):null;const Q1=new THREE.Quaternion();
    tw=gsap.timeline();tw.to(k,{t:1,duration:dur,ease:'power2.inOut',onUpdate:()=>{cv.getPoint(k.t,pos);if(lk){m4.lookAt(pos,lk,UP);Q1.setFromRotationMatrix(m4);const a=Math.min(1,k.t/.3),b=Math.max(0,(k.t-.55)/.45);quat.copy(Q0).slerp(Q1,a*a*(3-2*a)).slerp(P[i].q,b*b*(3-2*b));}else{const e=k.t*k.t*(3-2*k.t);quat.copy(Q0).slerp(P[i].q,e);}}},0);
    const early=s.early||{},late={...ST[i]};Object.keys(early).forEach(n=>{delete late[n];tw.to(S,{[n]:early[n],duration:dur*.5,ease:'power2.inOut',onUpdate:apply},0);});
    tw.to(S,{...late,duration:1.7,ease:'power1.inOut',onUpdate:apply},Math.max(0,dur*.62));tw.add(()=>show(i),Math.max(.1,dur-.9));}
  // ---- appendix (original slides)
  const app=$('#app'),fr=$('#app iframe');const openApp=h=>{fr.src='../index.html#'+h;app.classList.add('on');$('#app button').focus();},closeApp=()=>{app.classList.remove('on');setTimeout(()=>fr.src='about:blank',400);window.focus();};$('#app button').onclick=e=>{e.stopPropagation();closeApp();};
  addEventListener('keydown',e=>{if(app.classList.contains('on')){if(e.key==='Escape'||e.key==='Backspace'){e.preventDefault();closeApp();}return;}
    const k=e.key;if(['ArrowLeft','ArrowDown','PageDown',' ','Enter'].includes(k)){e.preventDefault();go(cur+1);}else if(['ArrowRight','ArrowUp','PageUp','Backspace'].includes(k)){e.preventDefault();go(cur-1);}
    else if(k==='Home'||e.code==='KeyW')go(0);else if(k==='End')go(STEPS.length-1);else if(e.code==='KeyM')go(4);else if(e.code==='KeyF')document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen();});
  const ray=new THREE.Raycaster(),mp=new THREE.Vector2(),hit=e=>{mp.set(e.clientX/innerWidth*2-1,1-e.clientY/innerHeight*2);ray.setFromCamera(mp,cam);if(STEPS[cur].id==='doors'){const h=B.doors.findIndex(d=>ray.intersectObject(d.g,true).length);return h<0?null:()=>h===2?go(cur+1):openApp(['dom1','dom2','','dom4'][h]);}if(STEPS[cur].id==='ev'&&W.ev.some(g=>ray.intersectObject(g,true).length))return()=>openApp('sd-20');return null;};
  addEventListener('pointermove',e=>{document.body.style.cursor=hit(e)?'pointer':'';});
  addEventListener('click',e=>{const a=e.target.closest('[data-app]');if(a)return openApp(a.dataset.app);if(app.classList.contains('on'))return;const g=e.target.closest('[data-step]');if(g)return go(+g.dataset.step);const h=hit(e);if(h)return h();if(e.clientX>innerWidth*.8)go(cur-1);else go(cur+1);});
  addEventListener('contextmenu',e=>{e.preventDefault();go(cur-1);});
  const st=Math.min(STEPS.length,Math.max(1,+(location.hash.slice(1))||1))-1;Object.assign(S,ST[st]);apply();
  if(STATIC){window.__tour={n:STEPS.length,go:i=>go(i,true),r,size};go(st,true);}
  else{pos.copy(P[st].p);quat.copy(P[st].q);cur=st;r.compile(scene,cam);r.setAnimationLoop(frame);window.__tour={go,r,get cur(){return cur}};show(st);}
  document.body.classList.add('ready');
}
boot().catch(e=>{console.error(e);fail();});
