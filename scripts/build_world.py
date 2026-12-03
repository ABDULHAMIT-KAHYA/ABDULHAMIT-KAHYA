import os,json,urllib.request,html,math,random
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
user=os.getenv('GITHUB_REPOSITORY_OWNER','')
token=os.getenv('GITHUB_TOKEN','')
def api(path):
    req=urllib.request.Request('https://api.github.com'+path,headers={'Accept':'application/vnd.github+json','User-Agent':'world-builder',**({'Authorization':'Bearer '+token} if token else {})})
    with urllib.request.urlopen(req,timeout=30) as r:return json.load(r)
repos=[]
if user:
    for page in range(1,11):
        batch=api(f'/users/{user}/repos?per_page=100&page={page}&sort=pushed')
        repos.extend(r for r in batch if not r['fork'] and r['name'].lower()!=user.lower())
        if len(batch)<100:break
    repos.sort(key=lambda r:(r['stargazers_count'],r['pushed_at'] or ''),reverse=True)
esc=lambda s:html.escape(str(s),quote=True)
random.seed(24)
s=['''<svg xmlns="http://www.w3.org/2000/svg" width="960" height="670" viewBox="0 0 960 670"><title>The World Builder — floating engineering realms</title><desc>Animated waterfalls, floating islands, bridges and public GitHub repository data.</desc><defs><linearGradient id="sky" x2="0" y2="1"><stop stop-color="#080f24"/><stop offset="1" stop-color="#30264a"/></linearGradient><linearGradient id="rock" x2=".4" y2="1"><stop stop-color="#596078"/><stop offset="1" stop-color="#151629"/></linearGradient><linearGradient id="grass" x2="0" y2="1"><stop stop-color="#8ec4a1"/><stop offset="1" stop-color="#2b665f"/></linearGradient><linearGradient id="water" x2="0" y2="1"><stop stop-color="#c4ffff"/><stop offset="1" stop-color="#5baeff" stop-opacity="0"/></linearGradient><radialGradient id="halo"><stop stop-color="#e8be78" stop-opacity=".25"/><stop offset="1" stop-color="#e8be78" stop-opacity="0"/></radialGradient><filter id="glow"><feGaussianBlur stdDeviation="3"/></filter><style>text{font-family:Georgia,serif}.small{font-family:monospace;letter-spacing:1px}.flow{animation:flow 2s linear infinite}.float{animation:float 6s ease-in-out infinite}.twinkle{animation:twinkle 3s ease-in-out infinite}@keyframes flow{to{stroke-dashoffset:-48}}@keyframes float{50%{transform:translateY(-5px)}}@keyframes twinkle{50%{opacity:.2}}@media(prefers-reduced-motion:reduce){*{animation:none!important}}</style></defs><rect width="960" height="670" rx="15" fill="url(#sky)"/><circle cx="480" cy="230" r="230" fill="url(#halo)"/><circle cx="480" cy="202" r="105" fill="#283353" stroke="#786b83" stroke-width=".7"/><path d="M393 260Q485 140 579 176" fill="none" stroke="#e5c48b" opacity=".45"/>''']
for i in range(170):
 x,y=random.randrange(10,950),random.randrange(10,650);s.append(f'<circle cx="{x}" cy="{y}" r="{random.choice([.5,.7,1,1.5])}" fill="#e6dcff" opacity="{random.uniform(.2,.8):.2f}"'+(' class="twinkle"' if i%9==0 else '')+'/>')
s.append('<text x="480" y="38" text-anchor="middle" fill="#e5c58a" font-size="11" class="small">✦  AN ATLAS OF THINGS BUILT  ✦</text><text x="480" y="77" text-anchor="middle" fill="#fff0cd" font-size="35" letter-spacing="5">THE WORLD BUILDER</text>')
# bridges behind islands
for x,y in [(170,195),(790,195),(175,407),(785,407),(480,515)]:
 s.append(f'<path d="M480 310 Q{(480+x)/2} {min(y,310)-50} {x} {y}" fill="none" stroke="#a78b62" stroke-width="8" opacity=".7"/><path d="M480 305 Q{(480+x)/2} {min(y,310)-55} {x} {y-5}" fill="none" stroke="#f4dba4" stroke-width="2"/><path d="M480 305 Q{(480+x)/2} {min(y,310)-55} {x} {y-5}" fill="none" stroke="#a4faff" stroke-width="3" stroke-dasharray="3 45" class="flow"/>')
def island(x,y,w,label,sub,kind):
 a=w/2
 s.append(f'<g transform="translate({x} {y})"><g class="float" style="animation-delay:-{kind}s"><path d="M{-a} 0 L{-a*.7} 34 {-a*.35} 67 0 108 {a*.38} 62 {a*.8} 25 {a} 0Z" fill="url(#rock)" stroke="#77718b"/><path d="M{-a*.7} 14 L{-a*.38} 64 0 108 {-a*.08} 27Z M{a*.25} 14 {a*.38} 62 {a*.8} 25Z" fill="#8884a0" opacity=".22"/><ellipse rx="{a}" ry="23" fill="url(#grass)" stroke="#b4c39a"/><path d="M{-a*.25} 10 Q{-a*.18} 46 {-a*.29} 135" stroke="url(#water)" stroke-width="13" fill="none"/><path d="M{-a*.25} 10 Q{-a*.18} 46 {-a*.29} 135" stroke="#bafaff" stroke-width="2" stroke-dasharray="8 16" class="flow" fill="none"/>')
 # distinct building silhouettes
 for j in range(5):
  bx=-a*.65+j*a*.32; h=[25,42,57,34,22][(j+kind)%5];bw=a*.23
  s.append(f'<path d="M{bx} -5 v{-h} h{bw} v{h}Z" fill="#303a50" stroke="#bba577" stroke-width=".8"/><path d="M{bx-3} {-h-5} l{bw/2+3} -12 {bw/2+3} 12Z" fill="{["#74668b","#467b89","#a17d57"][kind%3]}"/>')
  for k in range(2):s.append(f'<rect x="{bx+bw*.36}" y="{-h+5+k*10}" width="{max(2,bw*.22)}" height="5" rx="1" fill="#ffe2a3"/>')
 for tx in [-a*.83,a*.82]:s.append(f'<path d="M{tx} 0v-19" stroke="#8c735e" stroke-width="2"/><circle cx="{tx}" cy="-23" r="10" fill="{["#bd8fbf","#a6cba2","#e3ad68"][kind%3]}"/>')
 s.append(f'<rect x="{-a*.85}" y="-1" width="{a*1.7}" height="24" rx="5" fill="#111a30" stroke="#c6a877"/><text y="15" text-anchor="middle" fill="#ffedce" font-size="{16 if w>200 else 13}">{esc(label)}</text><text y="42" text-anchor="middle" fill="#e0e7f6" font-size="10" class="small">{esc(sub)}</text></g></g>')
island(170,195,218,'The Forge','BACKEND',1);island(790,195,218,'The Observatory','AI SYSTEMS',2);island(175,407,218,'The Workshop','FULL STACK',3);island(785,407,218,'The Commons','OPEN SOURCE',4);island(480,515,220,'The Council','70+ MUNICIPALITIES',5);island(480,310,270,'ABDULHAMİT','SOFTWARE ENGINEER',0)
# actual repository satellites in bottom strip
s.append('<rect x="18" y="612" width="924" height="43" rx="8" fill="#0b1427" stroke="#695b79"/><text x="32" y="629" fill="#d9bd8e" font-size="9" class="small">DISCOVERED REALMS</text>')
if repos:
 for i,r in enumerate(repos[:5]):
  name=r['name'];name=name[:21]+('…' if len(name)>21 else '')
  s.append(f'<text x="{32+i*183}" y="645" font-size="11" fill="#e6eafa" class="small">{esc(name)} · ★{r["stargazers_count"]}</text>')
else:s.append('<text x="32" y="645" font-size="11" fill="#e6eafa" class="small">Repository atlas awaits its first GitHub Actions run.</text>')
s.append('</svg>');(ROOT/'assets/world.svg').write_text(''.join(s))
lines=['## Discovered realms','', 'Public, non-fork repositories ranked by stars, then recent push date.','']
for r in repos[:8]:lines.append(f'- [{r["name"]}]({r["html_url"]}) — {r.get("language") or "Unspecified language"} · ★ {r["stargazers_count"]}')
if not repos:lines.append('The atlas will populate after its first workflow run.')
p=ROOT/'README.md'
if p.exists():
 old=p.read_text();start='<!-- ATLAS:START -->';end='<!-- ATLAS:END -->';p.write_text(old.split(start)[0]+start+'\n'+'\n'.join(lines)+'\n'+end+old.split(end)[1])
