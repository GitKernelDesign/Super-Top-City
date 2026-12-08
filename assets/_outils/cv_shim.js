/* ------------------------------------------------------------------
   Shim canvas 2D minimal mais fidele, en JS pur.
   Sert a extraire les graphismes du jeu hors navigateur (V8 / mini-racer).
   Gere : fillRect, drawImage (3 / 5 / 9 args), save/restore, translate,
   rotate, scale, setTransform, arc+fill, strokeRect, globalAlpha,
   globalCompositeOperation ('source-over' / 'source-in'), styles hex et rgba.
   Toute la rasterisation est en voisin le plus proche (pixel art).
   ------------------------------------------------------------------ */
(function(){
'use strict';

function parseColor(s){
  if(typeof s!=='string') return [0,0,0,1];
  if(s.charAt(0)==='#'){
    if(s.length===4) return [parseInt(s[1]+s[1],16),parseInt(s[2]+s[2],16),parseInt(s[3]+s[3],16),1];
    if(s.length===7) return [parseInt(s.substr(1,2),16),parseInt(s.substr(3,2),16),parseInt(s.substr(5,2),16),1];
  }
  var m=/^rgba?\(([^)]*)\)$/.exec(s);
  if(m){
    var p=m[1].split(',').map(parseFloat);
    return [p[0]|0,p[1]|0,p[2]|0,(p.length>3?p[3]:1)];
  }
  return [0,0,0,1];
}

/* ---------------- canvas ---------------- */
function Canvas(w,h){
  this._w=0; this._h=0; this._px=null; this._ctx=null; this.style={};
  if(w) this.width=w;
  if(h) this.height=h;
}
Object.defineProperty(Canvas.prototype,'width',{
  get:function(){ return this._w; },
  set:function(v){ v=Math.max(0,Math.round(v)); if(v===this._w) return;
                   this._w=v; this._alloc(); if(this._ctx) this._ctx.reset(); }
});
Object.defineProperty(Canvas.prototype,'height',{
  get:function(){ return this._h; },
  set:function(v){ v=Math.max(0,Math.round(v)); if(v===this._h) return;
                   this._h=v; this._alloc(); if(this._ctx) this._ctx.reset(); }
});
Canvas.prototype._alloc=function(){
  var n=this._w*this._h*4;
  if(!this._px || this._px.length!==n) this._px=new Uint8ClampedArray(n);
  else this._px.fill(0);
};
Canvas.prototype.getContext=function(){
  if(!this._ctx){ this._ctx=new Ctx(this); }
  return this._ctx;
};

/* ---------------- contexte 2D ---------------- */
function Ctx(canvas){ this.canvas=canvas; this._stack=[]; this.reset(); }
Ctx.prototype.reset=function(){
  this._a=1; this._b=0; this._c=0; this._d=1; this._e=0; this._f=0;
  this.fillStyle='#000'; this.strokeStyle='#000'; this.lineWidth=1;
  this.globalAlpha=1; this.globalCompositeOperation='source-over';
  this.imageSmoothingEnabled=true; this._path=[];
};
Ctx.prototype.save=function(){
  this._stack.push({a:this._a,b:this._b,c:this._c,d:this._d,e:this._e,f:this._f,
    fs:this.fillStyle, ss:this.strokeStyle, lw:this.lineWidth, ga:this.globalAlpha,
    gco:this.globalCompositeOperation, ism:this.imageSmoothingEnabled});
};
Ctx.prototype.restore=function(){
  var s=this._stack.pop(); if(!s) return;
  this._a=s.a; this._b=s.b; this._c=s.c; this._d=s.d; this._e=s.e; this._f=s.f;
  this.fillStyle=s.fs; this.strokeStyle=s.ss; this.lineWidth=s.lw;
  this.globalAlpha=s.ga; this.globalCompositeOperation=s.gco; this.imageSmoothingEnabled=s.ism;
};
Ctx.prototype.translate=function(tx,ty){
  this._e+=this._a*tx+this._c*ty; this._f+=this._b*tx+this._d*ty;
};
Ctx.prototype.rotate=function(t){
  var cs=Math.cos(t), sn=Math.sin(t);
  var a=this._a,b=this._b,c=this._c,d=this._d;
  this._a=a*cs+c*sn; this._b=b*cs+d*sn;
  this._c=-a*sn+c*cs; this._d=-b*sn+d*cs;
};
Ctx.prototype.scale=function(sx,sy){
  this._a*=sx; this._b*=sx; this._c*=sy; this._d*=sy;
};
Ctx.prototype.setTransform=function(a,b,c,d,e,f){
  this._a=a; this._b=b; this._c=c; this._d=d; this._e=e; this._f=f;
};
Ctx.prototype.resetTransform=function(){ this.setTransform(1,0,0,1,0,0); };

Ctx.prototype._inv=function(X,Y){
  var a=this._a,b=this._b,c=this._c,d=this._d,det=a*d-b*c;
  if(!det) return null;
  var x=X-this._e, y=Y-this._f;
  return [(d*x-c*y)/det, (a*y-b*x)/det];
};
Ctx.prototype._bbox=function(pts){
  var x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;
  for(var i=0;i<pts.length;i++){
    var X=this._a*pts[i][0]+this._c*pts[i][1]+this._e;
    var Y=this._b*pts[i][0]+this._d*pts[i][1]+this._f;
    if(X<x0)x0=X; if(X>x1)x1=X; if(Y<y0)y0=Y; if(Y>y1)y1=Y;
  }
  return [x0,y0,x1,y1];
};

Ctx.prototype._blend=function(px,py,r,g,b,al){
  var cv=this.canvas, W=cv._w, H=cv._h;
  if(px<0||py<0||px>=W||py>=H) return;
  var p=cv._px, i=(py*W+px)*4;
  var da=p[i+3]/255;
  if(this.globalCompositeOperation==='source-in'){
    if(da<=0) return;
    p[i]=r; p[i+1]=g; p[i+2]=b; p[i+3]=al*da*255;
    return;
  }
  if(al>=1 && da>=1){ p[i]=r; p[i+1]=g; p[i+2]=b; p[i+3]=255; return; }
  var outA=al+da*(1-al);
  if(outA<=0){ p[i+3]=0; return; }
  p[i]  =(r*al+p[i]  *da*(1-al))/outA;
  p[i+1]=(g*al+p[i+1]*da*(1-al))/outA;
  p[i+2]=(b*al+p[i+2]*da*(1-al))/outA;
  p[i+3]=outA*255;
};

Ctx.prototype.fillRect=function(x,y,w,h){
  if(w<0){ x+=w; w=-w; }
  if(h<0){ y+=h; h=-h; }
  if(!w||!h) return;
  var col=parseColor(this.fillStyle);
  var al=col[3]*this.globalAlpha;
  if(al<=0) return;
  var cv=this.canvas, W=cv._w, H=cv._h;
  if(!W||!H) return;
  var bb=this._bbox([[x,y],[x+w,y],[x,y+h],[x+w,y+h]]);
  var px0=Math.max(0,Math.floor(bb[0])), py0=Math.max(0,Math.floor(bb[1]));
  var px1=Math.min(W-1,Math.floor(bb[2])), py1=Math.min(H-1,Math.floor(bb[3]));
  // chemin rapide : rectangle aligne sur la grille (cas 99 % du jeu)
  if(this._b===0 && this._c===0 && this._a>0 && this._d>0){
    var ax0=Math.round(this._a*x+this._e), ax1=Math.round(this._a*(x+w)+this._e);
    var ay0=Math.round(this._d*y+this._f), ay1=Math.round(this._d*(y+h)+this._f);
    if(ax1<ax0){ var t2=ax0; ax0=ax1; ax1=t2; }
    if(ay1<ay0){ t2=ay0; ay0=ay1; ay1=t2; }
    ax0=Math.max(0,ax0); ay0=Math.max(0,ay0);
    ax1=Math.min(W,ax1); ay1=Math.min(H,ay1);
    for(var yy=ay0; yy<ay1; yy++)
      for(var xx=ax0; xx<ax1; xx++)
        this._blend(xx,yy,col[0],col[1],col[2],al);
    return;
  }
  for(var py=py0; py<=py1; py++)
    for(var px=px0; px<=px1; px++){
      var u=this._inv(px+0.5,py+0.5);
      if(u && u[0]>=x && u[0]<x+w && u[1]>=y && u[1]<y+h)
        this._blend(px,py,col[0],col[1],col[2],al);
    }
};

Ctx.prototype.clearRect=function(x,y,w,h){
  var cv=this.canvas, W=cv._w, H=cv._h, p=cv._px;
  var x0=Math.max(0,Math.round(x)), y0=Math.max(0,Math.round(y));
  var x1=Math.min(W,Math.round(x+w)), y1=Math.min(H,Math.round(y+h));
  for(var yy=y0; yy<y1; yy++)
    for(var xx=x0; xx<x1; xx++)
      p[(yy*W+xx)*4+3]=0;
};

Ctx.prototype.drawImage=function(img){
  var a=arguments, sx=0, sy=0, sw, sh, dx, dy, dw, dh;
  if(a.length===3){ dx=a[1]; dy=a[2]; sw=img._w; sh=img._h; dw=sw; dh=sh; }
  else if(a.length===5){ dx=a[1]; dy=a[2]; dw=a[3]; dh=a[4]; sw=img._w; sh=img._h; }
  else { sx=a[1]; sy=a[2]; sw=a[3]; sh=a[4]; dx=a[5]; dy=a[6]; dw=a[7]; dh=a[8]; }
  if(!img || !img._px || !img._w || !img._h) return;
  if(!sw || !sh || !dw || !dh) return;
  var cv=this.canvas, W=cv._w, H=cv._h;
  if(!W||!H) return;
  var bb=this._bbox([[dx,dy],[dx+dw,dy],[dx,dy+dh],[dx+dw,dy+dh]]);
  var px0=Math.max(0,Math.floor(bb[0])), py0=Math.max(0,Math.floor(bb[1]));
  var px1=Math.min(W-1,Math.floor(bb[2])), py1=Math.min(H-1,Math.floor(bb[3]));
  var ga=this.globalAlpha, src=img._px, iw=img._w, ih=img._h;
  // chemin rapide : copie 1:1 decalee (ombre portee, tuiles, HUD)
  if(this._b===0 && this._c===0 && this._a===1 && this._d===1 &&
     dw===sw && dh===sh && this._e===Math.round(this._e) && this._f===Math.round(this._f)){
    var ox=Math.round(this._e), oy=Math.round(this._f);
    for(var yy=py0; yy<=py1; yy++){
      var syy=sy+((yy-oy)-dy);
      if(syy<0||syy>=ih) continue;
      for(var xx=px0; xx<=px1; xx++){
        var sxx=sx+((xx-ox)-dx);
        if(sxx<0||sxx>=iw) continue;
        var si=(syy*iw+sxx)*4, sa=src[si+3];
        if(!sa) continue;
        this._blend(xx,yy,src[si],src[si+1],src[si+2],sa/255*ga);
      }
    }
    return;
  }
  for(var py=py0; py<=py1; py++)
    for(var px=px0; px<=px1; px++){
      var u=this._inv(px+0.5,py+0.5);
      if(!u) return;
      var fu=(u[0]-dx)/dw, fv=(u[1]-dy)/dh;
      if(fu<0||fu>=1||fv<0||fv>=1) continue;
      var tx=Math.floor(sx+fu*sw), ty=Math.floor(sy+fv*sh);
      if(tx<0||ty<0||tx>=iw||ty>=ih) continue;
      var i2=(ty*iw+tx)*4, al2=src[i2+3]/255*ga;
      if(al2<=0) continue;
      this._blend(px,py,src[i2],src[i2+1],src[i2+2],al2);
    }
};

Ctx.prototype.beginPath=function(){ this._path=[]; };
Ctx.prototype.closePath=function(){};
Ctx.prototype.moveTo=function(){};
Ctx.prototype.lineTo=function(){};
Ctx.prototype.arc=function(cx,cy,r,a0,a1,ccw){ this._path.push([cx,cy,r]); };
Ctx.prototype.fill=function(){
  var col=parseColor(this.fillStyle), al=col[3]*this.globalAlpha;
  if(al<=0) return;
  var cv=this.canvas, W=cv._w, H=cv._h;
  for(var k=0;k<this._path.length;k++){
    var c0=this._path[k], cx=c0[0], cy=c0[1], r=c0[2];
    var bb=this._bbox([[cx-r,cy-r],[cx+r,cy+r]]);
    var px0=Math.max(0,Math.floor(bb[0])), py0=Math.max(0,Math.floor(bb[1]));
    var px1=Math.min(W-1,Math.floor(bb[2])), py1=Math.min(H-1,Math.floor(bb[3]));
    for(var py=py0; py<=py1; py++)
      for(var px=px0; px<=px1; px++){
        var u=this._inv(px+0.5,py+0.5);
        if(!u) continue;
        var ddx=u[0]-cx, ddy=u[1]-cy;
        if(ddx*ddx+ddy*ddy<=r*r) this._blend(px,py,col[0],col[1],col[2],al);
      }
  }
  this._path=[];
};
Ctx.prototype.stroke=function(){};
Ctx.prototype.strokeRect=function(x,y,w,h){
  var fs=this.fillStyle, lw=this.lineWidth||1, st=this.strokeStyle||'#000';
  this.fillStyle=st;
  this.fillRect(x-lw/2,y-lw/2,w+lw,lw);
  this.fillRect(x-lw/2,y+h-lw/2,w+lw,lw);
  this.fillRect(x-lw/2,y-lw/2,lw,h+lw);
  this.fillRect(x+w-lw/2,y-lw/2,lw,h+lw);
  this.fillStyle=fs;
};

/* ---------------- document simule ---------------- */
globalThis.document = {
  getElementById: function(){ return new Canvas(256,224); },
  createElement:  function(tag){ return new Canvas(); },
  addEventListener: function(){}
};
globalThis.window = globalThis;
globalThis.innerWidth = 1024;
globalThis.innerHeight = 768;
globalThis.devicePixelRatio = 1;
globalThis.addEventListener = function(){};
globalThis.removeEventListener = function(){};
globalThis.requestAnimationFrame = function(f){ globalThis.__frame=f; return 1; };
globalThis.cancelAnimationFrame = function(){};
globalThis.performance = { now: function(){ return Date.now(); } };

/* graine deterministe : meme monde a chaque extraction */
var __seed = 1337;
Math.random = function(){ __seed=(__seed*1664525+1013904223)>>>0; return __seed/4294967296; };

/* ---------------- outils d'extraction ---------------- */
var __B64='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/';
globalThis.__b64bytes=function(u8){
  var n=u8.length, out='', i=0, a, b, c;
  for(; i+2<n; i+=3){
    a=u8[i]; b=u8[i+1]; c=u8[i+2];
    out+=__B64[a>>2]+__B64[((a&3)<<4)|(b>>4)]+__B64[((b&15)<<2)|(c>>6)]+__B64[c&63];
  }
  if(n-i===1){ a=u8[i]; out+=__B64[a>>2]+__B64[(a&3)<<4]+'=='; }
  else if(n-i===2){ a=u8[i]; b=u8[i+1];
    out+=__B64[a>>2]+__B64[((a&3)<<4)|(b>>4)]+__B64[(b&15)<<2]+'='; }
  return out;
};
globalThis.__dump=function(cv){ return __b64bytes(cv._px); };
globalThis.__rows=function(cv,y0,rows){ return __b64bytes(cv._px.subarray(y0*cv._w*4,(y0+rows)*cv._w*4)); };
globalThis.__pack=function(list){
  var n=0,i;
  for(i=0;i<list.length;i++) n+=list[i]._px.length;
  var out=new Uint8Array(n), o=0;
  for(i=0;i<list.length;i++){ out.set(list[i]._px,o); o+=list[i]._px.length; }
  return __b64bytes(out);
};
globalThis.__mk=function(w,h){ var c=new Canvas(); c.width=w; c.height=h; return c; };
globalThis.J=function(v){ return JSON.stringify(v); };
})();
