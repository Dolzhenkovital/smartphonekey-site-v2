"""Rebuild the eight HTML documents from the launch copy. Python 3, no dependencies."""
from pathlib import Path
from hashlib import sha256
import re
from html import escape

root = Path(__file__).parent
out = root / 'preview'
def asset(name):
    version = sha256((out/name).read_bytes()).hexdigest()[:10]
    return f'{name}?v={version}'
raw = (root/'content.md').read_text(encoding='utf-8')
pages = {}
slugs = ['index','access-control','smart-spaces','business-solutions','gyms','salons','hotels','partners']
for slug, part in zip(slugs, re.split(r'^## ',raw,flags=re.M)[1:], strict=True):
    title,*parts = part.strip().removesuffix('---').strip().split('### ')
    sections=[]
    for part in parts:
        heading,body=part.strip().split('\n',1)
        sections.append((heading,body.strip()))
    pages[slug]=(title.strip(),sections)
names=['Home','Access Control','Smart Spaces','Business Solutions','Gyms','Salons & Spas','Hotels','For Partners']
label=dict(zip(slugs,names))
photos=dict(zip(slugs,['reader','tap','lobby','hotel','gym','salon','hotel','kit']))
alt={'reader':'Black SmartphoneKey reader on a sunlit wall','tap':'Using a phone at a SmartphoneKey reader','kit':'A SmartphoneKey reader in hand','hotel':'Guest walking to a hotel room','lobby':'Illuminated residential lobby at dusk','gym':'Sunlit fitness studio','salon':'Chair in a private salon'}
contact='https://www.smartphonekey.com/contact'
paths={
 'chat':'M20 11a8 8 0 0 1-8 8H5l1-3a8 8 0 1 1 14-5Z M9 10h6m-6 3h4',
 'wallet':'M4 7V5a2 2 0 0 1 2-2h12v4M4 7h15a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V6m18 6h-5a2 2 0 0 0 0 4h5',
 'watch':'M8 5l1-4h6l1 4m0 14-1 4H9l-1-4M9 5h6q4 0 4 4v6q0 4-4 4H9q-4 0-4-4V9q0-4 4-4Zm3 3v4l3 1m6-4v3',
 'card':'M5 5h14q3 0 3 3v8q0 3-3 3H5q-3 0-3-3V8q0-3 3-3ZM2 10h20M6 15h4',
 'scroll':'M12 2v19m-7-7 7 7 7-7',
 'close':'M5 5l14 14M5 19 19 5',
 'plus':'M5 12h14M12 5v14',
 'hotel':'M2 18V8m0 7h20v3M3 11h6v4m0 0V8h9q4 0 4 4v3M2 18v2m20-2v2',
 'gym':'M3 9v6m3-9v12m12-12v12m3-9v6M6 12h12',
 'salon':'M12 21Q2 20 2 10q10 1 10 11Zm0 0q10-1 10-11-10 1-10 11ZM8 10q1-5 4-8 3 3 4 8',
 'scan':'M3 8V3h5m8 0h5v5M3 16v5h5m8 0h5v-5M2 12h20',
 'offline':'M3 3l18 18M2 8q2-2 4-2m4-1q7-1 12 3M5 12q2-2 5-2m5 0q2 0 4 2M8 16q4-3 8 0m-4 3v1',
 'arrow':'M5 19 19 5M5 5h14v14',
}
def icon(key):
    return f'<svg aria-hidden="true" class="icon" viewBox="0 0 24 24"><path d="{paths[key]}"/></svg>'
def pic(id,hero=False):
    url=asset('media/'+id+'.webp')
    return f'<img src="{url}" alt="{alt[id]}" loading="{"eager" if hero else "lazy"}">'

def reader(angle=False):
    url=asset('media/angle.webp' if angle else 'media/reader.webp')
    return f'<img src="{url}" alt="{alt["reader"]}"><img class="key-light" src="{url}" alt="" aria-hidden="true">'
def link(key,txt=None):
    active=' aria-current="page"' if key==slug else ''
    return f'<a href="{key}.html"{active}>{escape(txt or label[key])}</a>'
def button(txt,url=contact):
    return f'<a class="cta" href="{url}">{escape(txt)}</a>'
def format_text(s):
    s=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',escape(s))
    return re.sub(r'\[(.*?)\]\((.*?)\)',r'<a class="cta" href="\2">\1</a>',s)
def blocks(s):
    result=''
    for p in s.split('\n\n'):
        if p.startswith('|'):
            rows=[x.strip('|').split('|') for x in p.splitlines()]
            result+='<table>'+''.join('<tr>'+''.join(f'<{tag}>{escape(c.strip())}</{tag}>' for c in r)+'</tr>' for i,r in enumerate(rows) if i!=1 for tag in ['th' if i==0 else 'td'])+'</table>'
        elif p.startswith('- '):
            result+='<ul>'+''.join('<li>'+format_text(x[2:])+'</li>' for x in p.splitlines())+'</ul>'
        elif p.startswith('**') and p.count('**')==2:
            h,t=p[2:].split('**')
            result+=f'<details><summary>{escape(h.rstrip("."))}{icon("plus")}</summary><p>{format_text(t.strip())}</p></details>'
        else:
            result+='<p>'+format_text(p)+'</p>'
    return result
def brand():
    return '<a class="brand" href="index.html" aria-label="SmartphoneKey home"><img src="media/logo.svg" alt="SmartphoneKey"></a>'
def header():
    return f'''<header>{brand()}<nav aria-label="Main" id="menu">
    {link('access-control')}{link('smart-spaces')}
    <div class="dropdown"><div>{link('business-solutions')}<button aria-expanded="false" aria-controls="industries" aria-label="Show business solutions">{icon("plus")}</button></div>
    <div id="industries">{link('hotels')}{link('gyms')}{link('salons')}</div></div>
    {link('partners')}</nav>
    <a class="contact" href="{contact}">Talk to us<span>{icon('chat')}</span></a>
    <button class="burger" aria-expanded="false" aria-controls="menu" aria-label="Toggle menu"><i></i><i></i></button></header>'''
def footer():
    return f'''<footer><div>{brand()}<a href="{contact}">Contact us</a></div>
    <div>{link('access-control')}{link('smart-spaces')}{link('partners')}</div>
    <div>{link('business-solutions')}{link('hotels')}{link('gyms')}{link('salons')}</div>
    <div><a href="https://www.smartphonekey.com/privacy-policy">Privacy policy</a>
    <a href="https://www.smartphonekey.com/terms-of-service">Terms of service</a><small>© 2026 SmartphoneKey</small></div></footer>'''
def sectors(lines):
    result='<div class="sectors">'
    for k,line in zip(['hotels','gyms','salons'],lines,strict=True):
        h,t=line[2:].split('**')
        result+=f'''<a class="sector" href="{k}.html"><figure>{pic(photos[k])}</figure>
        <h3>{escape(h.rstrip("."))}</h3><p>{escape(t.strip())}</p><span>Explore {label[k]}</span></a>'''
    return result+'</div>'
def film():
    return '''<button class="play"><span><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M5 2L18 10 5 18Z" fill="currentColor"/></svg></span>Watch film</button>'''
def word():
    return '''<svg class="word" viewBox="0 0 1400 190" aria-hidden="true"><text x="-7" y="143" font-size="186" letter-spacing="-12" font-weight="550" fill="currentColor" textLength="1402" lengthAdjust="spacingAndGlyphs">SmartphoneKey</text></svg>'''
def steps(labels):
    return '<div class="steps" role="group" aria-label="Choose a scene">'+''.join(
        f'<button type="button" aria-pressed="{str(i==1).lower()}"><small>0{i}</small>{escape(text)}</button>'
        for i,text in enumerate(labels,1))+'</div>'

def journeys(title,examples,industry):
    labels=[]
    frames=''
    for key,example,line in zip(['hotels','gyms','salons'],examples,industry.split('\n\n'),strict=True):
        heading,copy=line[2:].split('**')
        labels.append(label[key])
        frames+=f'''<article class="frame">
        <div class="backdrop"><div class="panorama {photos[key]}">{pic(photos[key])}<i></i></div></div>
        <h3>{escape(example)}</h3><div class="note">{icon(photos[key])}
        <p>{escape(copy.strip())}</p>
        <a href="{key}.html">Explore {escape(heading.rstrip("."))}{icon('arrow')}</a></div></article>'''
    return f'''<section class="sequence journeys" id="intro"><div class="stage">
    <h2>{escape(title)}</h2><button class="motion" aria-label="Pause background motion" hidden></button>
    {frames}{steps(labels)}</div></section>'''

def reader_tour():
    items=[
        ('wallet','Wallet keys','Tap to enter','Add a key to Apple Wallet or Google Wallet. Hold your phone or Apple Watch near the reader to open the door.'),
        ('scan','Intercom','Scan to call','A visitor scans the QR code to start a video call. Answer on your phone and let them in from anywhere.'),
        ('offline','Offline access','Internet down?','As long as the reader has power, stored keys still work. Changes sync when the connection returns.')]
    panels=''.join(f'''<article class="frame"><div class="note">{icon(symbol)}
        <h3>{heading}</h3><p>{body}</p></div></article>''' for symbol,_,heading,body in items)
    return f'''<section class="sequence tour" id="reader"><div class="stage">
    <h2>The reader</h2>
    <div class="macro" aria-hidden="true">{reader(True)}</div>
    <div class="incoming" aria-hidden="true">
    <small>Video intercom</small><strong>Front entrance</strong>
    <div><span>{icon("close")}</span><span><svg class="icon" viewBox="0 0 24 24"><path d="M4 12l5 5L20 6"/></svg></span></div></div>
    <div class="pointer" aria-hidden="true"><i></i></div>
    {panels}
    <a class="learn" href="access-control.html">Explore access control{icon("arrow")}</a>
    {steps([item[1] for item in items])}</div></section>'''

def home():
    (title,intro),(title2,industry),(title3,space)=sections
    lead,desc,cta=intro.split('\n\n')
    examples=re.split(r'(?<=\.) ',lead)
    story,partner,partnercta=space.split('\n\n')
    return f'''<section class="hero">
    <div class="scene"><div class="shade"></div>
    {word()}
    <div class="device">{reader()}</div></div>
    <div class="headline"><h1>{title.replace(". ",".<br>")}</h1>{film()}</div>
    <div class="rail"><a href="#intro">{icon("scroll")}Scroll to explore</a>
    <div><span>{icon('wallet')}Wallet keys</span><span>{icon('watch')}Apple Watch</span><span>{icon('card')}NFC cards</span></div></div></section>
    {journeys(title2,examples[:-1],industry)}
    <section class="intro pad"><div class="eyebrow">SmartphoneKey</div>
    <div><h2>{escape(examples[-1])}</h2><p>{desc}</p>{format_text(cta)}</div></section>
    {reader_tour()}
    <section class="arrival"><div class="entrance"><figure>{pic('lobby')}</figure>
    <h2>{title3}</h2><div><p>{story}</p>
    <div class="links">{link('access-control')}{link('smart-spaces')}</div></div></div></section>
    <section class="pad partner"><div class="eyebrow">{link("partners")}</div><div><h2>{partner.split("**")[-1].strip()}</h2>{format_text(partnercta)}</div></section>'''
def demo(key):
    options={
    'gyms':('Membership access',['Gym only','Add swimming'],['Gym entrance','Gym entrance + pool']),
    'hotels':('Room key expires',['Standard checkout','Late checkout'],['11:00 a.m.','1:00 p.m.']),
    'salons':('Appointment key',['Tuesday','Move to Friday','Cancel'],['Tuesday · 1 p.m.','Friday · 1 p.m.','Access revoked']),
    'smart-spaces':('Lobby lighting',['Afternoon','Sunset','Late night'],['Daylight','Lights on','Lights at 25%'])}
    if key not in options:return ''
    title,buttons,results=options[key]
    return f'''<aside class="demo"><div><small>Interactive example</small><h2>{title}</h2></div>
    <div><output aria-live="polite">{results[0]}</output><div class="switch">'''+''.join(f'<button aria-pressed="{str(i==0).lower()}" data-result="{results[i]}">{b}</button>' for i,b in enumerate(buttons))+'</div></div></aside>'
def inner():
    h,body=sections[0]
    extra=''
    if slug=='business-solutions':
        body,*rows=body.split('\n\n')
        extra='<div class="pad business">'+sectors(rows)+'</div>'
    result=f'''<section class="split opening"><div><div class="eyebrow">{escape(title)}</div>
    <h1>{escape(h)}</h1>{blocks(body)}{film() if slug=="access-control" else ""}</div>
    <figure>{pic(photos[slug],True)}</figure></section>{extra}{demo(slug)}'''
    for i,(h,body) in enumerate(sections[1:]):
        result+=f'<section class="article pad"><h2>{escape(h)}</h2><div>{blocks(body)}</div></section>'
    return result
for slug,(title,sections) in pages.items():
    ishome=slug=='index'
    name='SmartphoneKey | Smart access control and building automation' if ishome else escape(title)+' | SmartphoneKey'
    desc=escape(sections[0][1].split('\n\n')[0])
    doc=f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{name}</title><meta name="description" content="{desc}"><link rel="icon" href="media/favicon.png">
<link rel="preload" href="media/manrope-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{asset('media/'+photos[slug]+'.webp')}" as="image">
<link rel="stylesheet" href="{asset('style.css')}"><script src="{asset('site.js')}" defer></script></head>
<body class="{'home' if ishome else 'inside'}"><a class="skip" href="#main">Skip to content</a>
{header()}<main id="main">{home() if ishome else inner()}</main>{footer()}
<dialog aria-label="SmartphoneKey film"><button aria-label="Close film">{icon('close')}</button>
<video controls playsinline preload="none" poster="media/tap.webp" src="media/film.mp4"></video></dialog>
</body></html>'''
    (out/(slug+'.html')).write_text(doc,encoding='utf-8')
