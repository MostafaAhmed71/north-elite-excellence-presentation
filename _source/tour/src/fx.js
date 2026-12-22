import * as THREE from 'three';
import {EffectComposer} from 'three/examples/jsm/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/examples/jsm/postprocessing/RenderPass.js';
import {UnrealBloomPass} from 'three/examples/jsm/postprocessing/UnrealBloomPass.js';
import {OutputPass} from 'three/examples/jsm/postprocessing/OutputPass.js';
import {ShaderPass} from 'three/examples/jsm/postprocessing/ShaderPass.js';
import {SMAAPass} from 'three/examples/jsm/postprocessing/SMAAPass.js';
import {N8AOPass} from 'n8ao';
import {tex} from './kit.js';
const PI=Math.PI;
// ---------- khatam (eight-point star) lattice
export const khatam=(px,lw,line,bg,n=1)=>{const t=tex(px,px,(g,W)=>{if(bg){g.fillStyle=bg;g.fillRect(0,0,W,W);}g.strokeStyle=line;g.lineJoin='miter';const u=W/n;for(let a=0;a<n;a++)for(let b=0;b<n;b++){const star=(R,l)=>{const r=R*.7654;g.lineWidth=l;g.beginPath();for(let k=0;k<16;k++){const q=k*PI/8,d=k%2?r:R;g[k?'lineTo':'moveTo']((a+.5)*u+Math.cos(q)*d*u,(b+.5)*u+Math.sin(q)*d*u);}g.closePath();g.stroke();};star(.5,lw*u);star(.27,lw*u*.7);
    g.lineWidth=lw*u*.7;for(let k=0;k<8;k++){const q=(k+.5)*PI/4;g.beginPath();g.moveTo((a+.5)*u+Math.cos(q)*.207*u,(b+.5)*u+Math.sin(q)*.207*u);g.lineTo((a+.5)*u+Math.cos(q)*.383*u,(b+.5)*u+Math.sin(q)*.383*u);g.stroke();}
    g.lineWidth=lw*u;[[0,0],[1,0],[0,1],[1,1]].forEach(([x,y])=>{const sx=x?-1:1,sy=y?-1:1;g.beginPath();g.moveTo((a+x+sx*.146)*u,(b+y+sy*.146)*u);g.lineTo((a+x)*u,(b+y)*u);g.stroke();});}});t.wrapS=t.wrapT=THREE.RepeatWrapping;return t;};
const holes=khatam(512,.075,'#fff',null);
export const latticeMat=(color,rep,o={})=>{const t=holes.clone();t.repeat.set(...rep);t.needsUpdate=true;return new THREE.MeshStandardMaterial({color,alphaMap:null,map:t,alphaTest:.5,side:THREE.DoubleSide,roughness:.4,metalness:.55,...o});};
export const lattice=(w,h,color,par,p,o={})=>{const g=new THREE.Group();g.position.set(...p);if(o.r)g.rotation.set(...o.r);const cell=o.cell||.95,m=latticeMat(color,[w/cell,h/cell],o.m);for(let i=0;i<(o.layers||3);i++){const q=new THREE.Mesh(new THREE.PlaneGeometry(w,h),m);q.position.z=-i*.035;q.castShadow=!!o.cast;q.receiveShadow=true;g.add(q);}par.add(g);return g;};
// ---------- polished floors: mirrored render sampled in the floor shader
export const U={tR:{value:null},mR:{value:new THREE.Matrix4()},kR:{value:0}};
export const gloss=(m,k=.5)=>{m.onBeforeCompile=s=>{s.uniforms.tR=U.tR;s.uniforms.mR=U.mR;s.uniforms.kR=U.kR;s.uniforms.gR={value:k};
  s.vertexShader=s.vertexShader.replace('void main() {','uniform mat4 mR;varying vec4 vR;varying vec3 vW;void main() {').replace('#include <project_vertex>','#include <project_vertex>\nvec4 wR=modelMatrix*vec4(transformed,1.);vR=mR*wR;vW=wR.xyz;');
  s.fragmentShader=s.fragmentShader.replace('void main() {','uniform sampler2D tR;uniform float kR,gR;varying vec4 vR;varying vec3 vW;void main() {').replace('#include <opaque_fragment>',`if(kR>0.){vec2 u=vR.xy/vR.w;vec3 c=vec3(0.);float wt=0.;for(int i=-2;i<=2;i++)for(int j=-1;j<=1;j++){vec2 o=vec2(float(j)*.0035,float(i)*.006);c+=min(texture2D(tR,u+o,1.6).rgb,vec3(2.5));wt+=1.;}c/=wt;
  float f=1.-clamp(dot(normalize(cameraPosition-vW),vec3(0.,1.,0.)),0.,1.);float a=kR*gR*(.32+.68*f*f);outgoingLight=mix(outgoingLight,c*mix(vec3(1.),diffuseColor.rgb*1.25,.45),a);}
  #include <opaque_fragment>`);};m.customProgramCacheKey=()=>'gloss'+k;return m;};
export const HIDE=[];const NOTEX=new THREE.DataTexture(new Uint8Array([0,0,0,255]),1,1);NOTEX.needsUpdate=true;
export class Mirror{constructor(){this.rt=new THREE.WebGLRenderTarget(960,540,{type:THREE.HalfFloatType,generateMipmaps:true,minFilter:THREE.LinearMipmapLinearFilter,samples:0});this.cam=new THREE.PerspectiveCamera();U.tR.value=this.rt.texture;}
  render(r,scene,cam){const v=this.cam,p=cam.getWorldPosition(new THREE.Vector3()),d=cam.getWorldDirection(new THREE.Vector3()),up=new THREE.Vector3(0,1,0).applyQuaternion(cam.quaternion);
    v.position.set(p.x,-p.y,p.z);v.up.set(up.x,-up.y,up.z).negate();v.lookAt(p.x+d.x,-(p.y+d.y),p.z+d.z);v.projectionMatrix.copy(cam.projectionMatrix);v.near=cam.near;v.far=cam.far;v.updateMatrixWorld();
    U.mR.value.set(.5,0,0,.5,0,.5,0,.5,0,0,.5,.5,0,0,0,1).multiply(v.projectionMatrix).multiply(v.matrixWorldInverse);
    const k=U.kR.value;U.kR.value=0;U.tR.value=NOTEX;const vis=HIDE.map(m=>m.visible);HIDE.forEach(m=>m.visible=false);const tm=r.toneMapping;r.toneMapping=THREE.NoToneMapping;r.setRenderTarget(this.rt);r.clear();r.render(scene,v);r.setRenderTarget(null);r.toneMapping=tm;U.tR.value=this.rt.texture;HIDE.forEach((m,i)=>m.visible=vis[i]);U.kR.value=k;}}
// ---------- final image
const Grade={uniforms:{tDiffuse:{value:null},v:{value:.28}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:`uniform sampler2D tDiffuse;uniform float v;varying vec2 u;void main(){vec3 c=texture2D(tDiffuse,u).rgb;float l=dot(c,vec3(.2126,.7152,.0722));c=mix(vec3(l),c,1.1);c=c*c*(3.-2.*c)*.34+c*.66;vec2 d=(u-.5)*vec2(1.,.82);c*=1.-v*smoothstep(.28,.78,length(d));gl_FragColor=vec4(c,1.);}`};
export class Post{constructor(r,scene,cam){this.r=r;const c=this.c=new EffectComposer(r,new THREE.WebGLRenderTarget(1,1,{type:THREE.HalfFloatType,samples:0}));this.rp=new RenderPass(scene,cam);c.addPass(this.rp);
    this.ao=new N8AOPass(scene,cam,1,1);Object.assign(this.ao.configuration,{aoRadius:1.1,distanceFalloff:.6,intensity:2.6,halfRes:true,depthAwareUpsampling:true,gammaCorrection:false,screenSpaceRadius:false,color:new THREE.Color('#1a0e05')});this.ao.setQualityMode('Medium');c.addPass(this.ao);
    this.bl=new UnrealBloomPass(new THREE.Vector2(256,256),.13,.6,1.0);c.addPass(this.bl);c.addPass(new OutputPass());c.addPass(new ShaderPass(Grade));this.sm=new SMAAPass(1,1);c.addPass(this.sm);}
  level(q){this.ao.enabled=q>=3;this.rp.enabled=q<3;}
  size(w,h,p){this.c.setPixelRatio(p);this.c.setSize(w,h);}
  render(){this.c.render();}}
// ---------- light shafts and dust
const shaftT=tex(64,256,(g,W,H)=>{const l=g.createLinearGradient(0,0,0,H);l.addColorStop(0,'rgba(255,240,210,.55)');l.addColorStop(1,'rgba(255,240,210,0)');g.fillStyle=l;g.fillRect(0,0,W,H);const m=g.createLinearGradient(0,0,W,0);m.addColorStop(0,'rgba(0,0,0,1)');m.addColorStop(.35,'rgba(0,0,0,0)');m.addColorStop(.65,'rgba(0,0,0,0)');m.addColorStop(1,'rgba(0,0,0,1)');g.globalCompositeOperation='destination-out';g.fillStyle=m;g.fillRect(0,0,W,H);});
export const shafts=(par,zs,H)=>zs.forEach((z,i)=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(2.6,H),new THREE.MeshBasicMaterial({map:shaftT,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,side:THREE.DoubleSide,opacity:.3}));m.position.set((i%2?.7:-.6),H/2,z);m.rotation.z=.14;par.add(m);HIDE.push(m);});
export class Dust{constructor(scene){const n=260,a=new Float32Array(n*3);for(let i=0;i<n;i++){a[i*3]=(Math.random()-.5)*16;a[i*3+1]=(Math.random()-.5)*8;a[i*3+2]=(Math.random()-.5)*16;}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(a,3));this.m=new THREE.Points(g,new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,uniforms:{t:{value:0},c:{value:new THREE.Vector3()}},vertexShader:'uniform float t;uniform vec3 c;varying float o;void main(){vec3 p=position;p.x+=sin(t*.12+p.y*2.)*.6;p.y+=t*.05;vec3 q=mod(p-c+vec3(8.,4.,8.),vec3(16.,8.,16.))-vec3(8.,4.,8.);vec4 v=viewMatrix*vec4(q+c,1.);o=smoothstep(.6,2.5,-v.z)*smoothstep(9.,5.,-v.z);gl_PointSize=9./-v.z+1.;gl_Position=projectionMatrix*v;}',fragmentShader:'varying float o;void main(){float d=length(gl_PointCoord-.5);gl_FragColor=vec4(1.,.88,.62,smoothstep(.5,0.,d)*.5*o);}'}));this.m.frustumCulled=false;scene.add(this.m);HIDE.push(this.m);}
  up(t,cam){this.m.material.uniforms.t.value=t;this.m.material.uniforms.c.value.copy(cam.position);}}
