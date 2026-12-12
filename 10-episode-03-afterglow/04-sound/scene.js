'use strict';
// A deterministic studio. Stepping backwards gives exactly the same picture.
const Studio = (() => {
  const surface = document.getElementById('scene');
  const c = surface.getContext('2d', {alpha:false});
  const W = 1920, H = 1080, TAU = Math.PI*2;
  const {sin,cos,sqrt,abs,exp,min,max,pow} = Math;
  const clamp = x => max(0,min(1,x));
  const smooth = x => (x=clamp(x),x*x*(3-2*x));
  const mix = (a,b,x) => a+(b-a)*x;
  const rgb = (a,b,k) => 'rgb('+a.map((x,i)=>Math.round(mix(x,b[i],k))).join(',')+')';
  const texture = (w,h) => {
    const t=document.createElement('canvas');t.width=w;t.height=h;return t;
  };
  let state = 80317;
  const rand = () => (state = Math.imul(1664525,state)+1013904223>>>0)/4294967296;
  function pool(ctx,x,y,rx,ry,color) {
    ctx.save();ctx.translate(x,y);ctx.scale(rx,ry);
    const g=ctx.createRadialGradient(0,0,0,0,0,1);
    g.addColorStop(0,color);g.addColorStop(1,'rgba(0,0,0,0)');
    ctx.fillStyle=g;ctx.fillRect(-1,-1,2,2);ctx.restore();
  }
  function floor(impact) {
    const t = texture(W,H), b=t.getContext('2d');
    b.fillStyle='#05070b';b.fillRect(0,0,W,H);
    pool(b,impact?1270:1030,490,1430,860,impact?'#1a2e46':'#142946');
    pool(b,impact?330:270,510,700,620,impact?'#112239':'#10203b');
    pool(b,1600,40,470,500,'#101c29');
    const data=b.getImageData(0,0,W,H);
    for(let i=0;i<data.data.length;i+=4) {
      const grain=(rand()-.5)*3.7;
      for(let j=0;j<3;j++) data.data[i+j]+=grain;
    }
    b.putImageData(data,0,0);
    return t;
  }
  const dark=floor(false),court=floor(true);
  const copperGlow=texture(2120,730);
  pool(copperGlow.getContext('2d'),1060,365,1060,365,'#623212');
  function stroke(path,w,color,alpha=1,dy=0,dx=0) {
    c.save();c.translate(dx,dy);c.globalAlpha=clamp(alpha);c.lineWidth=w;c.strokeStyle=color;c.stroke(path);c.restore();
  }
  // Each filament and every particle keeps a fixed position in the bundle.
  const wires=Array.from({length:18},(_,j)=>{
    const z=280-32*j;
    const grains=Array.from({length:490},(_,k)=>({
      x:-1320+(k+rand())*2640/490,
      dy:(rand()+rand()+rand()-1.5),dz:(rand()-.5)*2,
      bright:rand(),size:rand()**3,phase:rand()*TAU
    }));
    return {z,grains,n:j-8.5,phase:rand()*TAU,primary:j%3===1};
  });
  function strings(f,drive) {
    const t=f/24, warm=smooth(drive*1.37);
    c.drawImage(dark,0,0);
    c.globalCompositeOperation='lighter';
    c.globalAlpha=.48*warm;
    c.drawImage(copperGlow,Math.round(-30+180*sin(.94*t)),161);
    c.globalAlpha=1;
    const camX=176*sin(.65*t-.88), camZ=104*cos(t*.64);
    const particleColors=[
      rgb([75,132,202],[239,125,53],warm),
      rgb([119,186,250],[252,180,100],warm),
      rgb([189,224,255],[255,230,178],warm)
    ];
    const middle=rgb([50,116,214],[241,131,61],warm);
    const edge=rgb([153,206,247],[255,208,146],warm);
    const hot=rgb([227,242,255],[255,240,202],warm);
    for(const w of wires) {
      const phi=w.n*.134, twist=.6*cos(1.31*t+phi*.56);
      const opacity=1/(1+Math.pow(abs(w.z+68)/230,3));
      const off=(1-warm);
      const phase=1.35*t+phi;
      function project(x,dy=0,dz=0) {
        const u=x*.001;
        const z=w.z+132*sin(3.5*u+phase)+dz;
        const k=1640/(1640+z+camZ);
        // Strands stretch across world X. Move the camera sideways with a compensating pan.
        const sx=960+(x-camX)*k+camX;
        const profile=exp(-.79*u*u);
        const y=-.139*x+(w.n*9.5+13*sin(phi*2.5))+
          (67+drive*103)*profile*sin(u*5.0-phase+twist)+
          (23+49*drive)*profile*cos(u*8.9+1.26*t+.53*phi)+
          7*sin(u*6.1+phase+4*phi)+dy;
        return [sx,539+y*k,k];
      }
      const path=new Path2D();
      for(let j=0;j<=184;j++) {
        const p=project(-1410+2820*j/184);
        if(j===0)path.moveTo(p[0],p[1]);else path.lineTo(p[0],p[1]);
      }
      const weight=w.primary?1.7:.84;
      const power=(.22+.78*warm)*opacity;
      const grad = c.createLinearGradient(0,0,W,0);
      const spot=.52+.23*cos(phi*3+.94*t);
      grad.addColorStop(0,middle);grad.addColorStop(spot-.15,middle);
      grad.addColorStop(spot,hot);grad.addColorStop(spot+.15,middle);grad.addColorStop(1,edge);
      if(w.primary){
        stroke(path,13,middle,.13*power);
        stroke(path,weight*(1.1+2.8*warm),middle,.69*power);
        stroke(path,weight*(.7+warm),grad,.94*power,-(.3+1.6*warm));
        stroke(path,.92,hot,power*.93,-(.3+1.77*warm));
      } else {
        stroke(path,1.34+1.86*warm,grad,.93*power);
      }
      const dusts=[[],[],[]];
      for(const s of w.grains) {
        const spread=(9+off*49)*(1+.31*cos(s.x*.004+t+w.phase));
        const [x,y,k]=project(s.x,s.dy*spread+sin(s.phase+t*1.61)*6*off,s.dz*spread*1.4);
        if(x<0 || x>W) continue;
        const b=s.bright>.947?2:s.bright>.55?1:0;
        const r=(1.18+2.65*s.size)*k*(.83+.33*opacity);
        dusts[b].push(x,y,r);
      }
      for(let b=0;b<3;b++) {
        c.fillStyle=particleColors[b];
        c.globalAlpha=clamp((.25+b*.37)*opacity*(.99-.77*warm));
        const d=dusts[b];
        for(let i=0;i<d.length;i+=3)c.fillRect(d[i],d[i+1],d[i+2],d[i+2]);
      }
      c.globalAlpha=1;
    }
    c.globalCompositeOperation='source-over';
  }

  // Sphere lighting is fixed in camera space. Spin its surface, seam and felt together.
  const R=221, D=R*2+12, half=D/2;
  let ballModel;
  function makeBall() {
    const canvas=texture(D,D),ctx=canvas.getContext('2d');
    const raster=ctx.createImageData(D,D), pixels=[];
    const pattern=new Float32Array(1024*512);
    for(let i=0;i<pattern.length;i++) pattern[i]=(rand()-.5)*.34+(rand()-.5)*.16;
    for(let i=1024;i<pattern.length;i++) pattern[i]+=.54*pattern[i-1024];
    for(let y=0;y<D;y++) for(let x=0;x<D;x++) {
      const nx=(x+.5-half)/R,ny=(y+.5-half)/R,rr=nx*nx+ny*ny;
      const dist=(sqrt(rr)-1)*R;
      if(dist>4)continue;
      const opacity=clamp((rand()*5-1.6-dist)*.83);
      if(opacity<=0) continue;
      const nz=sqrt(max(0,1-rr));
      const key=max(0,-.74*nx-.62*ny+.27*nz);
      const side=max(0,.89*nx-.46*ny-.34*nz);
      const v=.14+.82*pow(key,.87)+.25*side**1.4+.14*nz;
      const fuzz=(.21+.8*key+.56*side)*Math.pow(1-nz,3.2);
      const i=(y*D+x)*4;
      raster.data[i+3]=opacity*255;
      const q=ny*.84+nz*.5426, a=nz*.84-ny*.5426;
      pixels.push([i,nx,q,a,v,fuzz]);
    }
    return {canvas,ctx,raster,pixels,pattern};
  }
  function tennisBall(x,y,angle,squash) {
    ballModel ??= makeBall();
    const {raster,ctx,pixels,pattern,canvas}=ballModel, out=raster.data;
    const ca=cos(angle),sa=sin(angle);
    for(let p=0;p<pixels.length;p++) {
      const [i,nx,q,a,v,fuzz]=pixels[p];
      const u=ca*nx+sa*a,w=ca*a-sa*nx;
      // Blend three projections. A single noise map would stretch into streaks at grazing angles.
      const U=Math.floor(u*206+256), V=Math.floor(q*206+256), Z=Math.floor(w*206+256);
      const grain=(pattern[(V<<10)+U]*abs(w) + pattern[(Z<<10)+V+512]*abs(u)
        + pattern[(U<<10)+Z]*abs(q));
      const seam=abs(u*u-q*q-.84*w + .011*grain);
      const white=smooth((.076-seam)*68);
      const groove=smooth((.103-seam)*53)*(1-white);
      const light=v*(.95+grain*.84-.34*groove);
      out[i]=13+(171+62*white)*light+152*fuzz;
      out[i+1]=18+(197+29*white)*light+178*fuzz;
      out[i+2]=7+(23+172*white)*light+40*fuzz+4*grain;
    }
    ctx.putImageData(raster,0,0);
    const dx=D*(1-.104*squash),dy=D*(1+.044*squash);
    c.drawImage(canvas,x-dx/2,y-dy/2,dx,dy);
  }
  function racket(f) {
    const a=f-48, time=Math.max(0,a);
    const compression=time<8 ? sin(time*Math.PI/8) : 0;
    const bend=time<8 ? compression : -.4*exp(-(time-8)*.137)*sin((time-8)*.57);
    const travel=a<0 ? 20*a+.138*a*a : a<8 ? 0 : -17.6*(a-8)+.115*(a-8)**2;
    const tilt=.54;
    const CX=1160, CY=511;
    const ballX=CX-R+travel+compression*53;
    const ballY=CY-.34*a+.01*a*a;
    c.drawImage(court,0,0);
    c.save();c.translate(CX,CY);c.rotate(-.107);c.translate(-CX,-CY);
    pool(c,ballX,ballY,410,395,'rgba(65,69,40,.15)');
    tennisBall(ballX,ballY,.47+.036*a,compression);
    const hoopX=852,hoopY=1148;
    const point=(u,v)=>{
      const r2=(u*u+v*v);
      const depth = 30*bend*exp(-r2/93000);
      const lens=1/(1+.00016*u);
      return [CX+(u*tilt+depth)*lens,CY+v*lens];
    };
    const rim=new Path2D();
    for(let j=0;j<=288;j++) {
      const p=point(hoopX*cos(j*TAU/288),hoopY*sin(j*TAU/288));
      if(j===0)rim.moveTo(...p);else rim.lineTo(...p);
    }
    function string(vertical,i) {
      const coord=i*96;
      const maxSpan=vertical?hoopY:hoopX;
      const end=maxSpan*sqrt(1-(coord/(vertical?hoopX:hoopY))**2);
      const path=new Path2D();
      for(let n=0;n<=96;n++){
        const u=end*(n/48-1);
        const [x,y]=vertical?point(coord,u):point(u,coord);
        if(n===0)path.moveTo(x,y);else path.lineTo(x,y);
      }
      const line=vertical?c.createLinearGradient(0,0,0,H):c.createLinearGradient(580,0,1590,0);
      line.addColorStop(0,'#486579');line.addColorStop(.3,'#92aab8');line.addColorStop(.51,'#c0cdd3');
      line.addColorStop(.75,'#647e8f');line.addColorStop(1,'#213440');
      const alpha=vertical?.9-.27*Math.pow(abs(i)/8,2):.81;
      const q=vertical?1-.017*i:1;
      stroke(path,10*q,'#00050a',alpha*.58,3,3);
      stroke(path,8*q,'#15202c',alpha);
      stroke(path,6*q,'#436175',alpha);
      stroke(path,4*q,line,alpha,vertical?0:-1,vertical?-1:0);
      stroke(path,1.2*q,'#e3f2f6',alpha*.78,vertical?0:-2.3,vertical?-2.3:0);
    }
    // A cutaway through the middle string exposes the first point of contact.
    c.save();c.beginPath();
    c.moveTo(...point(0,-1200));
    for(let y=-1200;y<=1200;y+=8)c.lineTo(...point(0,y));
    c.lineTo(2100,1800);c.lineTo(2100,-1200);c.closePath();c.clip();
    for(let i=-8;i<=8;i++)string(false,i);
    for(let i=1;i<=8;i++)string(true,i);
    for(let j=1;j<=8;j++) for(let i=-8;i<=8;i++) {
      if((i+j)%2 || (j*96/hoopX)**2+(i*96/hoopY)**2>=1)continue;
      const [x,y]=point(j*96,i*96);
      const p=new Path2D();p.moveTo(x-6,y+.18*i);p.lineTo(x+6,y-.18*i);
      stroke(p,6,'#3e5568',.84);stroke(p,2.3,'#b3cad7',.9,-1.3);
    }
    const carbon=c.createLinearGradient(0,-20,0,1140);
    carbon.addColorStop(0,'#121b23');carbon.addColorStop(.19,'#384953');
    carbon.addColorStop(.41,'#101c26');carbon.addColorStop(.7,'#223244');carbon.addColorStop(1,'#0b131c');
    stroke(rim,66,'#05090d');stroke(rim,61,carbon);stroke(rim,50,'#101920');
    stroke(rim,44,'#060c11');stroke(rim,38,carbon);stroke(rim,30,'#0e161e');
    stroke(rim,10,'#070a0e');stroke(rim,2.5,'#95b5c9',.76,0,-29);
    stroke(rim,1.6,'#b3d6e8',.56,0,22);
    c.restore();
    string(true,0);
    if(a>=0 && a<12) {
      const [x,y]=point(0,0);
      c.save();c.globalCompositeOperation='lighter';c.globalAlpha=.94*exp(-a*.21);
      pool(c,x,y,94,145,'#a76730');
      pool(c,x,y,17,85,'#e5bb68');
      c.restore();
    }
    c.restore();
  }
  return {render:(impact,f,drive,playing)=>{
    // Leave CPU headroom for audio on lower-power devices. Pausing reveals the full raster.
    const width=playing ? (surface.clientWidth<=800 ? 800 : 1280) : W;
    if(surface.width!==width) {
      surface.width=width;
      surface.height=width*H/W;
      c.setTransform(width/W,0,0,width/W,0,0);
    }
    if(impact)racket(f);else strings(f,drive);
  }};
})();
