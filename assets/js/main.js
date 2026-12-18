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
  addEventListener("resize",function(){if(innerWidth>1020)tog(false)});
  // rates
  $$("[data-rate]").forEach(function(e){var r=RG.rates[e.dataset.rate];e.textContent=r%1?r.toFixed(2):r.toLocaleString("en-IN")});
  $$("[data-updated]").forEach(function(e){e.textContent=RG.updated});
  $$("[data-price]").forEach(function(e){var p=e.closest("[data-metal]");e.textContent="≈ "+inr(RG.rates[p.dataset.metal]*p.dataset.g)});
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
