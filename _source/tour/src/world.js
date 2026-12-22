import * as THREE from 'three';
import {C,M,mesh,box,cyl,arch,archPts,archFrame,wallWithArch,text,ao,img,palm,bush,floorTex,brickTex,stoneTex,tex,rnd} from './kit.js';
import {gloss,khatam,lattice,chandelier,shafts} from './fx.js';
import {alcove,skylight,HALLC} from './wings.js';
const PL=()=>M(C.plaster,{bump:1.2,roughness:.95}), GR=()=>M('#77797b',{bump:1.6,roughness:.95}), PI=Math.PI;
const ribs=(w,h,t,par,p)=>{ // terracotta ribbed door surround
  const g=new THREE.Group();g.position.set(...p);const m=M(C.terra,{roughness:.6});
  for(let i=0;i<7;i++){const k=i*t/7,ww=w+2*k+t/7*2,hh=h+k+t/7,d=.12+i*.035;const b=t/7*.72;
    box(b,hh,d,m,[-(w/2+k+t/14),hh/2,d/2],g);box(b,hh,d,m,[(w/2+k+t/14),hh/2,d/2],g);box(ww,b,d,m,[0,h+k+t/14,d/2],g);}
  par.add(g);return g;};

export function exterior(R){
  const G=new THREE.Group();
  const gt=brickTex.clone();gt.repeat.set(60,12);gt.needsUpdate=true;
  mesh(new THREE.PlaneGeometry(120,15),new THREE.MeshStandardMaterial({map:gt,roughness:.95}),[0,0,7],G,{r:[-PI/2,0,0],cast:false});
  mesh(new THREE.PlaneGeometry(500,300),M('#d9c39c',{roughness:1}),[0,-.06,-100],G,{r:[-PI/2,0,0],cast:false});
  mesh(new THREE.PlaneGeometry(500,60),M('#6d6a68',{roughness:1}),[0,-.05,45],G,{r:[-PI/2,0,0],cast:false});
  for(let i=-20;i<20;i++)box(1.6,.22,.4,M(i%2?'#2b2b2b':'#f3f0ea'),[i*1.62,.1,17.2],G);
  // blocks (staggered like the real façade)
  const blk=(x,w,h,z,d=14)=>{box(w,h,d,PL(),[x,h/2,z-d/2],G);box(w+.1,.25,d+.1,M('#e6ddcb'),[x,h+.1,z-d/2],G);};
  blk(-10.6,11.6,8.6,1.1);blk(-23,13,8,-.6);blk(8,6.6,8,.2);blk(14,5.6,8.3,.8);blk(26.5,8,8.1,.2);blk(35,9,7.7,.9);
  box(9,3,8,PL(),[-24,9.5,-9],G);box(6,2.4,5,PL(),[24,9.2,-8],G);box(4,1.8,4,PL(),[9,9,-9],G);
  [[-22,11.6,-8],[10,10.4,-8]].forEach(p=>{mesh(new THREE.SphereGeometry(1,24,16),M('#cfd8dc',{metalness:.4,roughness:.4}),p,G);});
  const winM=new THREE.MeshStandardMaterial({color:'#5d7a86',roughness:.15,metalness:.3,emissive:'#FFB85C',emissiveIntensity:0});const win=(x,y,z,w=1.3,h=.8)=>{box(w+.24,h+.24,.12,M('#fffaf0'),[x,y,z+.02],G);box(w,h,.1,winM,[x,y,z+.07],G);box(.06,h,.14,M('#8a6b4a'),[x,y,z+.08],G);};
  [[7,5.6,.2],[9.6,2.4,.2],[7,2.2,.2,.9],[14,5.4,.8],[25,5.4,.2],[28.6,2.4,.2],[34,5,.9],[-20,5.4,-.6],[-25,5.4,-.6],[-21,2.2,-.6],[37,2.2,.9]].forEach(a=>win(...a));
  text([{t:'القسم المتوسط والثانوي',s:1.15,c:'#A9762A',y:.5}],10,1.8,G,[-10.6,7.1,1.13],{px:110});
  // main portal
  archFrame(7,11.6,8,1.05,2.7,GR(),G,[0,0,-.2]);
  const rec=new THREE.Shape();archPts(rec,7,11.6,8);const dh=new THREE.Path();dh.moveTo(-1.35,0);dh.lineTo(-1.35,3.2);dh.lineTo(1.35,3.2);dh.lineTo(1.35,0);rec.holes.push(dh);
  mesh(new THREE.ExtrudeGeometry(rec,{depth:.3,bevelEnabled:false,curveSegments:40}),PL(),[0,0,-.3],G);win(0,7.4,0,1.5,.8);
  ribs(2.7,3.2,.62,G,[0,0,0]);
  text([{t:'مدخل المرحلة المتوسطة والثانوية',s:.42,c:'#1590A0',y:.5}],6,.7,G,[0,4.5,.03],{px:200});
  // second portal with logo
  archFrame(3.4,10,7.4,.9,2.3,GR(),G,[20,0,-.2]);const s2=arch(3.4,10,7.4);mesh(new THREE.ExtrudeGeometry(s2,{depth:.3,bevelEnabled:false}),PL(),[20,0,-.3],G);
  const cap=new THREE.Shape();cap.moveTo(-1.7,7);cap.lineTo(1.7,7);cap.lineTo(1.7,7.4);cap.bezierCurveTo(1.7,9,.68,9.77,0,10);cap.bezierCurveTo(-.68,9.77,-1.7,9,-1.7,7.4);cap.closePath();
  mesh(new THREE.ExtrudeGeometry(cap,{depth:.2,bevelEnabled:false}),M('#2a2a2c'),[20,0,1.9],G);
  const lg=new THREE.Mesh(new THREE.PlaneGeometry(1.9,1.42),new THREE.MeshBasicMaterial({map:R.logo,transparent:true}));lg.position.set(20,8.5,2.13);G.add(lg);
  text([{t:'متوسطة وثانوية',s:.25,c:'#F0A53A',y:.28},{t:'نخبة الشمال الأهلية',s:.25,c:'#F0A53A',y:.76}],3.3,.72,G,[20,7.35,2.12],{px:220});
  box(1.4,2.6,.1,M('#5d5f61'),[20,1.3,.05],G);
  // tent
  const tg=new THREE.BufferGeometry(),n=20,V=[],I=[];const hx=4.7,hz=3.9,e=5.3,pk=8.1;
  for(let a=0;a<=n;a++)for(let b=0;b<=n;b++){const u=a/n*2-1,v=b/n*2-1,r=Math.max(Math.abs(u),Math.abs(v)),q=Math.hypot(u,v)/1.414;const y=e+(pk-e)*Math.pow(1-r,1.7)+.5*Math.pow(q,3)-.18*(1-Math.abs(Math.abs(u)-Math.abs(v)))*r;V.push(u*hx,y,v*hz);}
  for(let a=0;a<n;a++)for(let b=0;b<n;b++){const i=a*(n+1)+b;I.push(i,i+1,i+n+1,i+1,i+n+2,i+n+1);}
  tg.setAttribute('position',new THREE.Float32BufferAttribute(V,3));tg.setIndex(I);tg.computeVertexNormals();
  mesh(tg,M('#cda878',{side:THREE.DoubleSide,roughness:.9,emissive:'#c79a62',emissiveIntensity:.22}),[0,0,6.6],G);
  [[-1,-1],[1,-1],[-1,1],[1,1]].forEach(([a,b])=>cyl(.08,.08,5.7,M('#b98f60'),[a*4.65,2.85,6.6+b*3.85],G,{seg:12}));
  [[-1],[1]].forEach(([a])=>box(9.4,.14,.14,M('#b98f60'),[0,5.3,6.6+a*3.85],G));
  // carpet
  box(6.6,.05,9.8,M('#5b2a86',{roughness:1}),[0,.03,6],G);box(.9,.06,9.8,M('#c21d2b',{roughness:1}),[-3.7,.03,6],G);box(.9,.06,9.8,M('#c21d2b',{roughness:1}),[3.7,.03,6],G);
  palm(G,[-2.55,0,1.1],1.15);palm(G,[2.55,0,1.1],1.15);
  // perimeter wall + gate + green pennants
  const W=(x,w)=>{box(w,2.7,.4,PL(),[x,1.35,14.6],G);box(w,.16,.56,M('#8b8d8f'),[x,2.76,14.6],G);[1,1.9].forEach(y=>box(w,.03,.42,M('#c9beac'),[x,y,14.6],G));};
  W(-20.6,34);W(20.6,34);[-3.6,3.6].forEach(x=>{box(.75,3.5,.8,GR(),[x,1.75,14.6],G);});
  const gates=[-1,1].map(s=>{const g=new THREE.Group();g.position.set(s*3.2,0,14.6);for(let i=0;i<11;i++)box(.13,2.6,.1,M(C.terra,{roughness:.6}),[-s*(.16+i*.29),1.35,0],g);[.35,2.4].forEach(y=>box(3.15,.14,.14,M('#8f4a20'),[-s*1.6,y,0],g));G.add(g);g.userData.s=s;return g;});
  const fg=new THREE.PlaneGeometry(1,.62,12,1);const fp=fg.attributes.position;for(let i=0;i<fp.count;i++)fp.setZ(i,Math.sin((fp.getX(i)+.5)*7)*.07);fg.computeVertexNormals();
  for(let i=0;i<14;i++){const x=(i<7?-1:1)*(6+(i%7)*4.4);cyl(.025,.025,1.7,M('#ddd'),[x,3.6,14.6],G,{seg:8});mesh(fg,M('#0c7a43',{side:THREE.DoubleSide}),[x+.52,4.1,14.6],G);}
  // town skyline
  for(let i=0;i<70;i++){const a=rnd()*PI,r=70+rnd()*90,h=2+rnd()*5;box(5+rnd()*9,h,5+rnd()*7,M(['#dfcfae','#d6c39f','#e8dcc2'][i%3]),[Math.cos(a)*r,h/2,-25-Math.sin(a)*r*.7],G,{cast:false});}
  // sky
  const sky=new THREE.Mesh(new THREE.SphereGeometry(260,32,20),new THREE.ShaderMaterial({uniforms:{n:{value:0}},side:THREE.BackSide,depthWrite:false,vertexShader:'varying vec3 p;void main(){p=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
   fragmentShader:`uniform float n;varying vec3 p;float h(vec2 v){return fract(sin(dot(v,vec2(127.1,311.7)))*43758.5);}float ns(vec2 v){vec2 i=floor(v),f=fract(v);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
   float fb(vec2 v){float s=0.,a=.5;for(int i=0;i<5;i++){s+=a*ns(v);v=v*2.03+7.;a*=.5;}return s;}
   void main(){vec3 d=normalize(p);float y=max(d.y,0.);vec3 c=mix(vec3(1.,.90,.72),vec3(.62,.82,.90),smoothstep(0.,.30,y));c=mix(c,vec3(.22,.52,.68),smoothstep(.2,.9,y));
   float cl=smoothstep(.50,.80,fb(d.xz/(y+.18)*1.25+3.))*smoothstep(.04,.22,y);c=mix(c,vec3(1.,.97,.92),cl*.75);vec3 s=normalize(vec3(-.75,.16,-.65));c+=vec3(1.,.72,.38)*pow(max(dot(d,s),0.),14.)*.35;vec3 k=mix(vec3(.05,.13,.20),vec3(.008,.022,.06),smoothstep(0.,.55,y));k+=vec3(.55,.27,.08)*exp(-y*13.)*.55;vec2 g=d.xz/(d.y+.35)*46.;vec2 gi=floor(g);float r=h(gi);vec2 gf=fract(g)-.5-(vec2(h(gi+3.),h(gi+9.))-.5)*.6;k+=vec3(1.,.95,.85)*step(.955,r)*smoothstep(.09,.0,length(gf))*smoothstep(.03,.2,y)*(r-.94)*22.;c=mix(c,k,n);gl_FragColor=vec4(c,1.);
   #include <colorspace_fragment>
   }`}));sky.renderOrder=-1;G.add(sky);
  // glass doors
  const leaf=[-1,1].map(s=>{const g=new THREE.Group();g.position.set(s*1.35,0,-.2);const gl=new THREE.MeshStandardMaterial({color:'#28363a',roughness:.08,metalness:.4,transparent:true,opacity:.62});box(1.33,3.18,.05,gl,[-s*.67,1.6,0],g,{cast:false});[.04,1.3].forEach(k=>box(.07,3.18,.09,M('#3c3e40'),[-s*k,1.6,0],g));[.04,3.14].forEach(y=>box(1.33,.08,.09,M('#3c3e40'),[-s*.67,y,0],g));g.userData.s=s;G.add(g);return g;});
  const lamps=[winM];const glow=new THREE.Group();G.add(glow);[[0,.6,3.4,0,9,0,'#FFB45A',160],[-10.6,.4,5,-10.6,7,1,'#FFC27A',90],[20,.5,4.5,20,8,0,'#FFB45A',90],[8,.4,5,8,6,0,'#FFC27A',60]].forEach(([x,y,z,a,b,c,col,i])=>{const l=new THREE.SpotLight(col,0,24,.62,.9,1.3);l.position.set(x,y,z);l.target.position.set(a,b,c);l.userData.i=i;glow.add(l,l.target);});
  return {G,gates,leaf,sky,lamps,glow};
}

export const DOM=[{n:'01',t:'الإدارة المدرسية',c:'#055E5B',a:54},{n:'02',t:'التعليم والتعلم',c:'#E8650A',a:18},{n:'03',t:'نواتج التعلم',c:'#D08C0C',a:-18},{n:'04',t:'البيئة المدرسية',c:'#2A9D90',a:-54}];
const slats=(par,w,z0,z1,y,st=1.25)=>{for(let z=z0;z>z1;z-=st)box(w,.42,.3,M('#fbf6ea'),[0,y,z],par);};
export function lobby(R){
  const G=new THREE.Group();const cz=-30,R0=14,ap=R0*Math.cos(PI/10);
  const fl=floorTex.clone();fl.repeat.set(9,9);fl.needsUpdate=true;
  mesh(new THREE.PlaneGeometry(40,48),gloss(new THREE.MeshStandardMaterial({map:fl,color:'#e9ddc9',roughness:.3}),.62),[0,0,-22],G,{r:[-PI/2,0,0],cast:false});
  // hall
  const zE=-18.7,L=18.4;const st=stoneTex.clone();st.repeat.set(5,.55);st.needsUpdate=true;const SM=new THREE.MeshStandardMaterial({map:st,roughness:.9});
  [-1,1].forEach(s=>{box(.4,7.5,L,PL(),[s*8.4,3.75,-.4-L/2],G);box(.1,1.35,L,SM,[s*8.17,.68,-.4-L/2],G);box(.16,.09,L,M('#8a5a34'),[s*8.14,1.4,-.4-L/2],G);
    ao(L,1.1,G,[s*8.1,.56,-.4-L/2],[0,-s*PI/2,0]);
    for(let i=0;i<4;i++){const z=-2.6-i*4.9;const p=new THREE.Group();p.position.set(s*7.75,0,z);const f=box(.7,7.5,.8,GR(),[0,3.75,0],p);G.add(p);}
    [-5,-9.9,-14.8].forEach(z=>bush(G,[s*7.6,0,z],1).rotation.y=PI/2);});
  // entrance back wall
  {const s=new THREE.Shape();s.moveTo(-8.4,0);s.lineTo(8.4,0);s.lineTo(8.4,7.5);s.lineTo(-8.4,7.5);const h=new THREE.Path();h.moveTo(-1.35,0);h.lineTo(-1.35,3.2);h.lineTo(1.35,3.2);h.lineTo(1.35,0);s.holes.push(h);mesh(new THREE.ExtrudeGeometry(s,{depth:.05,bevelEnabled:false}),PL(),[0,0,-.42],G);}
  skylight(G,17,-.9,zE,7.5,3.1);shafts(G,[-6,-12],7.4);
  [-1,1].forEach(s=>[-5.05,-9.95,-14.85].forEach(z=>{lattice(3.3,4.5,'#C99A3C',G,[s*8.12,4.0,z],{r:[0,-s*PI/2,0],cell:.82});const gl=new THREE.Mesh(new THREE.PlaneGeometry(3.3,4.5),new THREE.MeshBasicMaterial({color:'#FFD48A'}));gl.position.set(s*8.185,4.0,z);gl.rotation.y=-s*PI/2;G.add(gl);}));
  const skyP=mesh(new THREE.PlaneGeometry(60,70),new THREE.MeshBasicMaterial({color:'#dff0f3'}),[0,10.6,-24],G,{r:[PI/2,0,0],cast:false,recv:false});
  // rotunda
  const H=9.2;const panel=(deg,f)=>{const a=deg*PI/180,g=new THREE.Group();g.position.set(Math.sin(a)*ap,0,cz-Math.cos(a)*ap);g.rotation.y=-a;f(g);G.add(g);return g;};
  const doors=[];const leafM=DOM.map(d=>{const t=khatam(512,.035,'#E9B83F',d.c),k=khatam(512,.035,'#262626','#8a8a8a'),mm=khatam(512,.035,'#ffffff','#101010');[t,k,mm].forEach(q=>q.repeat.set(1/.733,1/.733));return new THREE.MeshPhysicalMaterial({map:t,roughnessMap:k,metalnessMap:mm,metalness:.85,roughness:1,clearcoat:.4,clearcoatRoughness:.3});});
  DOM.forEach((d,i)=>panel(d.a,g=>{
    wallWithArch(8.68,H,4.4,6.3,3.9,.4,PL(),g,[0,0,-.4]);archFrame(4.4,6.3,3.9,.5,.75,GR(),g,[0,0,-.38]);
    ribs(0,0,0,g,[0,-9,0]);
    text([{t:d.t,s:.74,c:d.c,y:.62},{t:'المجال '+['الأول','الثاني','الثالث','الرابع'][i],s:.34,c:'#7a6a55',w:700,y:.16}],7.6,1.75,g,[0,8.0,.03],{px:170});
    ao(8.6,1,g,[0,.5,.02],[0,0,0]);
    // back niche glow
    const niche=new THREE.Mesh(new THREE.PlaneGeometry(6,8),new THREE.MeshBasicMaterial({color:'#fff1cf'}));niche.position.set(0,3.4,-2.2);g.add(niche);
    const lv=[-1,1].map(s=>{const p=new THREE.Group();p.position.set(s*2.2,0,-.2);const sh=new THREE.Shape();// half arch
      const x=v=>-s*v;sh.moveTo(x(0),0);sh.lineTo(x(0),3.9);sh.bezierCurveTo(x(0),3.9+2.4*.62,x(2.2-.88),6.3-2.4*.09,x(2.18),6.3);sh.lineTo(x(2.18),0);sh.closePath();
      mesh(new THREE.ExtrudeGeometry(sh,{depth:.12,bevelEnabled:false,curveSegments:24}),leafM[i],[0,0,-.06],p);
      cyl(.045,.045,.9,M('#f6e3b4',{metalness:.7,roughness:.25}),[-s*1.98,1.5,.2],p,{seg:12});g.add(p);p.userData.s=s;return p;});
    const med=cyl(.62,.62,.12,M('#FEFAEE'),[0,3.3,.14],g,{r:[PI/2,0,0]});const mt=text([{t:d.n,s:.62,c:d.c,y:.54,ltr:1}],1.1,1.1,g,[0,3.3,.22],{px:260});
    const ring=mesh(new THREE.TorusGeometry(.66,.05,12,48),M('#E9B83F',{metalness:.8,roughness:.25}),[0,3.3,.18],g);
    doors.push({g,lv,med,mt,ring,d,niche,ok:text([{t:'✓',s:.8,c:d.c,y:.54}],1.1,1.1,g,[0,3.3,.23],{px:260})});
    // floor inlay
    const pl=box(1.5,.02,ap-3.4,M(d.c,{roughness:.35}),[0,.012,(ap-3.4)/2+.2],g,{cast:false});
    box(.08,.024,ap-3.4,M('#E9B83F',{metalness:.6,roughness:.3}),[.85,.013,(ap-3.4)/2+.2],g,{cast:false});box(.08,.024,ap-3.4,M('#E9B83F',{metalness:.6,roughness:.3}),[-.85,.013,(ap-3.4)/2+.2],g,{cast:false});
  }));
  [90,-90,126,-126].forEach(a=>panel(a,g=>{box(8.7,H,.4,PL(),[0,H/2,-.2],g);box(8.6,1.35,.1,SM,[0,.68,.05],g);ao(8.6,1,g,[0,.5,.12],[0,0,0]);bush(g,[0,0,.6],1.2);}));
  for(let i=0;i<10;i++){const a=i*36*PI/180;if(i===5)continue;box(.75,H,.75,GR(),[Math.sin(a)*(R0-.15),H/2,cz-Math.cos(a)*(R0-.15)],G,{r:[0,-a,0]});}
  {const s=new THREE.Shape();s.moveTo(-8.4,0);s.lineTo(8.4,0);s.lineTo(8.4,1.7);s.lineTo(-8.4,1.7);mesh(new THREE.ExtrudeGeometry(s,{depth:.4,bevelEnabled:false}),PL(),[0,7.5,-19],G);}
  for(let i=0;i<20;i++){const a=i*18*PI/180;const b=box(.3,.5,10.5,M('#fbf6ea'),[Math.sin(a)*8.6,H,cz-Math.cos(a)*8.6],G);b.rotation.y=-a;}
  mesh(new THREE.TorusGeometry(3.4,.22,14,60),M('#E9B83F',{metalness:.6,roughness:.35}),[0,H,cz],G,{r:[PI/2,0,0]});
  cyl(3.1,3.1,.03,M('#fffaf0',{roughness:.3}),[0,.015,cz],G,{cast:false,seg:72});mesh(new THREE.RingGeometry(3.0,3.25,72),M('#E9B83F',{metalness:.6,roughness:.3}),[0,.034,cz],G,{r:[-PI/2,0,0],cast:false});
  const lg=new THREE.Mesh(new THREE.PlaneGeometry(4.2,3.14),new THREE.MeshBasicMaterial({map:R.logo,transparent:true,polygonOffset:true,polygonOffsetFactor:-2}));lg.rotation.x=-PI/2;lg.position.set(0,.04,cz);G.add(lg);
  // gauge : two glass columns
  const ch=chandelier(G,[DOM[0].c==='#055E5B'?'#00776f':'#00776f','#F0580A','#F2A500','#1FB59F']);
  {const R2=khatam(512,.05,'#C99A3C',null);R2.repeat.set(9,9);const rm=new THREE.Mesh(new THREE.RingGeometry(3.3,9.2,96),new THREE.MeshStandardMaterial({map:R2,transparent:true,metalness:.75,roughness:.3,polygonOffset:true,polygonOffsetFactor:-1}));rm.rotation.x=-PI/2;rm.position.set(0,.006,cz);rm.receiveShadow=true;G.add(rm);lattice(6.6,6.6,'#C99A3C',G,[0,H+.05,cz],{r:[PI/2,0,0],cell:1.1,layers:2,cast:true});}
  const ga=new THREE.Group();ga.position.set(-3.3,0,-12.6);G.add(ga);
  cyl(2.3,2.45,.35,M('#fffaf0',{roughness:.4}),[0,.175,0],ga,{seg:64});cyl(2.02,2.02,.06,M(C.ink,{roughness:.3}),[0,.37,0],ga,{seg:64});
  const HH=4.2,fills=[];
  [[1.02,66,'المتوسطة',C.orange],[-1.02,69,'الثانوية',C.petrol]].forEach(([x,v,l,c])=>{
    const f=mesh(new THREE.CylinderGeometry(.5,.5,1,48),new THREE.MeshStandardMaterial({color:c,roughness:.25,emissive:c,emissiveIntensity:.25}),[x,.4,0],ga);f.userData.h=HH*v/100;fills.push(f);
    mesh(new THREE.CylinderGeometry(.62,.62,HH,48,1,true),new THREE.MeshPhysicalMaterial({color:'#e9fbfa',transparent:true,opacity:.2,roughness:.05,side:THREE.DoubleSide,depthWrite:false}),[x,.4+HH/2,0],ga,{cast:false});
    mesh(new THREE.TorusGeometry(.62,.02,8,48),M('#dff4f3'),[x,.4+HH,0],ga,{r:[PI/2,0,0]});
    const t=mesh(new THREE.TorusGeometry(.72,.05,10,48),new THREE.MeshStandardMaterial({color:'#FEAC24',emissive:'#FEAC24',emissiveIntensity:.8}),[x,.4+HH*.9,0],ga,{r:[PI/2,0,0]});
    text([{t:v+'%',s:.52,c:'#fff',y:.5,ltr:1}],1.2,.7,ga,[x,.4+HH*v/200,.66],{px:300});
    text([{t:l,s:.3,c:'#FEFAEE',y:.5}],1.7,.45,ga,[x,.62,.68],{px:300,bg:c,rad:.12});});
  text([{t:'هدف التميز 90%',s:.26,c:'#0B3B39',y:.52}],2.1,.42,ga,[0,.4+HH*.9,.86],{px:300,bg:'#FEAC24',rad:.2});
  return {G,doors,fills,skyP,ch};
}

export function wing(R){
  const G=new THREE.Group(),W=7.2,H=7.4,L=48;const fl=floorTex.clone();fl.repeat.set(4,12);fl.needsUpdate=true;
  mesh(new THREE.PlaneGeometry(16,L+2),gloss(new THREE.MeshStandardMaterial({map:fl,color:'#e9ddc9',roughness:.3}),.62),[0,.001,-L/2],G,{r:[-PI/2,0,0],cast:false});
  
  [-1,1].forEach(s=>{box(.4,H,L,M(HALLC[3],{bump:.9,roughness:.8}),[s*(W+.2),H/2,-L/2-.4],G);[-5.6,-19,-32,-44].forEach(z=>box(.7,H,.8,M('#F4EAD6',{bump:.6}),[s*(W-.2),H/2,z],G));});shafts(G,[-9,-22,-35],7.2);
  skylight(G,15,-.4,-L,H,2.6);mesh(new THREE.PlaneGeometry(30,L+4),new THREE.MeshBasicMaterial({color:'#dff0f3'}),[0,H+3,-L/2],G,{r:[PI/2,0,0],cast:false,recv:false});
  // --- Nafis bars, right wall
  const N=new THREE.Group();N.position.set(5.2,0,-13.2);N.rotation.y=-PI/2;G.add(N);alcove(N,-1.95,0,3.55,9.9,6.2);
  box(9.6,.95,1.9,M('#fffaf0',{roughness:.45}),[0,.475,0],N);box(9.7,.06,2,M('#D08C0C'),[0,.95,0],N);
  const bars=[],k=.062;[['الرياضيات',24.6,23.8,52.2],['العلوم',35.4,42.5,65.2],['القراءة',26.2,23.9,28.3]].forEach(([t,a,s,b],i)=>{const x=3.15-i*3.15;
    [[.82,a,'#B9B1A2','2025'],[0,s,'#7FA6A3','المملكة'],[-.82,b,i<2?C.petrol:C.orange,'2026']].forEach(([dx,v,c,l])=>{const m=box(.72,1,.72,M(c,{roughness:.45}),[x+dx,.98,0],N);const T=text([{t:v+'%',s:dx<0?.34:.25,c:dx<0?c:'#5c5346',y:.5,ltr:1}],1.5,.45,N,[x+dx,1,.0],{px:260});
      text([{t:l,s:.17,c:'#6b5f4d',w:700,y:.5}],.9,.26,N,[x+dx,.76,.97],{px:360});bars.push({m,T,h:v*k});});
    text([{t:t,s:.3,c:'#0B3B39',y:.5}],2.4,.44,N,[x,.34,.97],{px:320});});
  // --- rank rows, left wall
  const Q=new THREE.Group();Q.position.set(-5.7,0,-25.6);Q.rotation.y=PI/2;Q.scale.setScalar(.9);Q.position.y=.3;G.add(Q);alcove(Q,-1.6,0,3.3,10.6,6.8);
  const ranks=[];[[3.35,5,C.teal,'القدرات العامة'],[1.05,6,C.gold,'التحصيلي']].forEach(([y,r,c,l])=>{box(9.4,.12,.9,M('#fffaf0'),[0,y,0],Q);box(9.4,.18,.06,M(c),[0,y,.46],Q);
    for(let i=1;i<=39;i++){const x=4.4-(i-1)*.2316,me=i===r;const m=mesh(new THREE.CapsuleGeometry(me?.1:.062,me?1:.34,6,14),me?new THREE.MeshStandardMaterial({color:c,emissive:c,emissiveIntensity:.35,roughness:.35}):M('#B8925A',{roughness:.45}),[x,y+(me?.68:.3),me?.06:0],Q);if(me)ranks.push({m,y:y+.68});}
    const x=4.4-(r-1)*.2316;const b=text([{t:'المركز '+r,s:.3,c:'#0B3B39',y:.53}],1.6,.5,Q,[x,y+1.62,.1],{px:300,bg:c,rad:.24});
    text([{t:'1',s:.2,c:'#6b5f4d',y:.5}],.4,.3,Q,[4.4,y-.02+.0,.5],{px:300});text([{t:'39 مدرسة في الإدارة',s:.2,c:'#6b5f4d',w:700,y:.5}],2,.3,Q,[-3.6,y-.3,.42],{px:300});});
  // --- honour frames, right wall
  const Hn=new THREE.Group();Hn.position.set(W-.05,0,-38.2);Hn.rotation.y=-PI/2;Hn.scale.setScalar(.9);G.add(Hn);alcove(Hn,-.04,0,3.35,11,6.4);
  R.h.forEach((t,i)=>{const x=3.9-i*2.62,y=i%2?2.95:3.25;box(2.45,3.3,.12,M('#C6962E',{metalness:.55,roughness:.35}),[x,y,.06],Hn);const p=new THREE.Mesh(new THREE.PlaneGeometry(2.21,3.06),new THREE.MeshBasicMaterial({map:t,toneMapped:false}));const a=t.userData.a,f=2.21/3.06;if(a>f){t.repeat.set(f/a,1);t.offset.x=(1-f/a)/2;}else{t.repeat.set(1,a/f);t.offset.y=(1-a/f)*.4;}p.position.set(x,y,.13);Hn.add(p);
    const sp=mesh(new THREE.CylinderGeometry(.05,.07,.25,16),M('#333'),[x,y+2.05,.5],Hn,{r:[-.6,0,0]});});
  bush(Hn,[-2.2,0,.6],1.2);bush(Hn,[2.4,0,.6],1.2);

  // ===== SADARA hall =====
  const S=new THREE.Group();S.position.z=-48;G.add(S);const D=M('#0E4B49',{bump:.8,roughness:.9}),SW=9.4,SL=34,SH=8.6;
  wallWithArch(20,SH,6.2,6.6,4,.4,PL(),S,[0,0,0]);archFrame(6.2,6.6,4,.5,.7,GR(),S,[0,0,0]);
  text([{t:'صدارة',s:.8,c:C.orange,y:.52}],4,1,S,[0,7.0,.75],{px:220,bg:'rgba(0,0,0,0)'});
  const back=wallWithArch(20,SH,6.2,6.6,4,.05,D,S,[0,0,-.06]);
  mesh(new THREE.PlaneGeometry(20,SL),gloss(new THREE.MeshStandardMaterial({color:'#0e3a39',roughness:.25}),.75),[0,.002,-SL/2],S,{r:[-PI/2,0,0],cast:false});
  [-1,1].forEach(s=>{box(.4,SH,SL,D,[s*(SW+.2),SH/2,-SL/2],S);box(.05,.06,SL,new THREE.MeshBasicMaterial({color:'#FEAC24'}),[s*(SW-.03),.12,-SL/2],S,{cast:false});box(.05,.05,SL,new THREE.MeshBasicMaterial({color:'#2BB3A3'}),[s*(SW-.03),SH-.7,-SL/2],S,{cast:false});});
  box(20,SH,.4,D,[0,SH/2,-SL],S);box(20,.2,SL,M('#0a3533'),[0,SH+.1,-SL/2],S,{cast:false});
  // tiles 19/34/29
  const tiles=[];const add=(n,cols,x0,c)=>{for(let i=0;i<n;i++)tiles.push({x:x0-(i%cols)*.67,y:5.55-Math.floor(i/cols)*.67,c});};
  add(19,3,4.6,C.teal);add(34,5,2.2,C.orange);add(29,5,-1.55,C.gold);
  const im=new THREE.InstancedMesh(new THREE.BoxGeometry(.64,.64,.14),new THREE.MeshStandardMaterial({roughness:.4}),82);im.castShadow=im.receiveShadow=true;im.frustumCulled=false;const TG=new THREE.Group();TG.scale.setScalar(.88);TG.position.set(-.75,.45,-1.44);S.add(TG);TG.add(im);
  tiles.forEach((t,i)=>{t.px=(i%10-4.5)*.645;t.py=6.2-Math.floor(i/10)*.645-.3;t.pz=i>=80?-.16:0;if(i>=80){t.px=.32;t.py=3.3;}t.cx=(i%12-5.5)*1.35;t.cz=-3-Math.floor(i/12)*3.6;t.d=(i*37%82)/82;});
  const tl=[[3.93,'القراءة',19,C.teal],[.86,'الرياضيات',34,C.orange],[-2.89,'العلوم',29,C.gold]].map(([x,t,n,c])=>text([{t:t+' · '+n,s:.4,c,y:.5}],3,.6,TG,[x,6.3,-12],{px:220}));
  const one=text([{t:'درجة واحدة',s:.95,c:'#0B3B39',y:.5}],5.8,1.4,TG,[0,3.45,-11.86],{px:200});
  // screen
  const Sc=new THREE.Group();Sc.position.set(-2.6,0,-27);Sc.rotation.y=.05;S.add(Sc);box(11.5,6.75,.3,M('#0b1716',{roughness:.3,metalness:.3}),[0,4.25,-.17],Sc);box(11.7,.08,.36,new THREE.MeshBasicMaterial({color:'#FEAC24'}),[0,.82,-.17],Sc);
  const scr=R.s.map(t=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(11.1,6.35),new THREE.MeshBasicMaterial({map:t,transparent:true,opacity:0,toneMapped:false}));const a=t.userData.a,f=11.1/6.35;if(a>f){t.repeat.set(f/a,1);t.offset.x=(1-f/a)/2;}else{t.repeat.set(1,a/f);t.offset.y=1-a/f;}m.position.set(0,4.25,.01);Sc.add(m);return m;});
  // results
  const Rz=new THREE.Group();Rz.position.set(-6.6,0,-15);Rz.rotation.y=PI/2;S.add(Rz);box(7,.45,2.6,M('#F4EEE2',{roughness:.5}),[0,.22,0],Rz);
  const res=[[1.7,60,'#8FA9A6','القياس القبلي · 169 طالبًا'],[-1.7,76,C.orange,'القياس البعدي · 159 طالبًا']].map(([x,v,c,l])=>{const m=box(1.7,1,1.5,new THREE.MeshStandardMaterial({color:c,roughness:.4,emissive:c,emissiveIntensity:.12}),[x,.45,0],Rz);const T=text([{t:v+'%',s:.95,c:'#fff',y:.5,ltr:1}],3,1.2,Rz,[x,1,.2],{px:240});text([{t:l,s:.22,c:'#0B3B39',y:.5}],3.2,.36,Rz,[x,.22,1.32],{px:320});return{m,T,h:v*.055};});
  const line=box(7,.05,.05,new THREE.MeshBasicMaterial({color:'#FEAC24'}),[0,.45+80*.055,.8],Rz,{cast:false});const lt=text([{t:'مستهدف 80%',s:.26,c:'#0B3B39',y:.52}],1.6,.4,Rz,[0,.45+80*.055,.86],{px:300,bg:'#FEAC24',rad:.2});
  // evidence shelf
  const E=new THREE.Group();E.position.set(SW-.5,0,-17);E.rotation.y=-PI/2;E.scale.setScalar(.9);E.position.y=.25;S.add(E);const ev=[];
  const EV=[['خطة المبادرة','والجدول الزمني'],['مصفوفة المهارات','وبنك الأسئلة'],['نتائج الاختبار','التشخيصي'],['تقرير تحليل','الفجوات'],['خطة التدخلات','وسجلات التدريب'],['سجل التغذية الراجعة','والمتابعة'],['نتائج القياس','البعدي'],['تقرير مقارنة','النتائج'],['بطاقات نتائج','«نافس» الرسمية'],['التقرير الختامي','والتوصيات']];
  [.62,3.3].forEach(y=>{box(9.6,.14,.95,M('#B5793F',{roughness:.6}),[0,y,0],E);});box(9.6,.14,.95,M('#B5793F'),[0,5.98,0],E);[-4.8,4.8].forEach(x=>box(.14,5.5,.95,M('#B5793F'),[x,3.3,0],E));box(9.6,5.4,.06,M('#8b5a2e'),[0,3.3,-.44],E);
  EV.forEach((e,i)=>{const x=3.7-(i%5)*1.85,y=i<5?4.57:1.89,c=[C.petrol,C.orange,C.ochre,C.teal,'#0B3B39'][i%5];const g=new THREE.Group();g.position.set(x,y,.12);E.add(g);box(1.55,2.3,.3,M(c,{roughness:.5}),[0,0,0],g);
    text([{t:'SD-'+String(i+1).padStart(2,'0'),s:.3,c,y:.2,ltr:1},{t:e[0],s:.2,c:'#0B3B39',y:.52},{t:e[1],s:.2,c:'#0B3B39',y:.7}],1.34,1.75,g,[0,.1,.16],{px:330,bg:'#FEFAEE',rad:.08});ev.push(g);});
  return {G,bars,ranks,im,tiles,tl,one,scr,res,line,lt,ev,S,E,Rz};
}
