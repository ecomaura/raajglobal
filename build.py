# Static site generator: python3 build.py  (bump V to bust caches)
import os
V="1.0.0"
IC={
"shield":'<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>',
"layers":'<path d="m12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83Z"/><path d="m22 17.65-9.17 4.16a2 2 0 0 1-1.66 0L2 17.65"/><path d="m22 12.65-9.17 4.16a2 2 0 0 1-1.66 0L2 12.65"/>',
"truck":'<path d="M14 18V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v11a1 1 0 0 0 1 1h2"/><path d="M15 18H9"/><path d="M19 18h2a1 1 0 0 0 1-1v-3.65a1 1 0 0 0-.22-.624l-3.48-4.35A1 1 0 0 0 17.52 8H14"/><circle cx="17" cy="18" r="2"/><circle cx="7" cy="18" r="2"/>',
"users":'<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
"award":'<circle cx="12" cy="8" r="6"/><path d="M15.477 12.89 17 22l-5-3-5 3 1.523-9.11"/>',
"gift":'<rect x="3" y="8" width="18" height="4" rx="1"/><path d="M12 8v13"/><path d="M19 12v7a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2v-7"/><path d="M7.5 8a2.5 2.5 0 0 1 0-5A4.8 8 0 0 1 12 8a4.8 8 0 0 1 4.5-5 2.5 2.5 0 0 1 0 5"/>',
"sprout":'<path d="M7 20h10"/><path d="M10 20c5.5-2.5.8-6.4 3-10"/><path d="M9.5 9.4c1.1.8 1.8 2.2 2.3 3.7-2 .4-3.5.4-4.8-.3-1.2-.6-2.3-1.9-3-4.2 2.8-.5 4.4 0 5.5.8z"/><path d="M14.1 6a7 7 0 0 0-1.1 4c1.9-.1 3.3-.6 4.3-1.4 1-1 1.6-2.3 1.7-4.6-2.7.1-4 1-4.9 2z"/>',
"arrow":'<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
"send":'<path d="M14.536 21.686a.5.5 0 0 0 .937-.024l6.5-19a.496.496 0 0 0-.635-.635l-19 6.5a.5.5 0 0 0-.024.937l7.93 3.18a2 2 0 0 1 1.112 1.11z"/><path d="m21.854 2.147-10.94 10.939"/>',
"phone":'<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.127.96.361 1.903.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.907.339 1.85.573 2.81.7A2 2 0 0 1 22 16.92z"/>',
"mail":'<rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>',
"pin":'<path d="M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/>',
"menu":'<path d="M4 6h16M4 12h16M4 18h16"/>',"x":'<path d="M18 6 6 18M6 6l12 12"/>',
"check":'<path d="M20 6 9 17l-5-5"/>',"clock":'<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
"lock":'<rect width="18" height="11" x="3" y="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
"down":'<path d="m6 9 6 6 6-6"/>',
"heart":'<path d="M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z"/>',
}
# Official WhatsApp glyph (Simple Icons, CC0)
WA='<path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/>'
SPRITE='<svg width="0" height="0" style="position:absolute" aria-hidden="true">'+''.join(f'<symbol id="i-{k}" viewBox="0 0 24 24">{v}</symbol>' for k,v in IC.items())+f'<symbol id="i-wa" viewBox="0 0 24 24">{WA}</symbol></svg>'
def ic(n,c=""): return f'<svg class="ic {c}" aria-hidden="true"><use href="#i-{n}"/></svg>'
def wai(c=""): return f'<svg class="ic ic-fill {c}" aria-hidden="true"><use href="#i-wa"/></svg>'

# placeholder images
def ph(name,label,c1,c2):
    open(f"assets/img/{name}.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 600"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="800" height="600" fill="url(#g)"/><g fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" transform="translate(360 220)"><rect width="80" height="80" rx="10"/><circle cx="28" cy="28" r="8"/><path d="m80 56-14-14a10 10 0 0 0-14 0L20 74"/></g><text x="400" y="380" text-anchor="middle" font-family="Georgia,serif" font-size="30" fill="#fff" fill-opacity=".8">{label}</text></svg>')
ph("hero-bg","","#2A1A0D","#6B4A22")
ph("ph-gold","Image placeholder — gold","#C99A45","#7A5518")
ph("ph-silver","Image placeholder — silver","#B9BDC2","#6C7178")
ph("ph-family","Image placeholder — family","#B89B72","#5E4325")
ph("ph-gift","Image placeholder — gifting","#C9A66B","#6D4B22")
ph("ph-store","Image placeholder — our office","#A88B5E","#4E3820")
open("assets/img/logo.svg","w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#E2BE72"/><stop offset="1" stop-color="#9A6D22"/></linearGradient></defs><circle cx="24" cy="24" r="21" fill="none" stroke="url(#g)" stroke-width="3"/><path d="M17 35V13h9a6 6 0 0 1 0 12h-9m8 0 8 10" fill="none" stroke="url(#g)" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg>')
def img(n,alt,w=800,h=600): return f'<img src="assets/img/{n}.svg?v={V}" alt="{alt}" width="{w}" height="{h}" loading="lazy" decoding="async">'

NAV=[("index","Home"),("gold","Gold"),("silver","Silver"),("gifting","Gifting"),("families","For Families"),("about","About Us"),("contact","Contact")]
GEN="Hello RaajGlobal, I would like to inquire about gold and silver bars."
def logo(): return f'<a class="logo" href="index.html" aria-label="RaajGlobal home"><img src="assets/img/logo.svg?v={V}" alt="" width="40" height="40"><span>RaajGlobal</span></a>'
def head(active):
    links=''.join(f'<a class="l{" on" if k==active else ""}" href="{k}.html"{" aria-current=\"page\"" if k==active else ""}>{t}</a>' for k,t in NAV)
    return f'''<header class="hdr"><div class="wrap">{logo()}<nav class="nav" id="nav" aria-label="Main">{links}<a class="btn btn-sm" data-wa="{GEN}" href="#">{wai()}Inquire Now</a></nav><button class="burger" aria-expanded="false" aria-controls="nav" aria-label="Menu">{ic("menu","m")}{ic("x","x")}</button></div></header>'''
def foot():
    lk=''.join(f'<li><a href="{k}.html">{t}</a></li>' for k,t in NAV)
    return f'''<footer class="ftr"><div class="wrap"><div class="cols"><div>{logo()}<p>Gold and silver coin bars for families, gifting and long-term savings. Clear purity on every bar.</p></div>
<div><h4>Explore</h4><ul>{lk}</ul></div>
<div><h4>Contact</h4><ul><li><a href="tel:+919999999999">+91 99999 99999</a></li><li><a href="mailto:hello@raajglobal.com">hello@raajglobal.com</a></li><li>Jaipur, Rajasthan, India</li><li><a data-wa="{GEN}" href="#">Chat on WhatsApp</a></li></ul></div></div>
<div class="bot"><span>© 2026 RaajGlobal. All rights reserved.</span><span>Rates are indicative and subject to change.</span></div></div></footer>
<a class="wa-fab" data-wa="{GEN}" href="#" aria-label="Chat on WhatsApp">{wai()}</a>'''
def page(f,title,desc,body,active=""):
    html=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title><meta name="description" content="{desc}"><meta name="theme-color" content="#1E140C">
<link rel="icon" href="assets/img/logo.svg?v={V}" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600;700&family=Manrope:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="assets/css/style.css?v={V}">
<style>:root{{--hero:url("assets/img/hero-bg.svg?v={V}")}}</style></head>
<body><a class="skip" href="#main">Skip to content</a>{SPRITE}{head(active)}<main id="main">{body}</main>{foot()}
<script src="assets/js/config.js?v={V}"></script><script src="assets/js/main.js?v={V}" defer></script></body></html>'''
    open(f+".html","w").write(html)

# ---------- components
def hero_home():
    t=[("shield","Assured<br>Purity"),("layers","All Weights<br>in Stock"),("truck","Secure &amp;<br>Discreet Delivery"),("users","For Families,<br>Gifting &amp; Savings")]
    tr=''.join(f'<li>{ic(i)}<span>{x}</span></li>' for i,x in t)
    return f'''<section class="hero hero-home"><div class="hero-bg" role="img" aria-label="Gold and silver bars on stone (background image placeholder)"></div><div class="wrap hero-in">
<span class="eyebrow rv">Gold &amp; Silver Bars</span><h1 class="rv" style="--d:.08s">A Trusted Source for Gold &amp; Silver Investments</h1>
<p class="lead rv" style="--d:.16s">RaajGlobal supplies gold and silver coin bars for families, gifting and long-term savings. We keep every weight in stock so you can buy exactly what you need, with clear purity marked on every bar.</p>
<ul class="trust rv" style="--d:.24s">{tr}</ul><div class="rv" style="--d:.32s"><a class="btn" href="#quote">Inquire Now {ic("arrow")}</a></div></div></section>'''
def hero_page(crumb,h,p):
    return f'''<section class="hero page-hero"><div class="hero-bg" role="img" aria-label="Background image placeholder"></div><div class="wrap"><div class="crumbs rv"><a href="index.html">Home</a> / {crumb}</div><h1 class="rv" style="--d:.08s">{h}</h1><p class="lead rv" style="--d:.16s">{p}</p></div></section>'''
def sec_head(h,p="",c=False): return f'<div class="sec-head rv{" center" if c else ""}"><h2>{h}</h2>{"<p class=lead>"+p+"</p>" if p else ""}</div>'
def form(metal=True,msg=False,idp="f"):
    m='<label>Metal<select name="metal" required><option value="">Select metal</option><option>Gold (24K)</option><option>Silver (99.9)</option><option>Both gold and silver</option></select></label>' if metal else ''
    ms='<label>Message (optional)<textarea name="message" rows="3" placeholder="Tell us what you are looking for"></textarea></label>' if msg else ''
    return f'''<form class="form" data-quote><label>Your name<input name="name" type="text" autocomplete="name" required placeholder="Your name"></label>
<label>Mobile number<input name="mobile" type="tel" inputmode="tel" autocomplete="tel" required pattern="[0-9+\\s\\-]{{10,15}}" placeholder="Mobile number"></label>{m}
<label>Weight / quantity<input name="weight" type="text" placeholder="e.g. 10g, 50g, 100g"></label>{ms}
<button class="btn btn-wa btn-block" type="submit">{wai()}<span data-t="Send inquiry on WhatsApp">Send inquiry on WhatsApp</span></button><p class="note">Your inquiry opens in WhatsApp so our team can reply with price and availability.</p></form>'''
def rates():
    return f'''<div class="panel rv"><h2 style="font-size:clamp(1.7rem,3.4vw,2.2rem)">Live Indicative Rates</h2><p class="lead" style="margin:0">Our updated gold and silver rates for today.</p>
<div class="rates"><div class="rate">{'<span class="chip">'+ic("award")+'</span>'}<div><small>Gold (24K)</small><b>₹ <span style="font:inherit;color:inherit" data-rate="gold"></span> <span>/ gram</span></b></div></div>
<div class="rate s"><span class="chip">{ic("layers")}</span><div><small>Silver (99.9)</small><b>₹ <span style="font:inherit;color:inherit" data-rate="silver"></span> <span>/ gram</span></b></div></div></div>
<p class="upd"><i class="live"></i>Last updated: <span data-updated></span>. Final price confirmed on WhatsApp.</p></div>'''
def quote():
    return f'<div class="panel rv" style="--d:.1s" id="quote"><h2 style="font-size:clamp(1.7rem,3.4vw,2.2rem)">Get a Quote</h2><p class="lead">Tell us your requirement and our team will share the best price and availability.</p>{form()}</div>'
def why():
    it=[("award","Guaranteed Purity","Clearly marked on every bar."),("layers","Wide Range of Weights","From small gifts to larger investments."),("gift","Ideal for Gifting","A meaningful, timeless gift for any occasion."),("sprout","Long-Term Value","A trusted choice for family wealth and savings.")]
    return f'<section><div class="wrap">{sec_head("Why Choose RaajGlobal")}<div class="grid g4">'+''.join(f'<div class="feat rv" style="--d:{i*.08}s">{ic(a,"big")}<h3>{b}</h3><p>{c}</p></div>' for i,(a,b,c) in enumerate(it))+'</div></div></section>'
def wcard(m,g):
    s=' s' if m=='silver' else ''
    lab=f'{g} g' if g<1000 else '1 kg'
    return f'<div class="w{s}" data-metal="{m}" data-g="{g}"><div class="bar">{lab}</div><b>{"Gold" if m=="gold" else "Silver"} {lab}</b><small data-price></small><a class="btn btn-sm" data-wa-metal href="#">{wai()}Inquire</a></div>'
GW=[1,2,5,10,20,50,100]; SW=[10,20,50,100,250,500,1000]
def wgrid(m,id="",hid=False): return f'<div class="wgrid" id="{id}"{" hidden" if hid else ""}>'+''.join(wcard(m,g) for g in (GW if m=="gold" else SW))+'</div>'
def weights_tabs():
    return f'''<section class="alt"><div class="wrap">{sec_head("Every weight, in stock","Pick a weight to see an approximate price and inquire on WhatsApp. Final price is confirmed by our team.")}
<div class="tabs rv" role="tablist"><button role="tab" aria-selected="true" data-p="pg">Gold 24K</button><button role="tab" aria-selected="false" data-p="ps">Silver 99.9</button></div><div class="rv">{wgrid("gold","pg")}{wgrid("silver","ps",True)}</div></div></section>'''
def faq(items):
    return '<div class="faq">'+''.join(f'<details class="rv"><summary>{q}{ic("down")}</summary><div>{a}</div></details>' for q,a in items)+'</div>'
FAQ=[("Is the purity marked on every bar?","Yes. Purity is clearly marked on each bar, for example 999.9 on fine gold, so you can check it yourself."),
("Which weights do you keep in stock?","Gold from 1 g to 100 g and silver from 10 g to 1 kg. Ask us on WhatsApp if you need a weight that is not listed."),
("Are the rates on the website final?","No. They are indicative and change through the day. Our team confirms the final price and availability when you inquire."),
("How is my order delivered?","We deliver securely and discreetly. Our team shares the delivery details when you confirm your order."),
("Can I buy a small amount to start with?","Yes. Many families begin with a small bar and add to it over time.")]
def cta(h="Ready to buy exactly what you need?"):
    return f'<section class="dark cta"><div class="wrap"><h2 class="rv">{h}</h2><p class="lead rv">Message our team with the weight you want. We will reply with the price and availability.</p><div class="row rv"><a class="btn btn-wa" data-wa="{GEN}" href="#">{wai()}Chat on WhatsApp</a><a class="btn btn-ghost" href="contact.html">Contact us</a></div></div></section>'
def steps():
    s=[("Tell us what you need","Share the metal and the weight you want."),("Get your quote","We reply with the price and availability."),("Confirm your order","Check the details and confirm with our team."),("Receive securely","Your bars arrive with purity clearly marked.")]
    return f'<section><div class="wrap">{sec_head("How buying works")}<ol class="steps">'+''.join(f'<li class="rv" style="--d:{i*.08}s"><h3>{a}</h3><p>{b}</p></li>' for i,(a,b) in enumerate(s))+'</ol></div></section>'
def cards(items):
    return '<div class="grid g3">'+''.join(f'<div class="card rv" style="--d:{i%3*.08}s">{ic(a,"big")}<h3>{b}</h3><p>{c}</p></div>' for i,(a,b,c) in enumerate(items))+'</div>'
def splitblock(h,p,lst,image,alt,rev=False,btn=True):
    t=''.join(f'<li>{ic("check")}<span>{x}</span></li>' for x in lst)
    b=f'<a class="btn" data-wa="{GEN}" href="#">{wai()}Inquire on WhatsApp</a>' if btn else ''
    return f'<section><div class="wrap split"><div class="rv" style="{"order:2" if rev else ""}"><h2>{h}</h2><p class="lead">{p}</p><ul class="ticks">{t}</ul>{b}</div><div class="media rv" style="--d:.1s">{img(image,alt)}</div></div></section>'

# ---------- pages
page("index","RaajGlobal — Gold &amp; Silver Bars for Families, Gifting &amp; Savings","Buy gold and silver coin bars in every weight with clear purity marked on every bar. Get an indicative rate and a quote on WhatsApp.",
hero_home()+f'<section><div class="wrap rq">{rates()}{quote()}</div></section>'+why()+weights_tabs()+
f'''<section><div class="wrap">{sec_head("Bars for every reason","Whether you are saving, gifting or planning for the family, there is a bar for it.")}'''+cards([("sprout","Long-term savings","Build family wealth steadily with bars you can hold."),("gift","Gifting","Weddings, festivals and birthdays: a gift that lasts."),("users","For families","Start small, add over time, and keep it simple.")])+'</div></section>'+
splitblock("Purity you can read","Every gold and silver bar we supply carries its purity mark, so you know exactly what you are buying.",["Gold 24K marked 999.9","Silver marked 999.0 and above","Bars in a range of weights","Honest, confirmed pricing on WhatsApp"],"ph-gold","Gold bar placeholder")+
steps()+f'<section class="alt"><div class="wrap">{sec_head("Common questions","",True)}{faq(FAQ)}</div></section>'+cta(),"index")

mk=lambda m:("gold" if m=="gold" else "silver")
page("gold","Gold Bars 24K — RaajGlobal","24K gold coin bars from 1 g to 100 g, with purity clearly marked on every bar.",
hero_page("Gold","Gold bars, 24K purity","Fine gold bars from 1 g to 100 g, each with its purity marked clearly.")+
f'<section><div class="wrap rq">{rates()}{quote()}</div></section>'+
f'<section class="alt"><div class="wrap">{sec_head("Gold bar weights")}<div class="rv">{wgrid("gold")}</div></div></section>'+
splitblock("Why buy gold bars","Gold has been a store of value for families for generations. Bars make it simple to hold.",["24K fine gold marked 999.9","Small weights for gifts, larger for savings","Secure and discreet delivery","Price confirmed before you commit"],"ph-gold","Gold bar placeholder")+
f'<section class="alt"><div class="wrap">{sec_head("Gold FAQs","",True)}{faq(FAQ[:3])}</div></section>'+cta(),"gold")
page("silver","Silver Bars 99.9 — RaajGlobal","Fine silver bars from 10 g to 1 kg with purity clearly marked on every bar.",
hero_page("Silver","Silver bars, clearly marked","Fine silver bars from 10 g to 1 kg for gifting and savings.")+
f'<section><div class="wrap rq">{rates()}{quote()}</div></section>'+
f'<section class="alt"><div class="wrap">{sec_head("Silver bar weights")}<div class="rv">{wgrid("silver")}</div></div></section>'+
splitblock("Why buy silver bars","Silver is an accessible way to start saving, and a gift that feels substantial.",["Fine silver marked 999.0 and above","Weights from 10 g to 1 kg","Great for festival and wedding gifting","Price confirmed before you commit"],"ph-silver","Silver bar placeholder",True)+
f'<section class="alt"><div class="wrap">{sec_head("Silver FAQs","",True)}{faq(FAQ[:3])}</div></section>'+cta(),"silver")
page("gifting","Gold &amp; Silver Gifting — RaajGlobal","Gift gold and silver bars for weddings, festivals, birthdays and new arrivals.",
hero_page("Gifting","A gift that lasts","Gold and silver bars for the moments your family remembers.")+
f'<section><div class="wrap">{sec_head("Gifts for every occasion")}'+cards([("heart","Weddings","A bar in a weight that suits the occasion."),("gift","Festivals","Dhanteras, Akshaya Tritiya, Diwali and more."),("sprout","New arrivals","Start a child’s savings with a first small bar."),("award","Milestones","Birthdays, graduations and anniversaries."),("users","Corporate","Thoughtful recognition for teams and partners."),("shield","Return gifts","Small silver bars for guests.")])+'</div></section>'+
f'<section class="alt"><div class="wrap">{sec_head("Popular gifting weights","Not sure what to pick? Tell us your budget and we will suggest a weight.")}<div class="rv">{wgrid("gold")}</div></div></section>'+
splitblock("Made simple","Tell us the occasion and budget. We handle the rest, with secure and discreet delivery.",["Share the occasion and budget","We recommend a suitable weight","Purity marked on every bar"],"ph-gift","Gift placeholder")+cta("Planning a gift?"),"gifting")
page("families","Gold &amp; Silver for Families — RaajGlobal","Build family savings with gold and silver bars. Start small and add over time.",
hero_page("For Families","Savings for the whole family","Start small, add over time, and pass it on.")+
f'<section><div class="wrap">{sec_head("A simple way to save")}'+cards([("sprout","Start small","Begin with a 1 g or 5 g gold bar, or 10 g silver."),("layers","Add over time","Buy in different weights whenever it suits you."),("lock","Keep it safe","Bars are easy to store and carry clear purity marks."),("users","Pass it on","A tangible asset for the next generation.")])+'</div></section>'+
splitblock("Guidance in plain language","Our team explains the options without jargon so you can choose with confidence.",["Honest, confirmed pricing","Every weight in stock","Friendly help on WhatsApp"],"ph-family","Family placeholder",True)+steps()+
f'<section class="alt"><div class="wrap">{sec_head("Family questions","",True)}{faq(FAQ[3:]+FAQ[:2])}</div></section>'+cta(),"families")
page("about","About RaajGlobal","RaajGlobal supplies gold and silver bars for families, gifting and long-term savings.",
hero_page("About Us","About RaajGlobal","We supply gold and silver bars for families, gifting and long-term savings.")+
splitblock("What we do","RaajGlobal keeps every weight in stock so you can buy exactly what you need, with clear purity marked on every bar. Replace this text with your own story.",["Gold and silver coin bars","Every weight in stock","Clear purity on every bar"],"ph-store","Office placeholder",False,False)+
f'<section class="alt"><div class="wrap">{sec_head("What we stand for")}'+cards([("shield","Honest purity","What the bar says is what you get."),("heart","Family first","We keep advice simple and respectful."),("lock","Discreet service","Your purchase stays private.")])+'</div></section>'+cta("Talk to our team"),"about")
page("contact","Contact RaajGlobal","Message RaajGlobal on WhatsApp or send an inquiry for gold and silver bars.",
hero_page("Contact","Get in touch","Message us on WhatsApp for the quickest reply.")+
f'''<section><div class="wrap rq"><div class="panel rv"><h2 style="font-size:clamp(1.7rem,3.4vw,2.2rem)">Send an inquiry</h2>{form(True,True)}</div>
<div class="rv" style="--d:.1s;display:grid;gap:22px"><div class="info">{wai()}<div><b>WhatsApp</b><a data-wa="{GEN}" href="#">Start a chat</a></div></div>
<div class="info">{ic("phone")}<div><b>Phone</b><a href="tel:+919999999999">+91 99999 99999</a></div></div>
<div class="info">{ic("mail")}<div><b>Email</b><a href="mailto:hello@raajglobal.com">hello@raajglobal.com</a></div></div>
<div class="info">{ic("pin")}<div><b>Address</b><span>Your address here, Jaipur, Rajasthan</span></div></div>
<div class="info">{ic("clock")}<div><b>Hours</b><span>Mon–Sat, 10:00 AM – 7:00 PM</span></div></div>
<div class="media wide">{img("ph-store","Map placeholder")}</div></div></div></section>''',"contact")
print("built")
