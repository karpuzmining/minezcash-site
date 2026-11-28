const $=id=>document.getElementById(id);
const fmt=(n,d=2)=>n.toLocaleString('en-US',{minimumFractionDigits:d,maximumFractionDigits:d});
function calc(){
  const hr=+$('hr').value*1e3, pw=+$('pw').value, kwh=+$('kwh').value, fee=+$('fee').value/100,
        px=+$('px').value, net=+$('net').value*1e9, sub=+$('sub').value, share=+$('share').value/100,
        bt=+$('bt').value, up=+$('up').value/100;
  const blocks=86400/bt;
  const zec= net>0 ? (hr/net)*blocks*sub*share*(1-fee)*up : 0;
  const rev=zec*px, pcost=pw/1000*24*kwh*up, profit=rev-pcost;
  const be= pw>0 ? rev/(pw/1000*24*up) : 0;
  $('o-zec').textContent=fmt(zec,5)+' ZEC';
  $('o-rev').textContent='$'+fmt(rev);
  $('o-pow').textContent='−$'+fmt(pcost);
  $('o-profit').textContent=(profit<0?'−$':'$')+fmt(Math.abs(profit));
  $('o-month').textContent='≈ '+(profit<0?'−$':'$')+fmt(Math.abs(profit*30.4),0)+' / month';
  $('o-be').textContent='$'+fmt(be,3)+'/kWh';
  $('o-eff').textContent=hr>0?fmt(pw/(hr/1e3),2)+' J/kSol':'n/a';
}
const preset=$('preset');
if(preset && $('hr')){
  preset.addEventListener('change',e=>{if(e.target.value!=='custom'){const[h,p]=e.target.value.split(',');$('hr').value=h;$('pw').value=p;}calc();});
  document.querySelectorAll('#calc input, #calculator input').forEach(i=>i.addEventListener('input',()=>{if(i.id==='hr'||i.id==='pw')preset.value='custom';calc();}));
}
(function(){
  const chips=[...document.querySelectorAll('#pools .chip')];
  if(!chips.length) return;
  function apply(key){
    document.querySelectorAll('#pools tbody tr').forEach(tr=>{
      const tier=tr.getAttribute('data-tier')||'';
      let show=true;
      if(key==='all') show=true;
      else if(key==='shielded') show=tr.hasAttribute('data-shielded') || (tr.classList.contains('grp') && tier==='best') || tier==='own';
      else if(key==='solo') show=tr.hasAttribute('data-solo') || (tr.classList.contains('grp') && (tier==='best'||tier==='own')) || tier==='own';
      else show=tier===key;
      tr.style.display=show?'':'none';
    });
  }
  chips.forEach(c=>c.addEventListener('click',()=>{
    chips.forEach(x=>x.classList.remove('on'));
    c.classList.add('on');
    apply(c.getAttribute('data-filter')||'all');
  }));
})();
if($('hr') && $('net')) calc();
