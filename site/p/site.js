(()=>{
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const $=(s,c=document)=>c.querySelector(s), $$=(s,c=document)=>[...c.querySelectorAll(s)];

/* header */
const top=$('.top');const onS=()=>top.classList.toggle('is-solid',scrollY>40);addEventListener('scroll',onS,{passive:true});onS();

/* --- Mur de tadelakt + ombre de moucharabieh (WebGL) --- */
(function wall(){
  const cv=$('#wall');if(!cv)return;
  const gl=cv.getContext('webgl',{antialias:false,premultipliedAlpha:false});if(!gl){cv.hidden=true;return}
  const vs='attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}';
  const fs=`precision mediump float;uniform vec2 r;uniform float t;uniform vec2 m;
  float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
  float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
  void main(){vec2 uv=gl_FragCoord.xy/r;float asp=r.x/r.y;vec2 p=uv;p.x*=asp;
    vec3 c1=vec3(.76,.38,.22),c2=vec3(.90,.60,.40);
    float tad=vn(p*3.+t*.01)*.6+vn(p*9.)*.4;
    vec3 col=mix(c1,c2,clamp(uv.y*.75+.15+tad*.12,0.,1.));
    float cx=asp>1.1?asp*.68:asp*.5; float cy=asp>1.1?.52:.36;
    vec2 q=p-vec2(cx+m.x*.06+.04*sin(t*.05),cy+m.y*.04+.02*cos(t*.04));
    q=mat2(.92,.30,-.16,1.)*q;
    float wx=asp>1.1?.50:.42, wy=asp>1.1?.46:.30;
    float win=smoothstep(wx,wx-.09,abs(q.x))*smoothstep(wy,wy-.09,abs(q.y));
    vec2 g=q*6.5; vec2 f=abs(fract(g)-.5);
    float st=min(max(f.x,f.y),(f.x+f.y)*.7071);
    float hole=smoothstep(.43,.27,st);
    float li=win*hole;
    col*=mix(.84,1.,win*.7+.3);
    col+=li*vec3(.50,.33,.17)*.85;
    float n=h(gl_FragCoord.xy+floor(t*20.)*13.1);
    col+=(n-.5)*.075;
    gl_FragColor=vec4(col,1.);}`;
  const sh=(type,src)=>{const s=gl.createShader(type);gl.shaderSource(s,src);gl.compileShader(s);return s};
  const pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,vs));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,fs));gl.linkProgram(pr);
  if(!gl.getProgramParameter(pr,gl.LINK_STATUS)){cv.hidden=true;return}
  gl.useProgram(pr);const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);
  const a=gl.getAttribLocation(pr,'a');gl.enableVertexAttribArray(a);gl.vertexAttribPointer(a,2,gl.FLOAT,false,0,0);
  const ur=gl.getUniformLocation(pr,'r'),ut=gl.getUniformLocation(pr,'t'),um=gl.getUniformLocation(pr,'m');
  let mx=0,my=0,tx=0,ty=0,vis=true,raf;
  const size=()=>{const d=Math.min(devicePixelRatio,1.5),w=cv.clientWidth,hh=cv.clientHeight;cv.width=w*d;cv.height=hh*d;gl.viewport(0,0,cv.width,cv.height);draw()};
  addEventListener('resize',size);
  addEventListener('pointermove',e=>{tx=e.clientX/innerWidth-.5;ty=.5-e.clientY/innerHeight},{passive:true});
  new IntersectionObserver(([e])=>{vis=e.isIntersecting;if(vis&&!RM)loop()}).observe(cv);
  const t0=performance.now();
  function draw(){mx+=(tx-mx)*.04;my+=(ty-my)*.04;gl.uniform2f(ur,cv.width,cv.height);gl.uniform1f(ut,(performance.now()-t0)/1000);gl.uniform2f(um,mx,my);gl.drawArrays(gl.TRIANGLES,0,3)}
  function loop(){cancelAnimationFrame(raf);const f=()=>{if(!vis)return;draw();raf=requestAnimationFrame(f)};f()}
  size();if(!RM)loop();
})();

/* --- cycle des thèmes dans l'arche du héros --- */
(function cycle(){
  const c=$('.cycle');if(!c)return;const imgs=$$('img',c),pl=$('.hero__door .plaque'),link=$('.hero__door');
  let i=0;imgs[0].classList.add('on');c.classList.add('ready');
  const set=()=>{const d=imgs[i].dataset;pl.querySelector('b').textContent=d.n;pl.querySelector('.nm').textContent=d.name;pl.querySelector('.ar').textContent=d.ar;link.href=d.href};
  set();if(RM)return;
  setInterval(()=>{imgs[i].classList.remove('on');i=(i+1)%imgs.length;imgs[i].classList.add('on');set()},2600);
})();

/* --- calculateur --- */
(function calc(){
  const f=$('#calc');if(!f)return;const fmt=n=>Math.round(n).toLocaleString('fr-FR').replace(/ | /g,' ');
  const run=()=>{const p=+f.prix.value,n=+f.nuits.value,c=+f.com.value,d=+f.direct.value;
    $$('input[type=range]',f).forEach(i=>i.style.setProperty('--v',(i.value-i.min)/(i.max-i.min)*100+'%'));
    $('#o-prix').textContent=fmt(p)+' MAD';$('#o-nuits').textContent=n;$('#o-com').textContent=c+' %';$('#o-direct').textContent=d+' %';
    const an=p*n*12*c/100;$('#r-an').textContent=fmt(an)+' MAD';$('#r-gain').textContent=fmt(an*d/100)+' MAD'};
  f.addEventListener('input',run);run();
})();

/* --- porte → plein écran → thème --- */
function portal(a,e){
  const img=a.querySelector('.cycle img.on')||a.querySelector('.arch__in img');if(!img||RM||e.metaKey||e.ctrlKey||e.shiftKey||!window.gsap)return;
  e.preventDefault();const r=a.querySelector('.arch__in').getBoundingClientRect();
  const p=document.createElement('div');p.className='portal';p.innerHTML=`<img alt="" src="${img.currentSrc||img.src}">`;
  Object.assign(p.style,{left:r.left+'px',top:r.top+'px',width:r.width+'px',height:r.height+'px'});document.body.append(p);
  const W=Math.max(innerWidth*1.9,innerHeight*1.35),H=W*1.5;
  gsap.to(p,{left:(innerWidth-W)/2,top:innerHeight-H*.62,width:W,height:H,duration:.9,ease:'power3.inOut',onComplete:()=>{location.href=a.href}});
  addEventListener('pageshow',ev=>{if(ev.persisted)p.style.display='none'},{once:true});
}
$$('a.door, a.hero__door').forEach(a=>a.addEventListener('click',e=>portal(a,e)));

/* --- portes : s'ouvrent quand elles arrivent au centre --- */
if('IntersectionObserver' in window){
  const io=new IntersectionObserver(es=>es.forEach(e=>e.target.classList.toggle('is-open',e.isIntersecting)),{rootMargin:'0px -32% 0px -32%',threshold:.6});
  $$('a.door').forEach(d=>io.observe(d));
  const vio=new IntersectionObserver(es=>es.forEach(e=>{const v=e.target;if(e.isIntersecting){if(!v.src&&v.dataset.src)v.src=v.dataset.src;v.play().catch(()=>{})}else v.pause()}),{rootMargin:'200px 0px'});
  if(!RM)$$('video.bgv').forEach(v=>vio.observe(v));
}

/* --- GSAP : entrée + derb horizontal --- */
if(!window.gsap||RM)return;
gsap.registerPlugin(ScrollTrigger);
gsap.from('.hero h1 .l>span',{yPercent:110,duration:1.1,ease:'power4.out',stagger:.1,delay:.1});
/* film du derb : le défilement pousse la porte (vidéo Higgsfield lue image par image) */
(function film(){
  const f=$('.film'),v=$('.film__v');if(!f||!v)return;
  let dur=0,target=0,cur=0,raf;
  const ready=()=>{dur=v.duration||0;if(dur){f.classList.add('is-ready');v.pause();v.currentTime=0.001}};
  v.addEventListener('loadedmetadata',ready);if(v.readyState>=1)ready();
  const tick=()=>{cur+=(target-cur)*.18;if(Math.abs(target-cur)<.002)cur=target;if(dur&&!v.seeking)v.currentTime=Math.min(dur-.05,cur*dur);if(cur!==target)raf=requestAnimationFrame(tick)};
  const tl=gsap.timeline({scrollTrigger:{trigger:'.hero',start:'top top',end:()=>'+='+innerHeight*1.6,pin:'.hero__pin',scrub:.4,anticipatePin:1,
    onUpdate:s=>{target=s.progress;cancelAnimationFrame(raf);raf=requestAnimationFrame(tick)}}});
  tl.to('.hero__copy',{y:-60,autoAlpha:0,ease:'power1.in',duration:.35},0)
    .to('.hero__meta',{autoAlpha:0,duration:.15},0)
    .to('.film__scrim',{opacity:.25,duration:.4},0.05)
    .to('.hero__end',{autoAlpha:1,y:0,duration:.25},.72).from('.hero__end p',{y:40,duration:.25},.72)
    .to({},{duration:.03});
})();

const mm=gsap.matchMedia();
mm.add('(min-width:900px)',()=>{
  const tr=$('.derb__track'),bar=$('.derb__bar');
  const dist=()=>tr.scrollWidth-innerWidth;
  const tw=gsap.to(tr,{x:()=>-dist(),ease:'none',scrollTrigger:{trigger:'.derb__pin',start:'top top',end:()=>'+='+dist(),pin:true,anticipatePin:1,scrub:.6,invalidateOnRefresh:true,
    onUpdate:s=>bar.style.setProperty('--p',s.progress)}});
});
if(document.fonts)document.fonts.ready.then(()=>ScrollTrigger.refresh());
addEventListener('load',()=>ScrollTrigger.refresh());
gsap.utils.toArray('.rise').forEach(el=>gsap.from(el,{y:50,duration:1,ease:'power3.out',scrollTrigger:{trigger:el,start:'top 88%'}}));
gsap.from('.final__arch',{scaleY:.3,transformOrigin:'50% 100%',ease:'none',scrollTrigger:{trigger:'.final',start:'top bottom',end:'center center',scrub:true}});
})();
