"""Rebuild the HTML documents from the launch copy. Python 3, no dependencies."""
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
slugs = ['index','access-control','smart-spaces','business-solutions','gyms','salons','hotels','partners','team','contact']
for slug, part in zip(slugs, re.split(r'^## ',raw,flags=re.M)[1:], strict=True):
    title,*parts = part.strip().removesuffix('---').strip().split('### ')
    sections=[]
    for part in parts:
        heading,body=part.strip().split('\n',1)
        sections.append((heading,body.strip()))
    pages[slug]=(title.strip(),sections)
label={slug: title for slug,(title,_) in pages.items()}
label.update(gyms='Gyms',hotels='Hotels',certifications='Certifications')
articles={}
for file in sorted((root/'articles').glob('*.html')):
    meta,article=file.read_text(encoding='utf-8').strip().split('\n\n',1)
    articles[file.stem]=(meta,article)
    pages[file.stem]=(file.stem,[])
photos={'index':'reader','access-control':'reader','smart-spaces':'residence',
        'business-solutions':'hotel','gyms':'gym','salons':'salon','hotels':'hotel','partners':'kit','contact':'lobby'}
alt={'reader':'Black SmartphoneKey reader on a sunlit wall','kit':'SmartphoneKey reader retail box with turquoise printing and a Scan to call illustration','hotel':'Guest walking to a hotel room','lobby':'Illuminated residential lobby at dusk','gym':'Sunlit fitness studio','salon':'Chair in a private salon',
     'residence':'Living room overlooking the Toronto skyline','night':'Living room with the lights off',
     'garage':'A car with plate SPK 204 at a garage entrance','visitor':'Visitor at the front entrance',
     'daylight':'Afternoon sunlight in the lobby','dusk':'The lobby after sunset'}
contact='contact.html'
paths={
 'chat':'M20 11a8 8 0 0 1-8 8H5l1-3a8 8 0 1 1 14-5Z M9 10h6m-6 3h4',
 'wallet':'M4 7V5a2 2 0 0 1 2-2h12v4M4 7h15a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V6m18 6h-5a2 2 0 0 0 0 4h5',
 'watch':'M8 5l1-4h6l1 4m0 14-1 4H9l-1-4M9 5h6q4 0 4 4v6q0 4-4 4H9q-4 0-4-4V9q0-4 4-4Zm3 3v4l3 1m6-4v3',
 'card':'M5 5h14q3 0 3 3v8q0 3-3 3H5q-3 0-3-3V8q0-3 3-3ZM2 10h20M6 15h4',
 'scroll':'M12 2v19m-7-7 7 7 7-7',
 'close':'M5 5l14 14M5 19 19 5',
 'plus':'M5 12h14M12 5v14',
 'grid':'M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z',
 'list':'M3 5h2m4 0h12M3 12h2m4 0h12M3 19h2m4 0h12',
 'prev':'M20 12H4m7-7-7 7 7 7',
 'next':'M4 12h16m-7-7 7 7-7 7',
 'hotel':'M2 18V8m0 7h20v3M3 11h6v4m0 0V8h9q4 0 4 4v3M2 18v2m20-2v2',
 'gym':'M3 9v6m3-9v12m12-12v12m3-9v6M6 12h12',
 'salon':'M12 21Q2 20 2 10q10 1 10 11Zm0 0q10-1 10-11-10 1-10 11ZM8 10q1-5 4-8 3 3 4 8',
 'scan':'M3 8V3h5m8 0h5v5M3 16v5h5m8 0h5v-5M2 12h20',
 'offline':'M3 3l18 18M2 8q2-2 4-2m4-1q7-1 12 3M5 12q2-2 5-2m5 0q2 0 4 2M8 16q4-3 8 0m-4 3v1',
 'arrow':'M5 19 19 5M5 5h14v14',
 'home':'M2 11 12 3 22 11M5 9v12h5v-7h4v7h5V9',
 'away':'M10 4H4v16h6M9 12h12m-5-5 5 5-5 5',
 'bulb':'M9 17c0-3-4-4-4-9a7 7 0 0 1 14 0c0 5-4 6-4 9ZM10 21h4',
 'plug':'M8 3v5m8-5v5M5 8h14v3a7 7 0 0 1-14 0Zm7 10v4',
 'shield':'M12 2 4 5v6q0 7 8 11 8-4 8-11V5ZM9 12l2 2 4-5',
 'wifi':'M2 8q10-8 20 0M5 12q7-6 14 0M8 16q4-4 8 0m-4 3v1',
 'again':'M4 11a8 8 0 1 1 2 7M4 5v6h6',
 'check':'M4 12l5 5L20 6',
 'lock':'M6 10h12v11H6ZM8 10V7a4 4 0 1 1 8 0v3m-4 4v3',
 'open':'M6 10h12v11H6ZM8 10V7a4 4 0 1 1 8 0m-4 7v3',
 'camera':'M3 6h12v12H3Zm12 4 6-3v10l-6-3',
 'call':'M4 3h4l2 5-2 2q2 4 6 6l2-2 5 2v4C11 23 1 12 4 3Z',
 'drop':'M12 2C9 6 5 10 5 14a7 7 0 1 0 14 0c0-4-4-8-7-12Z',
 'clock':'M21 12a9 9 0 1 1-18 0 9 9 0 1 1 18 0ZM12 7v5l4 2',
 'key':'M14 11a5 5 0 1 0-3-3L3 16v5h5v-3h3v-3Z',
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
    return f'''<footer><div>{brand()}{link('team')}{link('contact')}</div>
    <div>{link('access-control')}{link('smart-spaces')}{link('partners')}
    <a href="https://www.smartphonekey.com/guide-for-usage-and-installation">Guides</a></div>
    <div>{link('business-solutions')}{link('hotels')}{link('gyms')}{link('salons')}</div>
    <div>{link('certifications')}{link('privacy-policy','Privacy policy')}
    {link('terms-of-service','Terms of service')}<small>© 2026 SmartphoneKey</small></div></footer>'''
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
    <div class="device">{reader()}<img class="matter-logo" src="{asset('media/matter.svg')}" alt="Matter"></div></div>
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
    }
    if key not in options:return ''
    title,buttons,results=options[key]
    return f'''<aside class="demo"><div><small>Interactive example</small><h2>{title}</h2></div>
    <div><output aria-live="polite">{results[0]}</output><div class="switch">'''+''.join(f'<button aria-pressed="{str(i==0).lower()}" data-result="{results[i]}">{b}</button>' for i,b in enumerate(buttons))+'</div></div></aside>'
def voice_section(heading,body):
    bars=''.join(f'<i style="--h:{h}%;--i:{i}"></i>' for i,h in enumerate(
        [9,14,26,17,11,32,64,85,38,20,34,72,100,68,44,18,10,24,42,58,24,12,8,12,27,15,7]))
    return f'''<section class="voice-story pad" data-once>
    <div><div class="wave" aria-hidden="true">{bars}</div><h2>{escape(heading)}</h2></div>
    <div>{blocks(body)}</div></section>'''

def access():
    (heading,lead),(vehicle,drive),(roles,permissions),(bell,call),(hardware,facts),(log,history)=sections
    intro,extra=lead.split('\n\n')
    access_rows=''.join(f'<li>{icon(symbol)}<div>{format_text(line[2:])}</div></li>'
                        for symbol,line in zip(['home','key','clock'],permissions.splitlines(),strict=True))
    return f'''<section class="cinema wallet-story" data-once>
    <div class="cinema-copy"><div class="eyebrow">{escape(title)}</div><h1>{escape(heading)}</h1>
    {blocks(intro)}<div class="wallet-actions">{film()}
    <button class="retry" data-replay>{icon("again")}Replay tap</button></div></div>
    <div class="tap-zone" aria-hidden="true">
      <div class="wall-reader">{reader()}</div>
      <div class="handset"><div class="glass">
        <div class="phone-top">9:41<i></i>{icon("wifi")}</div>
        <div class="pass"><img src="media/logo.svg" alt="" aria-hidden="true"><span>Residence</span><b>Main entrance</b></div>
        <div class="confirmation"><i>{icon("check")}</i>Door unlocked</div>
        <div class="waiting">{icon("wallet")}Hold near reader</div>
      </div></div>
    </div>
    <div class="wallet-strip">{blocks(extra)}
    <div>{icon('wallet')}Wallet {icon('watch')}Apple Watch {icon('card')}NFC</div></div></section>
    <section class="vehicle" data-once>
    <div class="driveway"><div>{pic("garage")}<div class="target" aria-hidden="true"><i></i>
    <span>{icon("check")}Access granted</span></div></div></div>
    <div class="story-copy"><h2>{escape(vehicle)}</h2>{blocks(drive)}
    <button class="retry" data-replay>{icon("again")}Replay plate scan</button></div></section>
    <section class="permissions pad"><h2>{escape(roles)}</h2><ul>{access_rows}</ul></section>
    <section class="doorbell" data-once>
    <div class="intercom" data-state="ringing">{pic("visitor")}
    <div class="call-top">{icon("camera")}Front entrance <small>Demo</small></div>
    <div class="call-controls"><div role="status">Incoming video call</div>
    <div class="call-buttons"><button data-end aria-label="Decline call">{icon('close')}</button>
    <button data-answer>{icon("call")}<span>Answer</span></button></div></div></div>
    <div class="story-copy"><h2>{escape(bell)}</h2>{blocks(call)}</div></section>
    <section class="hardware pad"><div class="hardware-copy"><h2>{escape(hardware)}</h2>
    {blocks(facts).replace('<details>','<details open>',1)}</div>
    <div class="hardware-photo">{reader(True)}</div></section>
    {voice_section(log,history)}'''

def valve():
    return f'''<div class="water-demo" aria-label="Leak response demo" role="group">
    <svg viewBox="0 0 600 270" fill="none" aria-hidden="true">
      <defs>
        <linearGradient id="copper" x2="0" y2="1">
          <stop stop-color="#9d644c"/><stop offset=".15" stop-color="#f0b68f"/><stop offset=".26" stop-color="#ffddbd"/>
          <stop offset=".55" stop-color="#bd7555"/><stop offset=".9" stop-color="#603529"/><stop offset="1" stop-color="#9c5e42"/>
        </linearGradient>
        <radialGradient id="brass" cx=".3" cy=".2" r=".85">
          <stop stop-color="#ffebc0"/><stop offset=".34" stop-color="#dea774"/><stop offset="1" stop-color="#72402b"/>
        </radialGradient>
      </defs>
      <g fill="url(#copper)">
        <rect y="109" width="600" height="52"/>
        <rect x="192" y="95" width="164" height="80" rx="9"/>
        <rect x="168" y="101" width="24" height="68" rx="4"/>
        <rect x="356" y="101" width="24" height="68" rx="4"/>
      </g>
      <path d="M0 135H600" stroke="#2b211b" stroke-width="31"/>
      <path class="flow" d="M0 135H600" stroke="#9bdfeb" stroke-width="4" stroke-linecap="round" stroke-dasharray="19 16"/>
      <circle cx="274" cy="135" r="75" fill="url(#brass)"/>
      <circle cx="274" cy="135" r="64" fill="#2d2724" stroke="#683923" stroke-width="4"/>
      <g class="valve-turn"><rect x="222" y="121" width="104" height="28" rx="14" fill="url(#copper)"/>
      <circle cx="274" cy="135" r="19" fill="url(#brass)"/><path d="M263 135h22" stroke="#6d422f" stroke-width="4"/></g>
      <path class="drip" d="M481 158Q454 197 481 198Q508 197 481 158" fill="#9bdfeb"/>
    </svg>
    <div class="water-track"><span>{icon('drop')}Leak detected</span><span>{icon('lock')}Valve closed</span><span>{icon('chat')}Manager alerted</span></div>
    <button class="retry" data-replay>{icon('again')}Replay response</button></div>'''

def spaces():
    (heading,lead),(routine,options),(leak,body),(voice,setup)=sections
    times=['Afternoon','Sunset','Late night']
    lights=['Daylight','Lights on','Lights at 25%']
    controls=''.join(f'<button type="button" aria-pressed="{str(i==0).lower()}" data-result="{lights[i]}">{t}</button>' for i,t in enumerate(times))
    devices=[('bulb','Lights','On','Off'),('plug','Selected outlets','On','Off'),
             ('shield','Alarm','Disarmed','Armed'),('wifi','Fridge & network','On','On')]
    statuses=''.join(f'<div>{icon(symbol)}<span>{name}</span><strong data-home="{on}" data-away="{off}">{on}</strong></div>' for symbol,name,on,off in devices)
    return f'''<section class="cinema residence" data-mode="home">
    <div class="city-view" aria-hidden="true">{pic("residence",True)}{pic("night",True)}</div>
    <div class="cinema-copy"><div class="eyebrow">{escape(title)}</div>
    <h1>{escape(heading)}</h1>{blocks(lead)}
    <div class="mode-picker"><div role="group" aria-label="Home automation demo">
    <button aria-pressed="true" data-mode="home">{icon("home")}Home</button>
    <button aria-pressed="false" data-mode="away">{icon("away")}Away</button>
    </div>Try the demo</div></div>
    <div class="device-status" aria-live="polite" aria-atomic="true">{statuses}</div></section>
    <section class="routine pad"><div><h2>{escape(routine)}</h2>
    {blocks(options).replace('<details>','<details open>',1)}</div>
    <aside class="light-demo" data-light="0">
    <div class="lobby-layers" aria-hidden="true">{pic('daylight')}{pic('dusk')}</div>
    <div class="light-caption">Lobby lighting<output aria-live="polite">{lights[0]}</output>
    <div class="switch" role="group" aria-label="Time of day">{controls}</div></div></aside></section>
    <section class="flood" data-once>{valve()}
    <div class="story-copy"><h2>{escape(leak)}</h2>{blocks(body)}</div></section>
    {voice_section(voice,setup)}'''

def profile(name,body,index):
    role,*paragraphs=body.split('\n\n')
    portrait=asset('media/'+name.lower().replace(' ','-')+'.webp')
    loading='eager' if index<2 else 'lazy'
    bio=[]
    links=[]
    for paragraph in paragraphs:
        match=re.fullmatch(r'\[([^\]]+)\]\((https://[^)]+)\)',paragraph)
        if match:
            links.append(f'<a href="{escape(match[2])}" rel="noreferrer">{escape(match[1])}{icon("arrow")}</a>')
        else:
            bio.append(f'<p>{escape(paragraph)}</p>')
    member='team-'+name.lower().replace(' ','-')
    if member not in articles:raise ValueError(f'Missing full biography for {name}')
    links.append(f'<a class="full-biography" href="{member}.html">Full biography</a>')
    bio.append(f'<div class="profile-links">{"".join(links)}</div>')
    return f'''<details class="person">
    <summary><span class="portrait"><img src="{portrait}" width="720" height="778" loading="{loading}" alt="" aria-hidden="true"></span>
    <span class="person-caption"><span class="person-name">{escape(name)}</span>
    <span class="person-role">{escape(role)}</span></span>
    <span class="person-open">{icon("plus")}</span></summary>
    <div class="biography">{"".join(bio)}</div></details>'''

def team():
    (heading,lead),*members=sections
    people=''.join(profile(name,body,i) for i,(name,body) in enumerate(members))
    return f'''<section class="directory">
    <div class="team-intro"><div class="eyebrow">{escape(title)}</div>
    <h1>{escape(heading)}</h1>{blocks(lead)}
    <div class="team-views" role="group" aria-label="Profile layout" hidden>
    <button type="button" data-view="grid" aria-pressed="true">{icon("grid")}Grid</button>
    <button type="button" data-view="list" aria-pressed="false">{icon("list")}List</button>
    </div></div>
    <div class="people">{people}</div></section>
    <dialog class="profile" aria-labelledby="profile-name">
    <div class="profile-body">
    <div class="profile-photo"></div>
    <div class="profile-copy">
    <button type="button" class="profile-close" aria-label="Close profile" autofocus>{icon("close")}</button>
    <div class="profile-info" aria-live="polite" aria-atomic="true">
    <h2 id="profile-name"></h2><p class="profile-role"></p><div class="biography"></div></div>
    <div class="profile-controls">
    <div class="profile-full"></div>
    <button type="button" data-move="-1" aria-label="Previous profile">{icon("prev")}</button>
    <span></span>
    <button type="button" data-move="1" aria-label="Next profile">{icon("next")}</button>
    </div></div></div></dialog>'''

def contact_page():
    (heading,lead),(form_title,topics)=sections
    options=''.join(f'<option>{escape(topic[2:])}</option>' for topic in topics.splitlines())
    return f'''<section class="enquiry">
    <div class="contact-intro"><figure>{pic("lobby",True)}</figure>
    <div class="eyebrow">{escape(title)}</div><h1>{escape(heading)}</h1>
    <p>{escape(lead)}</p>
    <div class="direct-contact">
    <a href="mailto:info@smartphonekey.com">info@smartphonekey.com{icon("arrow")}</a>
    <a href="https://www.smartphonekey.com/contact">Use our online contact form{icon("arrow")}</a>
    <a href="https://cal.com/smartphonekey/30min">Book a 30-minute call{icon("arrow")}</a>
    </div></div>
    <div class="contact-panel">
    <form id="contact-form" action="mailto:info@smartphonekey.com" method="post" enctype="text/plain">
    <h2>{escape(form_title)}</h2>
    <label>What can we help with?
    <select name="topic" required><option value="">Choose a topic</option>{options}</select></label>
    <div class="contact-pair">
    <label>Full name<input name="name" autocomplete="name" minlength="2" maxlength="120" required></label>
    <label>Email<input type="email" name="email" autocomplete="email" maxlength="254" required></label></div>
    <div class="contact-pair">
    <label>Phone <span>(optional)</span><input type="tel" name="phone" autocomplete="tel" maxlength="40"></label>
    <label>Location <span>(optional)</span><input name="location" autocomplete="address-level2" maxlength="100"></label></div>
    <label>Message<textarea name="message" rows="3" maxlength="4000" required></textarea></label>
    <p class="contact-privacy">We’ll use these details to respond to your message. <a href="privacy-policy.html">Privacy policy</a></p>
    <button class="cta" type="submit">Open email draft</button>
    <p class="draft-hint">Send the draft from your email app.</p>
    </form></div></section>'''

def inner():
    if slug=='contact':return contact_page()
    if slug=='access-control':return access()
    if slug=='smart-spaces':return spaces()
    if slug=='team':return team()
    h,body=sections[0]
    extra=''
    if slug=='business-solutions':
        body,*rows=body.split('\n\n')
        extra='<div class="pad business">'+sectors(rows)+'</div>'
    kit=' partner-kit' if slug=='partners' else ''
    result=f'''<section class="split opening{kit}"><div><div class="eyebrow">{escape(title)}</div>
    <h1>{escape(h)}</h1>{blocks(body)}</div>
    <figure>{pic(photos[slug],True)}</figure></section>{extra}{demo(slug)}'''
    for i,(h,body) in enumerate(sections[1:]):
        result+=f'<section class="article pad"><h2>{escape(h)}</h2><div>{blocks(body)}</div></section>'
    return result
for slug,(title,sections) in pages.items():
    ishome=slug=='index'
    immersive=slug in ('access-control','smart-spaces')
    resources=f'<link rel="stylesheet" href="{asset("experience.css")}">' if immersive or slug=='partners' else ''
    if immersive:resources+=f'<script src="{asset("experience.js")}" defer></script>'
    if slug=='team':
        resources=f'<link rel="stylesheet" href="{asset("team.css")}"><script src="{asset("team.js")}" defer></script>'
    if slug=='contact':
        resources=f'<link rel="stylesheet" href="{asset("contact.css")}">'
    preload=f'<link rel="preload" href="{asset("media/"+photos[slug]+".webp")}" as="image">' if slug in photos else ''
    if slug in articles:
        meta,body=articles[slug]
        sheet='team.css' if slug.startswith('team-') else 'certifications.css' if slug=='certifications' else 'legal.css'
        resources=f'<link rel="stylesheet" href="{asset(sheet)}">'
        body=re.sub(r'(src|href)="(media/[^"]+)"',lambda m:f'{m[1]}="{asset(m[2])}"',body)
    else:
        name='SmartphoneKey | Smart access control and building automation' if ishome else escape(title)+' | SmartphoneKey'
        desc=escape(sections[0][1].split('\n\n')[0].replace('**',''))
        meta=f'<title>{name}</title><meta name="description" content="{desc}">'
        body=home() if ishome else inner()
    doc=f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
{meta}<link rel="icon" href="media/favicon.png">
{preload}
<link rel="stylesheet" href="{asset('style.css')}"><script src="{asset('site.js')}" defer></script>{resources}</head>
<body class="{'home' if ishome else 'inside immersive' if immersive else 'inside'}"><a class="skip" href="#main">Skip to content</a>
{header()}<main id="main">{body}</main>{footer()}
<dialog class="film" aria-label="SmartphoneKey film"><button aria-label="Close film">{icon('close')}</button>
<video controls playsinline preload="none" poster="media/tap.webp" src="media/film.mp4"></video></dialog>
</body></html>'''
    (out/(slug+'.html')).write_text(doc,encoding='utf-8')
