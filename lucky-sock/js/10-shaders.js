'use strict';
/* ───────────────────────── Shaders ───────────────────────── */
const GLSL = {};

/* One vertex shader for everything. LIMB bends a unit tube along a curve: arms, legs, tails and hoses. */
GLSL.vert = `#version 300 es
precision highp float;
layout(location=0) in vec3 aPos; layout(location=1) in vec4 aNrm; layout(location=2) in vec2 aUV; layout(location=3) in vec4 aCol; layout(location=4) in vec4 aMat;
layout(location=5) in vec4 iA; layout(location=6) in vec4 iB; layout(location=7) in vec4 iC; layout(location=8) in vec4 iTint; layout(location=9) in vec4 iExt;
uniform mat4 uVP; uniform float uTime;
out vec3 vW; out vec3 vN; out vec3 vO; out vec3 vON; out vec2 vUV; out vec4 vCol; out vec4 vMat; flat out vec4 vTint; flat out vec4 vExt;
void main(){
  vTint=iTint; vExt=iExt; vUV=aUV; vCol=vec4(pow(aCol.rgb,vec3(2.2)),aCol.a); vMat=aMat;
#ifdef LIMB
  float t=aPos.z; vec3 a=iA.xyz,b=iB.xyz,c=iC.xyz; float s=1.-t;
  vec3 p=s*s*a+2.*s*t*b+t*t*c; vec3 T=normalize(2.*s*(b-a)+2.*t*(c-b)+vec3(1e-5,2e-5,0.));
  vec3 bn=cross(b-a,c-b),dd=c-a; float bl=length(bn); vec3 h=bl>1e-4?bn/bl:normalize(cross(dd,abs(dd.y)<length(dd)*.9?vec3(0,1,0):vec3(1,0,0))+vec3(1e-6)); vec3 u=normalize(cross(h,T)),v=cross(T,u);
  float r=t<.5?mix(iA.w,iB.w,t*2.):mix(iB.w,iC.w,t*2.-1.);
  vec3 n=u*aNrm.x+v*aNrm.y+T*aNrm.z; vW=p+n*r; vN=n; vO=vec3(aNrm.xy*r,t); vON=n; vUV=vec2(t,aUV.y);
#else
  vec3 q=aPos;
  if(iExt.w>0.){ float ph=dot(vec3(iA.w,iB.w,iC.w),vec3(3.1,1.7,2.3)); float k=iExt.w*aPos.y*aPos.y; q.x+=sin(uTime*1.7+ph+aPos.y*1.5)*k; q.z+=cos(uTime*1.3+ph*1.7+aPos.x*2.)*k*.7; }
  else if(iExt.w<0.){ float ph=dot(vec3(iA.w,iB.w,iC.w),vec3(9.1,5.7,7.3)); q+=aNrm.xyz*sin(dot(aPos,vec3(13.,17.,11.))+uTime*9.+ph)*(-iExt.w); }
  vec4 h=vec4(q,1.); vW=vec3(dot(iA,h),dot(iB,h),dot(iC,h));
  vec3 c0=vec3(iA.x,iB.x,iC.x),c1=vec3(iA.y,iB.y,iC.y),c2=vec3(iA.z,iB.z,iC.z); vec3 l=vec3(dot(c0,c0),dot(c1,c1),dot(c2,c2));
  vN=c0*aNrm.x/l.x+c1*aNrm.y/l.y+c2*aNrm.z/l.z; vO=q*sqrt(l); vON=aNrm.xyz;
#endif
  gl_Position=uVP*vec4(vW,1.);
}`;

GLSL.depth = `#version 300 es
precision highp float; flat in vec4 vTint; flat in vec4 vExt; in vec3 vW;
float ign(vec2 p){return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715))));}
void main(){ if(vExt.z>0.&&ign(gl_FragCoord.xy)<vExt.z) discard; }`;

/* Shared lighting */
GLSL.light = `
uniform vec3 uCam,uSun; uniform vec3 uKeyO,uKeyI,uSkyO,uGndO,uSkyI,uGndI; uniform vec4 uRoom; uniform float uTime;
uniform highp sampler2DShadow uShadow; uniform mat4 uSVP; uniform float uShT; uniform samplerCube uEnv; uniform float uEnvK;
uniform vec4 uPL[14]; uniform vec3 uPC[14]; uniform int uNP;
float ign(vec2 p){return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715))));}
float hash(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float noise(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hash(i),hash(i+vec2(1,0)),f.x),mix(hash(i+vec2(0,1)),hash(i+vec2(1,1)),f.x),f.y);}
vec3 lin(vec3 c){return pow(c,vec3(2.2));}
vec3 unpack(float f){return lin(vec3(floor(f/65536.),mod(floor(f/256.),256.),mod(f,256.))/255.);}
float inside(vec3 w){vec2 d=max(uRoom.xy-w.xz,w.xz-uRoom.zw);return 1.-smoothstep(-.08,.02,max(d.x,d.y));}
float shadow(vec3 w,vec3 n){
  vec3 c=(uSVP*vec4(w+n*.035,1.)).xyz*.5+.5; if(any(lessThan(c.xy,vec2(.002)))||any(greaterThan(c.xy,vec2(.998)))||c.z>1.) return 1.;
  /* 5×5 tent in nine bilinear taps: soft and free of noise */
  float z=c.z-.0007; vec2 q=c.xy/uShT,b=floor(q+.5); float s=q.x+.5-b.x,t=q.y+.5-b.y; b=(b-.5)*uShT;
  vec3 uw=vec3(4.-3.*s,7.,1.+3.*s),vw=vec3(4.-3.*t,7.,1.+3.*t),u=vec3((3.-2.*s)/uw.x-2.,(3.+s)/uw.y,s/uw.z+2.)*uShT,v=vec3((3.-2.*t)/vw.x-2.,(3.+t)/vw.y,t/vw.z+2.)*uShT; float r=0.;
  r+=uw.x*vw.x*texture(uShadow,vec3(b+vec2(u.x,v.x),z))+uw.y*vw.x*texture(uShadow,vec3(b+vec2(u.y,v.x),z))+uw.z*vw.x*texture(uShadow,vec3(b+vec2(u.z,v.x),z));
  r+=uw.x*vw.y*texture(uShadow,vec3(b+vec2(u.x,v.y),z))+uw.y*vw.y*texture(uShadow,vec3(b+vec2(u.y,v.y),z))+uw.z*vw.y*texture(uShadow,vec3(b+vec2(u.z,v.y),z));
  r+=uw.x*vw.z*texture(uShadow,vec3(b+vec2(u.x,v.z),z))+uw.y*vw.z*texture(uShadow,vec3(b+vec2(u.y,v.z),z))+uw.z*vw.z*texture(uShadow,vec3(b+vec2(u.z,v.z),z));
  return r/144.;
}
vec3 env(vec3 r,float rough){ vec3 w=fwidth(r); return textureLod(uEnv,r,max(7.*pow(rough,.8),log2(max(length(w)*90.,1.)))).rgb*uEnvK; }
`;

GLSL.main = `#version 300 es
precision highp float; precision highp int; precision highp sampler2DArray;
in vec3 vW; in vec3 vN; in vec3 vO; in vec3 vON; in vec2 vUV; in vec4 vCol; in vec4 vMat; flat in vec4 vTint; flat in vec4 vExt;
layout(location=0) out vec4 o;
${GLSL.light}
uniform sampler2D uAtlas,uAO,uRefl; uniform sampler2DArray uPat; uniform vec4 uScr; /* 1/w,1/h, useAO, useRefl */
uniform vec4 uFlA,uFlB,uFlP; uniform vec4 uWlA,uWlB,uWlC,uWlP; uniform vec4 uFog; uniform vec3 uFogC; uniform float uNight,uWet; uniform vec3 uSkyLo,uSkyHi;
const float SC[32]=float[32](1.,.5,.5,.5,.5,.7,.6,1.,.6,.25,.5,.6,.25,3.,1.2,3.,.35,.5,.5,1.,1.,2.,1.,1.,1.,1.,1.,1.,1.,1.,1.,1.);
vec4 pat(vec2 uv,int l){return texture(uPat,vec3(uv*SC[l],float(l-1)));}
vec2 flatUV(){vec3 a=abs(vON);return a.y>a.x&&a.y>a.z?vO.xz:a.z>a.x?vec2(vO.x,-vO.y):vec2(vO.z,-vO.y);}
float bar(vec2 p,vec2 a,vec2 b){vec2 d=b-a;float h=clamp(dot(p-a,d)/dot(d,d),0.,1.);return length(p-a-d*h);}
float digit(vec2 p,int d){ /* p in 0..1 × 0..2 */
  int m=d==0?63:d==1?6:d==2?91:d==3?79:d==4?102:d==5?109:d==6?125:d==7?7:d==8?127:d==9?111:d==10?64:0; float r=9.;
  if((m&1)>0) r=min(r,bar(p,vec2(.2,1.85),vec2(.8,1.85))); if((m&2)>0) r=min(r,bar(p,vec2(.88,1.75),vec2(.88,1.1)));
  if((m&4)>0) r=min(r,bar(p,vec2(.88,.9),vec2(.88,.25))); if((m&8)>0) r=min(r,bar(p,vec2(.2,.15),vec2(.8,.15)));
  if((m&16)>0) r=min(r,bar(p,vec2(.12,.9),vec2(.12,.25))); if((m&32)>0) r=min(r,bar(p,vec2(.12,1.75),vec2(.12,1.1)));
  if((m&64)>0) r=min(r,bar(p,vec2(.2,1.),vec2(.8,1.))); return 1.-smoothstep(.07,.13,r);
}
void main(){
  if(vExt.z>0.&&ign(gl_FragCoord.xy)<vExt.z) discard;
  int id=int(vMat.w*255.+.5); vec3 N=normalize(vN),V=normalize(uCam-vW); if(!gl_FrontFacing) N=-N;
  vec3 base=vCol.rgb*mix(vec3(1),vTint.rgb,vCol.a); float rough=vMat.x,metal=vMat.y,emi=vMat.z*10.; vec3 glow=vec3(0); float refl=0.,spk=1.;
  if(id==0){}
  else if(id<32){
    vec4 t=pat(flatUV(),id); vec3 b2=vExt.x>0.?unpack(vExt.x):base*vec3(.5,.48,.52); base=mix(base,b2,t.g)*(t.r*2.); rough=clamp(rough*t.b*2.,.04,1.);
  } else if(id==40){ vec4 t=texture(uAtlas,vUV+vExt.xy); if(t.a<.02) discard; base=lin(t.rgb/max(t.a,.004))*(vTint.w>0.?1.:1.); glow=base*max(vTint.w-1.,0.); if(t.a<.5) discard; }
  else if(id==41){ /* a head: features are projected onto the front */
    float f=vExt.x,ey=mod(f,64.),mo=floor(f/64.); vec2 lk=vec2(mod(vExt.y,256.),floor(vExt.y/256.))/127.-1.;
    if(vON.z>.05){ vec2 q=vO.xy-lk*vec2(.045,.03);
      vec2 e=(q-vec2(0,.012))/vec2(.40,.20)+.5; if(e.x>0.&&e.x<1.&&e.y>0.&&e.y<1.){ vec2 c=vec2(mod(ey,8.),floor(ey/8.)); vec4 t=texture(uAtlas,(vec2(c.x+e.x,c.y+1.-e.y)*vec2(256.,128.))/2048.); base=mix(base,lin(t.rgb/max(t.a,.004)),t.a); spk-=t.a*.3; }
      vec2 m=(q-vec2(0,-.098))/vec2(.20,.20)+.5; if(m.x>0.&&m.x<1.&&m.y>0.&&m.y<1.){ vec2 c=vec2(mod(mo,16.),floor(mo/16.)); vec4 t=texture(uAtlas,(vec2(c.x+m.x,c.y+1.-m.y)*128.+vec2(0,512.))/2048.); base=mix(base,lin(t.rgb/max(t.a,.004)),t.a); }
      float bl=exp(-pow(length((vec2(abs(q.x),q.y)-vec2(.155,-.062))/vec2(.05,.034)),2.))*clamp(vTint.w,0.,1.); base=mix(base,base*vec3(1.12,.62,.6),bl*.5);
    }
  } else if(id==42){ /* seven-segment display */
    base=vec3(.012,.016,.018); rough=.12; float n=vExt.x; vec2 p=vUV; float k=0.; float nd=vExt.y>0.?vExt.y:2.; vec2 g=vec2(p.x*nd,p.y); float ci=floor(g.x); vec2 q=vec2((fract(g.x)-.5)*1.35+.5,(p.y-.5)*2.7+1.);
    q.x-=(q.y-1.)*.1; int dg=-1; if(n>-.5){ float w=pow(10.,nd-1.-ci); dg=int(mod(floor(n/w+1e-4),10.)); if(n<w&&w>1.) dg=-1; } else if(n<-1.5) dg=10;
    if(q.x>-.1&&q.x<1.1&&q.y>-.1&&q.y<2.1){ if(dg>=0) k=digit(q,dg); float gh=digit(q,8); glow+=vTint.rgb*gh*.035; } glow+=vTint.rgb*k*3.2*max(vTint.w,.0);
  } else if(id==43){ /* shop floor */
    vec4 t=pat(vW.xz,int(uFlP.x)); base=mix(uFlA.rgb,uFlB.rgb,t.g)*(t.r*2.); rough=clamp(uFlP.y*t.b*2.,.05,1.); float d=noise(vW.xz*1.3)*.6+noise(vW.xz*5.)*.4; base*=1.-uFlP.w*smoothstep(.45,.8,d)*.42; rough=mix(rough,.8,uFlP.w*smoothstep(.4,.7,d)); refl=uFlP.z;
  } else if(id==44){ /* shop walls: wainscot below, paint or paper above */
    float y=vW.y,h=uWlP.x; vec2 uv=vec2(abs(vON.x)>.5?vW.z:vW.x,-y); float e=fwidth(y)*.7;
    vec4 a=pat(uv,int(uWlP.y)),b=pat(uv,int(uWlP.z)); vec3 up=mix(uWlA.rgb,uWlB.rgb,a.g)*(a.r*2.),lo=mix(uWlC.rgb,uWlC.rgb*.72,b.g)*(b.r*2.); float s=smoothstep(h-e,h+e,y);
    base=mix(lo,up,s); rough=mix(.28*b.b*2.,.8,s); float d=noise(uv*1.7)*.6+noise(uv*6.)*.4; base*=1.-uWlP.w*.35*smoothstep(.45,.85,d); base*=1.-.12*smoothstep(.35,0.,y);
    if(abs(vON.y)>.5){ base=uWlA.a*vec3(.24,.27,.33); rough=.7; }
  } else if(id==45){ /* clothes on people */
    vec3 b2=unpack(max(vExt.x,0.)); float p=vExt.y,k=0.; float y=vO.y,an=atan(vO.x,vO.z); float e=1.2;
    if(p>.5&&p<1.5) k=smoothstep(-e,e,sin(y*92.)/max(fwidth(y*92.),.02)); else if(p>1.5&&p<2.5) k=smoothstep(-e,e,sin(an*14.)/max(fwidth(an*14.),.02));
    else if(p>2.5&&p<3.5){ vec2 g=vec2(an*3.2,y*21.); g.x+=.5*mod(floor(g.y),2.); vec2 f=fract(g)-.5; k=1.-smoothstep(.22,.3,length(f)); }
    else if(p>3.5&&p<4.5){ float a=step(.5,fract(an*2.55)),b=step(.5,fract(y*13.)); k=(a+b)*.5; } else if(p>4.5&&p<5.5){ float e5=max(fwidth(y),.002); k=smoothstep(-e5,e5,y-.05); } else if(p>5.5&&p<6.5){ k=smoothstep(.09,.07,abs(vO.x))*step(0.,vON.z); }
    base=mix(base,b2,k); base*=.94+.1*noise(vec2(an*30.,y*160.));
  } else if(id==46){ glow=vTint.rgb*emi*max(vTint.w,0.); base=mix(vec3(.55),vTint.rgb,.4); }
  else if(id==47){ vec2 u=vUV+vExt.xy; vec4 t=texture(uAtlas,u); vec3 c=lin(t.rgb); base=vec3(.01); rough=.15; glow=c*(1.1+.25*sin(vUV.y*2048.*1.6))*vTint.w; }
  else if(id==48){ /* neighbours' windows light up at night */
    float h=fract(pow(vCol.r,.4545)*5.3+vTint.r*7.1+vTint.g*3.7); base=mix(vec3(.05,.08,.12),vec3(.1,.13,.17),h); rough=.12; float lit=step(.42,h),k=fract(h*17.3); vec2 fr=smoothstep(.02,.045,abs(vUV-.5)); float bl=step(1.-k*.75,vUV.y)*step(.4,fract(h*41.)); glow=lit*uNight*mix(vec3(1.,.62,.28),vec3(.55,.75,1.),step(.9,h))*(.35+.75*k)*(.55+.6*vUV.y)*mix(.25,1.,fr.x*fr.y)*mix(1.,.45,bl); }
  else if(id==50){ vec4 t=texture(uAtlas,vUV+vExt.xy); base=lin(t.rgb)*(.86+.26*noise(vW.xz*90.)); rough=1.; }
  else if(id==52){ float e=fwidth(vUV.x)+.002; base=mix(vTint.rgb,unpack(max(vExt.x,0.)),smoothstep(vExt.y-e,vExt.y+e,vUV.x)); if(vExt.w>0.){ float q=sin(vUV.x*vExt.w); base=mix(base,unpack(max(vExt.x,0.)),smoothstep(-.2,.2,q)); } }
  else if(id==53){ vec2 g=fract(vec2(vUV.x*26.,vUV.y*3.4+.1)); vec2 q=abs(g-.5)-vec2(.22,.30); if(vUV.y>.1&&vUV.y<.86&&length(max(q,0.))+min(max(q.x,q.y),0.)<.1) discard; }
  else if(id==54){ /* sky */ vec3 d=normalize(vW-uCam); float h=clamp(d.y*2.2+.02,0.,1.); vec3 k=mix(uSkyLo,uSkyHi,pow(h,.6)); vec2 g=d.xy/max(.2,abs(d.z))*vec2(1.,1.); vec2 sg=g*46.,si=floor(sg); float sh1=hash(si); vec2 sp=fract(sg)-.5-(vec2(hash(si+3.1),hash(si+7.7))-.5)*.7; float st=step(.86,sh1)*smoothstep(.05+.05*fract(sh1*31.),.0,length(sp))*uNight*smoothstep(.05,.4,d.y)*(.4+fract(sh1*57.)); st*=.7+.3*sin(uTime*2.+sh1*90.); vec2 m=g-vec2(.30,.46); float mo=smoothstep(.052,.049,length(m)),cr=smoothstep(.05,.046,length(m-vec2(.02,.012))); float cl=noise(g*vec2(3.2,9.)+vec2(uTime*.012,0.))*.6+noise(g*vec2(7.,21.)+vec2(uTime*.02,4.))*.4; cl=smoothstep(.52,.86,cl)*smoothstep(.0,.25,d.y)*smoothstep(.9,.3,d.y); k=mix(k,mix(uSkyLo*1.15+.05,vec3(1.),.35*(1.-uNight)),cl*.55); k+=st+(mo-cr*.86)*vec3(1.,.94,.8)*uNight*1.2+exp(-length(m)*7.)*uNight*vec3(.10,.10,.16); o=vec4(k,1.); return; }
  if(uWet>0.&&id>=9&&id<=10&&N.y>.8){ float p=smoothstep(.42,.62,noise(vW.xz*.9)); base*=1.-.45*uWet; rough=mix(rough,.06,uWet*(.45+.5*p)); }
  glow+=base*(id==46||id==42?0.:emi)*max(vTint.w,0.);

  float in_=inside(vW),nv=clamp(dot(N,V),.001,1.),nl=dot(N,uSun);
  float ao=uScr.z>0.?texture(uAO,gl_FragCoord.xy*uScr.xy).r:1.;
  float sh=nl>-.1?shadow(vW,N):0.; vec3 key=mix(uKeyO,uKeyI,in_);
  vec3 F0=mix(vec3(.04),base,metal),dif=base*(1.-metal);
  float wrap=clamp((nl+.18)/1.18,0.,1.); vec3 c=dif*key*wrap*sh;
  vec3 H=normalize(uSun+V); float nh=max(dot(N,H),0.),a=max(rough*rough,.004),a2=a*a,dn=nh*nh*(a2-1.)+1.; float D=a2/(3.1416*dn*dn),G=.25/mix(max(nl,.0)*nv*2.,max(nl,0.)+nv,a+.001);
  float fh=pow(1.-max(dot(V,H),0.),5.); vec3 Fs=F0+(1.-F0)*fh; c+=min(D*G,14.)*Fs*key*max(nl,0.)*sh*spk;
  vec3 sky=mix(uSkyO,uSkyI,in_),gnd=mix(uGndO,uGndI,in_); vec3 am=mix(gnd,sky,N.y*.5+.5); c+=dif*am*ao;
  for(int i=0;i<14;i++){ if(i>=uNP) break; vec3 L=uPL[i].xyz-vW; float d2=dot(L,L),r=uPL[i].w; if(d2>r*r) continue; float d=sqrt(d2); L/=d; float at=pow(clamp(1.-d2*d2/(r*r*r*r),0.,1.),2.)/(1.+d2*1.2); float l=clamp((dot(N,L)+.25)/1.25,0.,1.); vec3 h=normalize(L+V); float s=pow(max(dot(N,h),0.),mix(200.,8.,rough))*(1.-rough)*1.6; c+=uPC[i]*at*(dif*l+F0*s*6.*l)*mix(.6,1.,ao); }
  vec3 R=reflect(-V,N); vec3 Fe=F0+(max(vec3(1.-rough),F0)-F0)*pow(1.-nv,5.); c+=env(R,rough)*Fe*mix(.35,1.,ao)*(id==41||id==45?.5:1.);
  if(refl>0.&&uScr.w>0.){ vec3 rr=vec3(0); vec2 s=gl_FragCoord.xy*uScr.xy; float l=1.+rough*5.; rr=textureLod(uRefl,s,l).rgb*.6+textureLod(uRefl,s,l+1.3).rgb*.4; float k=refl*(1.-rough*.8)*(.55+.9*pow(1.-nv,2.)); c=mix(c,rr,clamp(k,0.,.7)*mix(.6,1.,ao)); }
  float rim=pow(1.-nv,3.5)*(id==41||id==45||id==52?.55:.12); c+=rim*(am+key*.12*sh)*mix(base,vec3(1.),.35);
  c+=glow;
  float fd=length((vW.xz-uFog.xy)*vec2(1.,1.25)); c=mix(c,uFogC,smoothstep(uFog.z,uFog.w,fd)*(id==46?.4:1.));
  o=vec4(max(c,vec3(0)),1.);
}`;

/* Glass, water, light and decals drawn on top of the solid world. Output is premultiplied. */
GLSL.trans = `#version 300 es
precision highp float; precision highp int; precision highp sampler2DArray;
in vec3 vW; in vec3 vN; in vec3 vO; in vec3 vON; in vec2 vUV; in vec4 vCol; in vec4 vMat; flat in vec4 vTint; flat in vec4 vExt;
layout(location=0) out vec4 o;
${GLSL.light}
uniform float uNight;
float foam(vec2 p,float t){ float s=0.,a=1.; for(int i=0;i<3;i++){ vec2 g=floor(p),f=fract(p); float m=1.; for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){ vec2 q=vec2(x,y); vec2 r=vec2(hash(g+q),hash(g+q+17.3)); r=.5+.4*sin(t*.7+6.28*r); m=min(m,length(q+r-f)); } s+=a*smoothstep(.62,.1,m); a*=.6; p=p*1.9+3.1; } return s; }
void main(){
  int id=int(vMat.w*255.+.5); vec3 N=normalize(vN),V=normalize(uCam-vW); vec4 c=vec4(0);
  if(vExt.z>0.&&ign(gl_FragCoord.xy)<vExt.z) discard;
  if(id==1){ /* bulging porthole glass */
    if(dot(N,V)<0.) N=-N; float nv=max(dot(N,V),0.),f=.05+.95*pow(1.-nv,4.); vec3 r=env(reflect(-V,N),.04); vec3 h=normalize(uSun+V); float s=pow(max(dot(N,h),0.),260.)*3.; vec2 q=vO.xy; float st=smoothstep(.02,.0,abs(q.x*.8+q.y*.6-.09)-.03)*smoothstep(.27,.1,length(q))*.10;
    c.rgb=r*f*1.2+s*mix(uKeyO,uKeyI,inside(vW))*.4+st*(uSkyI+.2); c.a=clamp(f*.55+.05+st*.4,0.,1.);
  } else if(id==2){ /* wash water, seen through the door. uv −1..1; ext: level, slosh, suds, spin */
    vec2 p=vUV*2.-1.; float r=length(p); if(r>1.) discard; float t=uTime,lv=vExt.x,sl=vExt.y; float w=lv+sl*(.09*sin(p.x*3.2+t*6.)+.05*sin(p.x*7.-t*9.))+p.x*sl*.16*sin(t*2.3); float d=w-p.y;
    vec3 tint=vTint.rgb; float ed=smoothstep(1.,.93,r); vec3 L=uSkyI+uKeyI*.35;
    if(d>0.){ float k=smoothstep(0.,.9,d); vec3 wc=mix(tint*1.05+.10,tint*.45,k); float ca=pow(noise(p*7.+vec2(t*1.2,-t*.8)),3.); c.rgb=(wc+ca*.35)*L; c.a=mix(.5,.74,k); }
    float fm=foam(p*5.5+vec2(t*.35*sl,0.),t*2.); float band=smoothstep(.36*vTint.w+.02,0.,abs(d+.03)*(1.+.7*fm)); float a=band*smoothstep(.15,.7,fm)*step(.02,vTint.w); c=mix(c,vec4((vec3(.86,.93,.97)*(.7+.35*fm))*L,1.)*.96,clamp(a,0.,1.));
    float dr=smoothstep(.72,1.,noise(vec2(p.x*15.,p.y*3.5+t*5.)))*sl*step(d,0.)*.5; c=mix(c,vec4(vec3(.75,.88,.95)*L,1.)*.6,dr*(1.-c.a)); c*=ed;
  } else if(id==3){ vec2 p=vUV*2.-1.; float a=smoothstep(1.,.15,length(p)); c=vec4(0,0,0,a*a*.62*vTint.w); }
  else if(id==4){ float a=vUV.y*smoothstep(0.,.25,vUV.x)*smoothstep(1.,.75,vUV.x); float d=.75+.5*noise(vec2(vUV.x*9.,uTime*.12+vUV.y*2.)); c=vec4(vTint.rgb*a*d*vTint.w,0.); }
  else if(id==5){ if(dot(N,V)<0.) N=-N; float f=.04+.96*pow(1.-max(dot(N,V),0.),5.); vec3 r=env(reflect(-V,N),.05); float s=smoothstep(.12,.0,abs(fract((vW.x+vW.y*.7+vW.z)*.32)-.5)-.09)*.05; c.rgb=r*f+s*(uSkyO+.15); c.a=clamp(f*.4+.05+s,0.,1.); c*=vTint.w; }
  else if(id==7){ float r=length(vUV*2.-1.); float a=pow(max(1.-r,0.),2.2); c=vec4(vTint.rgb*a*vTint.w,0.); }
  else if(id==8){ /* floor marker */ vec2 p=vUV*2.-1.; float r=length(p),k=.82+.05*sin(uTime*6.); float e=fwidth(r)*1.5; float a=smoothstep(k+e,k,r)*smoothstep(k-.2-e,k-.2,r); a+=smoothstep(.8,0.,r)*.18; c=vec4(vTint.rgb,1.)*a*vTint.w; }
  else if(id==9){ /* build grid */ vec2 g=abs(fract(vW.xz)-.5); vec2 e=fwidth(vW.xz); float l=max(smoothstep(.5-e.x*1.3,.5,g.x),smoothstep(.5-e.y*1.3,.5,g.y)); float d=smoothstep(.09,.05,length(fract(vW.xz+.5)-.5)); c=vec4(vTint.rgb,1.)*max(l*.32,d*.55)*vTint.w; }
  else if(id==10){ /* tile highlight */ vec2 g=abs(vUV-.5)*2.; float m=max(g.x,g.y); float e=fwidth(m); float a=smoothstep(.98,.98-e*2.,m)*(.28+.55*smoothstep(.86-e,.86,m)); c=vec4(vTint.rgb,1.)*a*vTint.w; }
  else if(id==11){ /* spill */ vec2 p=vUV*2.-1.; float an=atan(p.y,p.x); float r=length(p)*(1.+.14*sin(an*3.+vTint.w*9.)+.09*sin(an*5.+2.)); if(r>.9) discard; vec3 n=normalize(vec3(sin(p.x*9.+uTime)*.06,1.,cos(p.y*8.-uTime)*.06)); vec3 rf=env(reflect(-V,n),.08); float f=.12+.8*pow(1.-max(dot(n,V),0.),4.); float a=smoothstep(.9,.8,r); float fo=foam(p*4.,uTime*.5)*smoothstep(.55,.9,r)*.7; c=vec4(rf*f*1.5+vTint.rgb*.25*(uSkyI+.3)+fo*(uSkyI+uKeyI*.3),.5+.4*fo)*a; }
  else if(id==12){ /* arrow path */ float a=smoothstep(.5,.42,abs(vUV.x-.5))*smoothstep(0.,.2,vUV.y)*smoothstep(1.,.8,vUV.y); c=vec4(vTint.rgb,1.)*a*vTint.w; }
  o=c;
}`;

GLSL.partV = `#version 300 es
precision highp float; layout(location=0) in vec2 aQ; layout(location=1) in vec4 iP; layout(location=2) in vec4 iC; layout(location=3) in vec4 iX;
uniform mat4 uVP; uniform vec3 uR,uU; out vec2 vP; out vec4 vC; flat out vec4 vX;
void main(){ float c=cos(iX.y),s=sin(iX.y); vec2 q=mat2(c,s,-s,c)*(aQ*vec2(iX.z,1.)); vP=aQ; vC=iC; vX=iX; gl_Position=uVP*vec4(iP.xyz+(uR*q.x+uU*q.y)*iP.w,1.); }`;
GLSL.partF = `#version 300 es
precision highp float; in vec2 vP; in vec4 vC; flat in vec4 vX; out vec4 o; uniform float uTime; uniform vec3 uAmb;
void main(){ int k=int(vX.x+.5); float r=length(vP); vec4 c=vec4(0);
  if(k==0){ if(r>1.) discard; float z=sqrt(1.-r*r),f=pow(1.-z,2.2); vec3 ir=.55+.45*cos(6.283*(vec3(0.,.33,.67)+r*1.1+vP.y*.45+vX.w*3.+uTime*.12)); float h=smoothstep(.2,.05,length((vP-vec2(-.42,.46))*vec2(1.,1.4)))+.45*smoothstep(.12,.03,length(vP-vec2(.4,-.46))); c=vec4((mix(vec3(1),ir,.75)*f*1.15+h)*(uAmb*.9+.25),f*.4+.05+h*.6)*vC.a; }
  else if(k==1){ float a=pow(max(1.-r,0.),1.6)*vC.a; c=vec4(vC.rgb*(uAmb+.1)*a,a); }
  else if(k==2){ float a=max(0.,1.-abs(vP.x*vP.y)*22.-r*r)*(1.-r)+pow(max(1.-r*2.2,0.),2.); c=vec4(vC.rgb*a*vC.a*3.,0.); }
  else if(k==3){ if(max(abs(vP.x),abs(vP.y))>.9) discard; c=vec4(vC.rgb*(uAmb+.25),1.)*vC.a; }
  else if(k==4){ if(r>1.) discard; float f=smoothstep(1.,.4,r); c=vec4((vC.rgb+pow(max(1.-length(vP-vec2(-.3,.3))*2.4,0.),2.))*(uAmb+.2),.8)*f*vC.a; }
  else if(k==5){ float a=pow(max(1.-r,0.),2.)*vC.a; c=vec4(vC.rgb*a*2.,0.); }
  else if(k==6){ float a=smoothstep(1.,.2,abs(vP.x)*6.)*smoothstep(1.,.3,abs(vP.y)); c=vec4(vC.rgb*(uAmb+.1)*a,a*.6)*vC.a; }
  o=c; }`;

/* Screen-space icons, rings and numbers, drawn crisp after post-processing. */
GLSL.sprV = `#version 300 es
precision highp float; layout(location=0) in vec2 aQ; layout(location=1) in vec4 iP; layout(location=2) in vec4 iUV; layout(location=3) in vec4 iC; layout(location=4) in vec4 iX; uniform vec2 uS; out vec2 vQ; out vec2 vU; out vec4 vC; flat out vec4 vX;
void main(){ float c=cos(iX.z),s=sin(iX.z); vec2 q=mat2(c,s,-s,c)*(aQ*iP.zw); vec2 p=(iP.xy+q)/uS*2.-1.; gl_Position=vec4(p.x,-p.y,0.,1.); vQ=aQ*2.; vU=mix(iUV.xy,iUV.zw,aQ+.5); vC=iC; vX=iX; }`;
GLSL.sprF = `#version 300 es
precision highp float; in vec2 vQ; in vec2 vU; in vec4 vC; flat in vec4 vX; out vec4 o; uniform sampler2D uT;
void main(){ if(vX.x<.5){ vec4 t=texture(uT,vU); o=t*vC*vec4(vC.aaa,1.); }
  else if(vX.x<1.5){ /* progress ring */ float r=length(vQ),e=fwidth(r); float a=smoothstep(1.,1.-e*1.5,r)*smoothstep(.66-e*1.5,.66,r); float an=atan(vQ.x,-vQ.y)/6.28318+.5; an=fract(atan(vQ.x,-vQ.y)/6.28318+1.); float on=step(an,vX.y); vec4 bg=vec4(.05,.09,.16,.55); vec4 c=mix(bg,vC,on); o=vec4(c.rgb,1.)*c.a*a; }
  else if(vX.x<2.5){ float r=length(vQ),e=fwidth(r); float a=smoothstep(1.,1.-e*1.5,r); o=vec4(vC.rgb,1.)*vC.a*a; }
  else { vec2 q=abs(vQ)*vec2(vX.y,1.); vec2 d=max(q-vec2(vX.y-1.,0.),0.); float r=length(d),e=fwidth(r); float a=smoothstep(1.,1.-e*1.5,r); o=vec4(vC.rgb,1.)*vC.a*a; } }`;

/* Fullscreen passes */
GLSL.fs = `#version 300 es
precision highp float; out vec2 vU; void main(){ vec2 p=vec2(gl_VertexID==1?3.:-1.,gl_VertexID==2?3.:-1.); vU=p*.5+.5; gl_Position=vec4(p,0.,1.); }`;
GLSL.ssao = `#version 300 es
precision highp float; in vec2 vU; out vec4 o; uniform highp sampler2D uD; uniform vec4 uP; /* 1/P0,1/P5,P10,P14 */ uniform vec4 uS; /* 1/w,1/h,projScale,radius */
vec3 vp(vec2 u){ float d=texture(uD,u).r*2.-1.; float z=-uP.w/(d+uP.z); return vec3((u*2.-1.)*uP.xy*-z,z); }
void main(){ vec3 p=vp(vU); vec3 r=vp(vU+vec2(uS.x,0.))-p,l=p-vp(vU-vec2(uS.x,0.)),t=vp(vU+vec2(0.,uS.y))-p,b=p-vp(vU-vec2(0.,uS.y)); vec3 dx=abs(r.z)<abs(l.z)?r:l,dy=abs(t.z)<abs(b.z)?t:b; vec3 n=normalize(cross(dx,dy));
  float R=uS.w,pr=min(uS.z*R/-p.z,90.),ph=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))*6.2832,s=0.; 
  for(int i=0;i<11;i++){ float k=(float(i)+.5)/11.; float a=ph+float(i)*2.4; vec2 u=vU+vec2(cos(a),sin(a))*k*pr*uS.xy; vec3 v=vp(u)-p; float d=dot(v,v),q=dot(v,n)-.012; float f=max(R*R-d,0.); s+=f*f*f*max(q/(d+.004),0.); }
  float ao=max(0.,1.-s*2.1/(R*R*R*R*R*R*11.)*1.0); o=vec4(ao,fract(-p.z),0.,1.); o.g=-p.z/64.; }`;
GLSL.aoBlur = `#version 300 es
precision highp float; in vec2 vU; out vec4 o; uniform sampler2D uT; uniform vec2 uD;
void main(){ vec4 c=texture(uT,vU); float s=c.r,w=1.; for(int i=-3;i<=3;i++){ if(i==0) continue; vec4 t=texture(uT,vU+uD*float(i)); float k=exp(-float(i*i)*.12)*step(abs(t.g-c.g),.012); s+=t.r*k; w+=k; } o=vec4(s/w,c.g,0.,1.); }`;
GLSL.down = `#version 300 es
precision highp float; in vec2 vU; out vec4 o; uniform sampler2D uT; uniform vec2 uP; uniform float uK;
vec3 s(float x,float y){return min(texture(uT,vU+uP*vec2(x,y)).rgb,vec3(24.));}
void main(){ vec3 a=s(-1.,-1.),b=s(1.,-1.),c=s(-1.,1.),d=s(1.,1.),e=s(0.,0.); vec3 r; if(uK>.5){ float wa=1./(1.+max(a.r,max(a.g,a.b))),wb=1./(1.+max(b.r,max(b.g,b.b))),wc=1./(1.+max(c.r,max(c.g,c.b))),wd=1./(1.+max(d.r,max(d.g,d.b))),we=1./(1.+max(e.r,max(e.g,e.b))); r=(a*wa+b*wb+c*wc+d*wd+e*we)/(wa+wb+wc+wd+we); } else r=(a+b+c+d)*.18+e*.28; o=vec4(r,1.); }`;
GLSL.up = `#version 300 es
precision highp float; in vec2 vU; out vec4 o; uniform sampler2D uT,uB; uniform vec2 uP; uniform float uK;
void main(){ vec3 c=texture(uT,vU).rgb*4.; c+=(texture(uT,vU+uP*vec2(1,0)).rgb+texture(uT,vU-uP*vec2(1,0)).rgb+texture(uT,vU+uP*vec2(0,1)).rgb+texture(uT,vU-uP*vec2(0,1)).rgb)*2.; c+=texture(uT,vU+uP).rgb+texture(uT,vU-uP).rgb+texture(uT,vU+uP*vec2(1,-1)).rgb+texture(uT,vU+uP*vec2(-1,1)).rgb; o=vec4(c/16.*uK+texture(uB,vU).rgb,1.); }`;
GLSL.comp = `#version 300 es
precision highp float; in vec2 vU; out vec4 o; uniform sampler2D uT,uBl,uSoft,uMask; uniform vec4 uK; /* bloom, exposure, tilt, vignette */ uniform vec4 uG; /* saturation, warmth, fade, outline */ uniform vec2 uPx; uniform vec4 uOut; uniform float uTime; uniform vec3 uFadeC;
vec3 gt(vec3 x){ const float P=1.,a=1.02,m=.26,l=.42,c=1.18; float l0=((P-m)*l)/a,S0=m+l0,S1=m+a*l0,C2=(a*P)/(P-S1),CP=-C2/P; vec3 w0=1.-smoothstep(0.,m,x),w2=step(m+l0,x),w1=1.-w0-w2; return m*pow(x/m,vec3(c))*w0+(m+a*(x-m))*w1+(P-(P-S1)*exp(CP*(x-S0)))*w2; }
void main(){ vec3 c=texture(uT,vU).rgb; if(uK.z>0.){ float f=smoothstep(.27,.6,abs(vU.y-.47))*uK.z; c=mix(c,texture(uSoft,vU).rgb,f); }
  c+=texture(uBl,vU).rgb*uK.x; c*=uK.y; c*=mix(vec3(1),vec3(1.06,1.,.9),uG.y); c=gt(c); float l=dot(c,vec3(.3,.59,.11)); c=max(mix(vec3(l),c,uG.x),0.);
  c=pow(c,vec3(1./2.2)); vec2 q=vU-.5; c*=1.-uK.w*dot(q,q)*1.25;
  if(uG.w>0.){ float m=texture(uMask,vU).r,s=0.; for(int i=0;i<12;i++){ float a=float(i)*.5236; vec2 d=vec2(cos(a),sin(a)); s=max(s,texture(uMask,vU+d*uPx*uG.w).r); } float e=clamp(s-m,0.,1.); c=mix(c,uOut.rgb,e*uOut.a); c+=m*uOut.rgb*.10; }
  c=mix(c,uFadeC,uG.z); c+=(fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453)-.5)/255.; o=vec4(c,1.); }`;
GLSL.snap = `#version 300 es
precision highp float; in vec2 vU; out vec4 o; uniform sampler2D uT; uniform float uK;
vec3 gt(vec3 x){ const float P=1.,a=1.02,m=.26,l=.42,c=1.18; float l0=((P-m)*l)/a,S0=m+l0,S1=m+a*l0,C2=(a*P)/(P-S1),CP=-C2/P; vec3 w0=1.-smoothstep(0.,m,x),w2=step(m+l0,x),w1=1.-w0-w2; return m*pow(x/m,vec3(c))*w0+(m+a*(x-m))*w1+(P-(P-S1)*exp(CP*(x-S0)))*w2; }
void main(){ vec4 t=texture(uT,vU); vec3 c=t.a>.001?t.rgb/t.a:vec3(0); c=gt(c*uK*vec3(1.03,1.,.95)); float l=dot(c,vec3(.3,.59,.11)); c=max(mix(vec3(l),c,1.14),0.); o=vec4(pow(c,vec3(1./2.2)),t.a); }`;
