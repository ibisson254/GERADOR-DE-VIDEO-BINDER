// tempos do áudio (s): mudar aqui ressincroniza tudo
const A = { cara:1.0, tiros:2.4, fimTiros:3.62, riso:3.85, frase2:4.85, carta2:5.95, ultimo:7.0, sala:7.4 };
window.GORRO = `<g><path d="M404 594 Q398 520 452 490 Q520 462 580 512 Q622 552 612 612 Q604 622 594 612 Q590 572 562 556 L566 596 Z" fill="#C8352B" stroke="#24140D" stroke-width="6" stroke-linejoin="round"/>
 <path d="M452 512 Q500 494 552 540" fill="none" stroke="#8F2019" stroke-width="5"/><circle cx="603" cy="626" r="21" fill="#F4F1E8" stroke="#24140D" stroke-width="5"/>
 <path d="M396 584 Q392 562 414 560 Q486 540 556 560 Q578 562 574 586 Q572 600 556 598 Q486 580 414 600 Q398 602 396 584 Z" fill="#F4F1E8" stroke="#24140D" stroke-width="6"/></g>`;
last='';
const st=document.createElement('div'); st.style.cssText='position:absolute;inset:0'; document.getElementById('stage').insertBefore(st, document.getElementById('bug'));
const $=id=>document.getElementById(id);
$('bug').style.top='236px'; $('cred').style.top='322px'; $('sub').style.cssText='left:60px;right:60px;bottom:330px;font-size:60px;white-space:nowrap;z-index:4';
const FT='font-family:Geist,Arial;font-weight:700;color:#fff;text-align:center;white-space:nowrap;', cl=x=>Math.max(0,Math.min(1,x)), eo=x=>1-Math.pow(1-cl(x),3);
const D='position:absolute;left:0;top:0;width:1080px;height:1920px;';
const tit=(h,s=78,y=410)=>`<div style="position:absolute;left:34px;right:34px;top:${y}px;padding:16px 0 20px;background:rgba(58,58,62,.94);font-size:${s}px;line-height:1.08;text-shadow:0 3px 0 rgba(0,0,0,.55);${FT}">${h}</div>`;
const W=580, H=W*1040/744, X=(1080-W)/2, Y=640;
const N=19, BW=218, BH=BW*1040/744, r=i=>{const v=Math.sin(i*127.1+3.7)*43758.5;return v-Math.floor(v);};
// raios cravados à volta da carta: a arte do Ragavan fica visível até ao último
const alvo=i=>{ const a=i*2.399, cx=540+Math.cos(a)*(285+30*r(i)), cy=Y+H/2+Math.sin(a)*(350+30*r(i+9)); return [cx,cy,(r(i+40)-.5)*80]; };
const tHit=i=>A.tiros+i*(A.fimTiros-A.tiros)/(N-1);
const golpe=(i,t)=>{ const u=(t-(tHit(i)-.07))/.07; if(u<0) return ''; const q=cl(u),[cx,cy,ro]=alvo(i), sx=540+(cx-540)*3.2, sy=2100; const x=sx+(cx-sx)*q,y=sy+(cy-sy)*q,s=1+.9*(1-q); return `<img src="cards/bolt_s.png" style="position:absolute;left:${x-BW/2}px;top:${y-BH/2}px;width:${BW}px;transform:rotate(${ro+(1-q)*70}deg) scale(${s});filter:drop-shadow(0 6px 8px rgba(0,0,0,.7))">`; };
const estouro=(cx,cy,q,k)=>{ if(q<0||q>=1) return ''; const p=[...Array(20)].map((_,j)=>{const a=j*Math.PI/10+k, R=(j%2?.42:1)*(90+150*q)*(k<0?2.1:1); return `${cx+Math.cos(a)*R},${cy+Math.sin(a)*R}`;}).join(' '); return `<polygon points="${p}" fill="${q<.5?'#FFF3B0':'#FF8A2A'}" stroke="#24140D" stroke-width="8" stroke-linejoin="round" opacity="${1-q*q}"/>`; };
const fumo=(t,o)=>[...Array(9)].map((_,j)=>{const p=(t*.45+j*.137)%1; return `<circle cx="${X+40+r(j)*(W-80)+34*Math.sin(t*2+j)}" cy="${Y+H*.75-p*620}" r="${34+p*74}" fill="#8d8a88" opacity="${o*.42*(1-p)*Math.min(1,p*6)}"/>`;}).join('');
const cartaV=(t,sh,dark,s=1,rot=0)=>`<div style="${D}transform-origin:540px ${Y+H/2}px;transform:translate(${sh[0]}px,${sh[1]}px) rotate(${rot}deg) scale(${s})"><img src="cards/aura/vermelho_${String(Math.floor(t*15)%30).padStart(3,'0')}.webp" style="position:absolute;left:${X-210*W/920}px;top:${Y-210*W/920}px;width:${1340*W/920}px;height:${(920*1040/744+420)*W/920}px"><img src="cards/ragavan.png" style="position:absolute;left:${X}px;top:${Y}px;width:${W}px;height:${H}px;filter:brightness(${1-.5*dark}) sepia(${.5*dark})">`;
const veu='<div style="'+D+'background:rgba(5,10,16,.74);backdrop-filter:blur(6px)"></div>';
const noir=t=>{ const j=Math.floor(t*24); return `<div style="${D}background:radial-gradient(ellipse at 50% 47%,transparent 45%,rgba(0,0,0,.78) 100%)"></div><div style="${D}background:repeating-linear-gradient(0deg,rgba(0,0,0,.20) 0 3px,transparent 3px 7px)"></div><div style="${D}background:rgba(255,255,255,${.03+.05*r(j)})"></div>${[0,1,2].map(k=>`<div style="position:absolute;top:0;height:1920px;width:${2+k%2}px;left:${r(j*3+k)*1080}px;background:rgba(255,255,255,${.12+.3*r(j+k*7)})"></div>`).join('')}`; };
const base=window.render;
window.render=t=>{
  base(t);
  let h='', nb=false, sub_=true, zoom='';
  const n=[...Array(N)].filter((_,i)=>t>=tHit(i)).length;
  if(t<A.cara){ // o Ragavan chega
    const q=eo(t/.16), sh=t>.16&&t<.34?[(Math.floor(t*30)%2?9:-9),0]:[0,0];
    h=veu+cartaV(t,sh,0,1-.12*(1-q)*(t>0?1:0)+.02*t,-2+1.5*Math.sin(t*5))+'</div>'+tit('ELE BAIXOU O RAGAVAN<br>NO TURNO 1');
  } else if(t<A.tiros-.1){ nb=true; zoom=1+.16*eo((t-A.cara)/1.2); h=noir(t); }
  else if(t<A.riso){ // rajada
    const k=Math.floor(t*30), at=t<A.fimTiros+.08&&t>=A.tiros, sh=at?[(r(k)-.5)*44,(r(k+5)-.5)*36]:[0,0], ul=n-1;
    h=veu+cartaV(t,sh,n/N*.7,1,at?(r(k+9)-.5)*5:0)+[...Array(N)].map((_,i)=>golpe(i,t)).join('')+'</div>'
     +`<svg style="${D}" viewBox="0 0 1080 1920">${[ul,ul-1,ul-2].filter(i=>i>=0).map(i=>{const[a,b]=alvo(i);return estouro(a,b,(t-tHit(i))/.14,i);}).join('')}</svg>`
     +(at&&t<A.tiros+.07?`<div style="${D}background:rgba(255,240,190,.22)"></div>`:'')+tit(`${n*3} DE DANO`,128); sub_=false;
  } else if(t<A.carta2){ nb=true; const f2=t>=A.frase2; zoom=f2?1.02+.13*cl((t-A.frase2)/1.1):1.05+.03*Math.sin(t*40); h=noir(t); }
  else if(t<A.sala){ // a carta a fumegar e o tiro de misericórdia
    const u=t-A.ultimo, k=Math.floor(t*30), sh=u>=0&&u<.3?[(r(k)-.5)*70*(1-u*3),(r(k+5)-.5)*70*(1-u*3)]:[0,0], q=cl((u+.1)/.1);
    const fim=u<-.1?'':`<img src="cards/bolt.png" style="position:absolute;left:${540-190}px;top:${Y+H/2-266+(1-q)*1400}px;width:380px;transform:rotate(${-9+(1-q)*200}deg) scale(${1+1.2*(1-q)});filter:drop-shadow(0 10px 14px rgba(0,0,0,.8))">`;
    h=veu+cartaV(t,sh,.8,1+.03*(t-A.carta2),0)+[...Array(N)].map((_,i)=>golpe(i,9)).join('')+`<svg style="${D}" viewBox="0 0 1080 1920">${fumo(t,1)}</svg>`+fim+'</div>'
     +(u>=0?`<svg style="${D}" viewBox="0 0 1080 1920">${estouro(540,Y+H/2,u/.26,-1)}</svg>`:'')+(u>=0&&u<.07?`<div style="${D}background:rgba(255,245,210,.75)"></div>`:'')
     +tit(u>=0?'60 DE DANO':'57 DE DANO',128); if(u>=-.05) sub_=false;
  } else { sub_=false; h=tit('20 RAIOS NUM<br>MACAQUINHO 2/1',84); }
  st.innerHTML=h;
  $('world').style.filter=nb?'grayscale(1) contrast(1.25) brightness(.95)':''; $('world').style.transformOrigin='540px 900px'; $('world').style.transform=zoom?`scale(${zoom})`:'';
  $('sub').style.visibility=sub_?'':'hidden';
};
