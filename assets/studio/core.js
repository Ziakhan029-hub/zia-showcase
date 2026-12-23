/* ================= CORE: renderer, post-processing, textures, sculpting ================= */
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const V=(x=0,y=0,z=0)=>new THREE.Vector3(x,y,z),TAU=Math.PI*2,clamp=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),lerp=(a,b,t)=>a+(b-a)*t,sstep=(a,b,x)=>{x=clamp((x-a)/(b-a));return x*x*(3-2*x)};
const mix=a=>{a=[...a];for(let i=a.length-1;i>0;i--){const j=Math.random()*(i+1)|0;[a[i],a[j]]=[a[j],a[i]]}return a};
let seed=7;const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647};
const cv=$('#cv'),R=new THREE.WebGLRenderer({canvas:cv,antialias:false,powerPreference:'high-performance'});
R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFShadowMap;R.toneMapping=THREE.NoToneMapping;R.info.autoReset=true;
const S=new THREE.Scene();S.background=new THREE.Color(0x2f6fde);
const cam=new THREE.PerspectiveCamera(28,1,1,60);

/* own HDR pipeline: MSAA half-float scene -> bloom chain -> ACES, vignette, grain */
const Post=(()=>{const HF={type:THREE.HalfFloatType,minFilter:THREE.LinearFilter,magFilter:THREE.LinearFilter};
 const main=new THREE.WebGLRenderTarget(4,4,{...HF,samples:4}),N=6,half={...HF,depthBuffer:false},aoA=new THREE.WebGLRenderTarget(4,4,half),aoB=new THREE.WebGLRenderTarget(4,4,half),blur=new THREE.WebGLRenderTarget(4,4,half),dn=[...Array(N)].map(()=>new THREE.WebGLRenderTarget(4,4,{...HF,depthBuffer:false})),up=[...Array(N-1)].map(()=>new THREE.WebGLRenderTarget(4,4,{...HF,depthBuffer:false}));
 const sc=new THREE.Scene(),oc=new THREE.OrthographicCamera(-1,1,1,-1,0,1),q=new THREE.Mesh(new THREE.PlaneGeometry(2,2));q.frustumCulled=false;sc.add(q);
 const vs='varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}';
 const mat=(fs,u)=>new THREE.ShaderMaterial({vertexShader:vs,fragmentShader:'varying vec2 v;'+fs,uniforms:u,depthTest:false,depthWrite:false});
 const D=mat(`uniform sampler2D t;uniform vec2 p;uniform float first;vec3 s(vec2 o){vec3 c=texture2D(t,v+o*p).rgb;if(!(c.r+c.g+c.b<1e4))c=vec3(0.);if(first>.5){float l=max(c.r,max(c.g,c.b));c*=smoothstep(.85,1.9,l);c=min(c,vec3(9.));}return c;}
 void main(){vec3 c=s(vec2(0.))*4.;c+=s(vec2(-1.,-1.))+s(vec2(1.,-1.))+s(vec2(-1.,1.))+s(vec2(1.,1.));gl_FragColor=vec4(c/8.,1.);}`,{t:{value:null},p:{value:new THREE.Vector2()},first:{value:0}});
 const U=mat(`uniform sampler2D t,b;uniform vec2 p;void main(){vec3 c=vec3(0.);for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++){float w=(i==0?2.:1.)*(j==0?2.:1.);c+=texture2D(t,v+vec2(float(i),float(j))*p).rgb*w;}gl_FragColor=vec4(c/16.+texture2D(b,v).rgb,1.);}`,{t:{value:null},b:{value:null},p:{value:new THREE.Vector2()}});
 const F=mat(`uniform sampler2D t,b,ao,bl;uniform float time,ex;
 vec3 aces(vec3 c){float x=min(c.r,min(c.g,c.b)),o=x<.08?x-6.25*x*x:.04;c-=o;float p=max(c.r,max(c.g,c.b));if(p<.76)return c;float d=.24,n=1.-d*d/(p+d-.76);c*=n/p;float g=1.-1./(.15*(p-n)+1.);return mix(c,vec3(n),g);}
 void main(){vec3 c=texture2D(t,v).rgb;vec4 q=texture2D(bl,v);c=mix(c,q.rgb,smoothstep(.02,.3,q.a));float o=texture2D(ao,v).r;c*=mix(vec3(o),vec3(1.),vec3(.12,.04,0.)+smoothstep(.8,2.,max(c.r,c.g)));c+=texture2D(b,v).rgb*.035;vec2 d=v-.5;c*=1.-dot(d,d)*.28;c=aces(c*ex);c=mix(c*12.92,1.055*pow(max(c,vec3(1e-5)),vec3(1./2.4))-.055,step(.0031308,c));
 float n=fract(sin(dot(gl_FragCoord.xy+time,vec2(12.9898,78.233)))*43758.5453);gl_FragColor=vec4(c+(n-.5)*.007,1.);}`,{t:{value:null},b:{value:null},ao:{value:aoB.texture},bl:{value:blur.texture},time:{value:0},ex:{value:1.}});
 main.depthTexture=new THREE.DepthTexture(4,4,THREE.UnsignedIntType);
 const LZ='uniform sampler2D dt;uniform float nr,fr;float lz(vec2 u){float d=texture2D(dt,u).r*2.-1.;return 2.*nr*fr/(fr+nr-d*(fr-nr));}',cu={dt:{value:main.depthTexture},nr:{value:1},fr:{value:60}};
 /* contact shadows from depth */
 const A=mat(LZ+`uniform vec2 px,tf;vec3 P(vec2 u){float z=lz(u);return vec3((u*2.-1.)*tf*z,-z);}
 void main(){vec3 p=P(v);if(-p.z>40.){gl_FragColor=vec4(1.);return;}vec3 r=P(v+vec2(px.x,0.))-p,l=p-P(v-vec2(px.x,0.)),t=P(v+vec2(0.,px.y))-p,b=p-P(v-vec2(0.,px.y));vec3 n=normalize(cross(abs(r.z)<abs(l.z)?r:l,abs(t.z)<abs(b.z)?t:b));
 float an=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))*6.2832,oc=0.;for(int i=0;i<14;i++){float f=(float(i)+.5)/14.,a=an+float(i)*2.4,R=.5*f/(-p.z);vec2 o=vec2(cos(a),sin(a))*R/tf*.5*2.;vec3 d=P(v+o)-p;float L=length(d);oc+=max(0.,dot(n,d)/(L+1e-4)-.08)*smoothstep(.62,.1,L);}
 gl_FragColor=vec4(vec3(clamp(1.-oc/14.*1.7,0.,1.)),1.);}`,{...cu,px:{value:new THREE.Vector2()},tf:{value:new THREE.Vector2()}});
 const B4=mat(LZ+`uniform sampler2D t;uniform vec2 px;void main(){float z=lz(v),s=0.,w=0.;for(int i=-2;i<=2;i++)for(int j=-2;j<=2;j++){vec2 u=v+vec2(float(i),float(j))*px;float k=exp(-abs(lz(u)-z)*7.);s+=texture2D(t,u).r*k;w+=k;}gl_FragColor=vec4(vec3(s/w),1.);}`,{...cu,t:{value:null},px:{value:new THREE.Vector2()}});
 /* lens blur behind the customer */
 const K=mat(LZ+`uniform sampler2D t;uniform vec2 px;uniform float fo;float coc(vec2 u){return clamp((lz(u)-fo-.9)/7.,0.,1.);}void main(){float c=coc(v);vec4 s=vec4(min(texture2D(t,v).rgb,vec3(14.)),1.);for(int i=0;i<28;i++){float f=sqrt((float(i)+.5)/28.),a=float(i)*2.39996;vec2 u=v+vec2(cos(a),sin(a))*f*c*11.*px;float k=smoothstep(0.,.25,coc(u)+.02);s+=vec4(min(texture2D(t,u).rgb,vec3(14.)),1.)*k;}gl_FragColor=vec4(s.rgb/s.w,c);}`,{...cu,t:{value:null},px:{value:new THREE.Vector2()},fo:{value:2.2}});
 /* smooth the last stair-steps on edges */
 const ldr=new THREE.WebGLRenderTarget(4,4,{minFilter:THREE.LinearFilter,magFilter:THREE.LinearFilter,depthBuffer:false}),X=mat(`uniform sampler2D t;uniform vec2 p;float l(vec3 c){return dot(c,vec3(.299,.587,.114));}void main(){vec3 m=texture2D(t,v).rgb;float a=l(texture2D(t,v+vec2(-1.,-1.)*p).rgb),b=l(texture2D(t,v+vec2(1.,-1.)*p).rgb),c=l(texture2D(t,v+vec2(-1.,1.)*p).rgb),d=l(texture2D(t,v+vec2(1.,1.)*p).rgb),e=l(m),lo=min(e,min(min(a,b),min(c,d))),hi=max(e,max(max(a,b),max(c,d)));if(hi-lo<max(.03,hi*.09)){gl_FragColor=vec4(m,1.);return;}vec2 r=vec2(-((a+b)-(c+d)),(a+c)-(b+d));float q=max((a+b+c+d)*.03125,.0078);r=clamp(r/(min(abs(r.x),abs(r.y))+q),-8.,8.)*p;vec3 A=.5*(texture2D(t,v+r*(1./3.-.5)).rgb+texture2D(t,v+r*(2./3.-.5)).rgb),B=A*.5+.25*(texture2D(t,v-r*.5).rgb+texture2D(t,v+r*.5).rgb);float k=l(B);gl_FragColor=vec4(k<lo||k>hi?A:B,1.);}`,{t:{value:ldr.texture},p:{value:new THREE.Vector2()}});
 const pass=(m,rt)=>{q.material=m;R.setRenderTarget(rt);R.render(sc,oc)};
 return{F,K,size(w,h){main.setSize(w,h);ldr.setSize(w,h);X.uniforms.p.value.set(1/w,1/h);for(const r of[aoA,aoB,blur])r.setSize(w>>1,h>>1);let a=w,b=h;dn.forEach((r,i)=>{a=Math.max(2,a>>1);b=Math.max(2,b>>1);r.setSize(a,b);if(up[i])up[i].setSize(a,b)})},
 render(t){R.setRenderTarget(main);R.render(S,cam);const hx=2/main.width,hy=2/main.height,tf=Math.tan(cam.fov*Math.PI/360);for(const m of[A,B4,K])m.uniforms.px.value.set(hx,hy);A.uniforms.tf.value.set(tf*cam.aspect,tf);pass(A,aoA);B4.uniforms.t.value=aoA.texture;pass(B4,aoB);K.uniforms.t.value=main.texture;pass(K,blur);let src=main;dn.forEach((r,i)=>{D.uniforms.t.value=src.texture;D.uniforms.p.value.set(1/src.width,1/src.height);D.uniforms.first.value=i?0:1;pass(D,r);src=r});
  for(let i=N-2;i>=0;i--){U.uniforms.t.value=src.texture;U.uniforms.b.value=dn[i].texture;U.uniforms.p.value.set(1/src.width,1/src.height);pass(U,up[i]);src=up[i]}
  F.uniforms.t.value=main.texture;F.uniforms.b.value=src.texture;F.uniforms.time.value=t%17;pass(F,ldr);pass(X,null)}}})();

/* textures */
const canvas=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);return c};
const tex=(w,h,f,o={})=>{const t=new THREE.CanvasTexture(canvas(w,h,f));if(!o.data)t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;if(o.rep){t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(...o.rep)}return t};
const rr=(g,x,y,w,h,r)=>{g.beginPath();g.roundRect(x,y,w,h,r);g.fill()};
const bumpFrom=(c,k=1)=>{/* height canvas -> normal map */const w=c.width,h=c.height,s=c.getContext('2d').getImageData(0,0,w,h).data;return tex(w,h,g=>{const o=g.createImageData(w,h),a=(x,y)=>s[(((y+h)%h)*w+((x+w)%w))*4]/255;for(let y=0;y<h;y++)for(let x=0;x<w;x++){const dx=(a(x-1,y)-a(x+1,y))*k,dy=(a(x,y-1)-a(x,y+1))*k,l=1/Math.hypot(dx,dy,1),i=(y*w+x)*4;o.data[i]=(dx*l*.5+.5)*255;o.data[i+1]=(-dy*l*.5+.5)*255;o.data[i+2]=(l*.5+.5)*255;o.data[i+3]=255}g.putImageData(o,0,0)},{data:1,rep:[1,1]})};
/* materials */
const std=(c,r=.6,m=0,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:r,metalness:m,...o}),phy=(c,r,m,o)=>new THREE.MeshPhysicalMaterial({color:c,roughness:r,metalness:m,...o});
const glow=(c,i=1)=>new THREE.MeshBasicMaterial({color:new THREE.Color(c).multiplyScalar(i)});
const box=(w,h,d,r=0)=>{if(!r)return new THREE.BoxGeometry(w,h,d);r=Math.min(r,w/2.01,h/2.01,d/2.01);const g=new THREE.BoxGeometry(w,h,d,8,8,8),p=g.attributes.position,n=g.attributes.normal,v=V(),q=V(),hx=w/2-r,hy=h/2-r,hz=d/2-r;
 /* pull segments into the rounded edge */const mp=(u,H,h2)=>{const t=u/H,a=Math.abs(t);if(a<=.25)return Math.sign(t)*h2*(a/.25);return Math.sign(t)*(h2+r*Math.sin((a-.25)/.75*Math.PI/2)*1)};
 for(let i=0;i<p.count;i++){v.fromBufferAttribute(p,i);v.set(mp(v.x,w/2,hx),mp(v.y,h/2,hy),mp(v.z,d/2,hz));q.set(clamp(v.x,-hx,hx),clamp(v.y,-hy,hy),clamp(v.z,-hz,hz));v.sub(q);if(v.lengthSq()<1e-12)v.fromBufferAttribute(n,i);v.normalize();n.setXYZ(i,v.x,v.y,v.z);p.setXYZ(i,q.x+v.x*r,q.y+v.y*r,q.z+v.z*r);const f=i/(p.count/6)|0,X=p.getX(i),Y=p.getY(i),Z=p.getZ(i),uu=[[-Z/d,Y/h],[Z/d,Y/h],[X/w,-Z/d],[X/w,Z/d],[X/w,Y/h],[-X/w,Y/h]][f];g.attributes.uv.setXY(i,uu[0]+.5,uu[1]+.5)}return g};
const cyl=(a,b,h,s=40)=>new THREE.CylinderGeometry(a,b,h,s);
const M=(par,g,m,x=0,y=0,z=0,rx=0,ry=0,rz=0,sh=1)=>{const e=new THREE.Mesh(g,m);e.position.set(x,y,z);e.rotation.set(rx,ry,rz);e.castShadow=!!sh;e.receiveShadow=!!sh;par.add(e);return e};
const G=(par,x=0,y=0,z=0)=>{const g=new THREE.Group();g.position.set(x,y,z);par.add(g);return g};

