"""Verify and bundle a self-contained demo and a deployable source archive."""
import base64
import re
import zipfile
from html.parser import HTMLParser
from pathlib import Path
from build import root,out,pages

class Check(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids=set()
        self.refs=[]
        self.words=[]
        self.headings=0
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:
            assert a['id'] not in self.ids,a['id']
            self.ids.add(a['id'])
        if tag=='h1':self.headings+=1
        for key in ('src','href','poster'):
            if key in a:self.refs.append(a[key])
        if tag=='img':assert a.get('alt') or (a.get('alt')=='' and a.get('aria-hidden')=='true')
    def handle_data(self,s):
        self.words.append(s)

def normalized(s):
    return re.sub(r'[\W_]+','',s).lower()

def approved_url(url):
    return url.startswith(('https://www.smartphonekey.com/', 'https://www.linkedin.com/in/', 'https://fccid.io/')) or url in {
        'https://42dm.net/', 'https://cablenet.com.cy/', 'https://inalan.gr/',
        'mailto:info@smartphonekey.com', 'https://cal.com/smartphonekey/30min'
    }

documents={}
bundle=[]
for key,(title,sections) in pages.items():
    doc=(out/f'{key}.html').read_text(encoding='utf-8')
    documents[key]=doc
    check=Check()
    check.feed(doc)
    assert check.headings==1
    for ref in check.refs:
        if ref.startswith('#'):assert ref[1:] in check.ids
        elif ref.startswith(('https://','mailto:')):assert approved_url(ref),ref
        else:assert (out/ref.split('?')[0]).is_file(),ref
    words=normalized(' '.join(check.words))
    for head,body in sections:
        for line in [head]+body.splitlines():
            line=re.sub(r'\[(.*?)\]\(.*?\)',r'\1',line)
            if key=='index':line=line.replace('**Hotels.**','').replace('**Gyms.**','').replace('**Salons & spas.**','')
            pieces=re.split(r'(?<=\.) ',line) if key=='index' else [line]
            for piece in pieces:
                if normalized(piece) not in words:raise ValueError((key,piece))
    print(key,len(check.refs),'links and media OK')
    title=re.search(r'<title>(.*?)</title>',doc)[1]
    body=doc.split('<main id="main">')[1].split('</main>')[0]
    bundle.append(f'<div data-page="{key}" data-title="{title}" hidden>{body}</div>')

css='\n'.join((out/f).read_text(encoding='utf-8-sig') for f in ('style.css','experience.css','team.css','contact.css','certifications.css','legal.css'))
assert css.count('{')==css.count('}')
js='\n'.join((out/f).read_text(encoding='utf-8') for f in ('site.js','experience.js','team.js'))
js+=r"""
function route(){
  const id=location.hash.slice(1)
  const pages=Array.from(document.querySelectorAll('[data-page]'))
  const target=document.getElementById(id)
  const selected=target?.closest('[data-page]') || pages.find(page=>page.dataset.page===id) || pages[0]
  for(const el of pages)el.hidden=el!==selected
  document.body.className=selected.dataset.page==='index'?'home':'inside'
  document.body.classList.toggle('immersive', Boolean(selected.querySelector('.cinema')))
  document.title=selected.dataset.title
  document.querySelectorAll('nav a,footer a').forEach(a=>{
    if(a.hash==='#'+selected.dataset.page)a.setAttribute('aria-current','page')
    else a.removeAttribute('aria-current')
  })
  toggle(menu,false)
  toggle(more,false)
  if(target)target.scrollIntoView()
  else window.scrollTo({top:0,behavior:'instant'})
}
window.addEventListener('hashchange',route)
document.addEventListener('click',e=>{
  const link=e.target.closest('a')
  if(link && link.hash===location.hash && link.hash) route()
})
route()
"""
html=documents['index']
html=html.split('<main id="main">')[0]+'<main id="main">'+''.join(bundle)+'</main>'+html.split('</main>')[1]
html=re.sub(r'href="([\w-]+)\.html"',r'href="#\1"',html)
html=re.sub(r'<link rel="preload".*?>','',html)
html=re.sub(r'<link rel="stylesheet" href="style\.css[^"]*"><script src="site\.js[^"]*" defer></script>',lambda _: '<style>'+css+'</style>',html)
html=html.replace('</body>','<script>'+js+'</script></body>')
for f in (out/'media').iterdir():
    file='media/'+f.name
    if file not in html:continue
    mime={'.woff2':'font/woff2','.webp':'image/webp','.svg':'image/svg+xml','.mp4':'video/mp4','.png':'image/png',
          '.pdf':'application/pdf','.jpeg':'image/jpeg',
          '.docx':'application/vnd.openxmlformats-officedocument.wordprocessingml.document'}[f.suffix]
    encoded=base64.b64encode(f.read_bytes()).decode('ascii')
    html=re.sub(re.escape(file)+r'(?:\?v=[a-f0-9]+)?','data:'+mime+';base64,'+encoded,html)
assert 'media/' not in html
check=Check()
check.feed(html)
assert check.headings==len(pages)
for ref in check.refs:
    if ref.startswith('#'):assert ref[1:] in set(pages)|check.ids
    else:assert ref.startswith('data:') or approved_url(ref),ref
dest=root.parent
(dest/'SmartphoneKey.html').write_text(html,encoding='utf-8')
archive=dest/'SmartphoneKey-Website.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
    for path in [root/f for f in ['build.py','content.md','package.py','README.md']]+sorted((root/'articles').glob('*.html'))+sorted(out.rglob('*')):
        relative=path.relative_to(root)
        if path.is_file() and not any(part.startswith('.') for part in relative.parts):
            z.write(path,relative)
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
    assert {n for n in z.namelist() if n.startswith(out.name+'/') and n.endswith('.html')}=={f'{out.name}/{key}.html' for key in pages}
print('Standalone and archive OK')
