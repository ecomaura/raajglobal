(function(){
  var d=document,RG=window.RG||{},$=function(s,c){return(c||d).querySelector(s)},$$=function(s,c){return[].slice.call((c||d).querySelectorAll(s))};
  d.documentElement.classList.add("js");
  var wa=function(t){return"https://wa.me/"+RG.whatsapp+"?text="+encodeURIComponent(t)};
  var inr=function(n){return"₹ "+Math.round(n).toLocaleString("en-IN")};
  // header
  var h=$(".hdr"),b=$(".burger"),n=$(".nav");
  var onS=function(){h.classList.toggle("stuck",scrollY>10)};onS();addEventListener("scroll",onS,{passive:true});
  function tog(o){n.classList.toggle("open",o);b.setAttribute("aria-expanded",o);d.body.style.overflow=o?"hidden":""}
  b.addEventListener("click",function(){tog(b.getAttribute("aria-expanded")!=="true")});
  addEventListener("keydown",function(e){if(e.key==="Escape")tog(false)});
  addEventListener("resize",function(){if(innerWidth>1120)tog(false)});
  // rates
  var live=null,lastOk=0;
  function paint(){
    $$("[data-rate]").forEach(function(e){var r=RG.rates[e.dataset.rate];e.textContent=r==null?"—":e.dataset.rate==="gold"?Math.round(r).toLocaleString("en-IN"):r.toFixed(2)});
    $$("[data-updated]").forEach(function(e){e.textContent="Gold: "+(live||"live rate unavailable")+". Silver: "+RG.updated});
    $$("[data-price]").forEach(function(e){var p=e.closest("[data-metal]"),r=RG.rates[p.dataset.metal];e.textContent=r==null?"Price on request":"≈ "+inr(r*p.dataset.g)});
  }
  // feed rows: ID, name, buy, sell, high, low (tab separated)
  function sellPerGram(text,id){
    var rows=text.replace(/<[^>]*>/g,"\n").split("\n");
    for(var i=0;i<rows.length;i++){var c=rows[i].trim().split("\t");if(c[0]===id){var v=parseFloat(c[3]);return v>0?v/10:null}}
    return null;
  }
  function poll(){
    var F=RG.feed,ctl=new AbortController(),t=setTimeout(function(){ctl.abort()},8000);
    fetch(F.url+"?_="+Date.now(),{signal:ctl.signal,cache:"no-store"})
      .then(function(r){if(!r.ok)throw new Error("HTTP "+r.status);return r.text()})
      .then(function(x){var g=sellPerGram(x,F.goldId);if(g==null)throw new Error("gold row "+F.goldId+" not found");
        RG.rates.gold=g;lastOk=Date.now();live=new Date().toLocaleString("en-IN",{day:"numeric",month:"short",hour:"numeric",minute:"2-digit"})})
      .catch(function(err){console.warn("Gold feed:",err.message);if(Date.now()-lastOk>60000){RG.rates.gold=null;live=null}})
      .then(function(){clearTimeout(t);paint();setTimeout(next,F.every)});
  }
  function next(){if(d.hidden)setTimeout(next,RG.feed.every);else poll()}
  paint();if(RG.feed)poll();
  // whatsapp links
  $$("[data-wa]").forEach(function(a){a.href=wa(a.dataset.wa);a.target="_blank";a.rel="noopener"});
  $$("[data-wa-metal]").forEach(function(a){var p=a.closest("[data-metal]");a.href=wa("Hello RaajGlobal, I would like a quote for "+p.dataset.g+" g "+p.dataset.metal+" bar.");a.target="_blank";a.rel="noopener"});
  // forms -> WhatsApp
  $$("form[data-quote]").forEach(function(f){f.addEventListener("submit",function(e){e.preventDefault();if(!f.checkValidity()){f.reportValidity();return}
    var v=function(k){return(f.elements[k]&&f.elements[k].value||"").trim()};
    var t="Hello RaajGlobal, I would like a quote.\nName: "+v("name")+"\nMobile: "+v("mobile")+(v("metal")?"\nMetal: "+v("metal"):"")+(v("weight")?"\nWeight/Quantity: "+v("weight"):"")+(v("message")?"\nMessage: "+v("message"):"");
    var btn=$("button[type=submit] span",f);if(btn)btn.textContent="Opening WhatsApp…";
    open(wa(t),"_blank","noopener");setTimeout(function(){if(btn)btn.textContent=btn.dataset.t},2500)})});
  // weight tabs
  $$(".tabs").forEach(function(t){var bs=$$("button",t);bs.forEach(function(x){x.addEventListener("click",function(){bs.forEach(function(y){y.setAttribute("aria-selected",y===x);$("#"+y.dataset.p).hidden=y!==x})})})});
  // reveal
  var els=$$(".rv");
  if("IntersectionObserver"in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add("in");io.unobserve(e.target)}})},{threshold:.12,rootMargin:"0px 0px -6% 0px"});els.forEach(function(e){io.observe(e)})}else els.forEach(function(e){e.classList.add("in")});
  // page transition
  d.addEventListener("click",function(e){var a=e.target.closest("a");if(!a||e.metaKey||e.ctrlKey||e.shiftKey||a.target||a.hasAttribute("download"))return;
    var u=new URL(a.href,location);if(u.origin!==location.origin||u.pathname===location.pathname||a.getAttribute("href").charAt(0)==="#")return;
    e.preventDefault();d.body.classList.add("leaving");setTimeout(function(){location.href=a.href},220)});
  addEventListener("pageshow",function(e){if(e.persisted)d.body.classList.remove("leaving")});
})();
