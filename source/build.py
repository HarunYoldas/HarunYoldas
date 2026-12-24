"""Draws assets/h1-line.svg. Run: python source/build.py"""
import os
from harf import Font
K=os.path.dirname(os.path.abspath(__file__))
B=Font(K+'/font/Barlow-Bold.ttf','b'); S=Font(K+'/font/Barlow-SemiBold.ttf','s')
INK,PAPER,LINE,AMBER='#14181F','#F3F5F7','#A8763E','#F2B134'
STOPS=[
 (96,'BogaziciBuddy','campus hub','TS','#3178C6','The group chats that became a place',
  'It began as a web of crowded WhatsApp groups. Now it is one site for campus life: homes and flatmates, second-hand finds, lost student cards, and a forum where students and alumni talk.'),
 (250,'Odak','attention bouncer','KT','#8F3FD1','A bouncer for my own attention',
  'Eight focus tools used to share this job. Odak replaced them on PC, phone and tablet. It rarely says no. It makes you wait at the door, long enough to remember what you came for.'),
 (402,'Jarvis','on a $10 watch','JV','#C4570A','The assistant that calls you',
  'Jarvis speaks through a $10 knockoff smartwatch from China. If I wake up and scroll in bed, it calls, threatens me, and has Odak take all of my devices hostage for an hour.'),
 (578,'Thermal Printer','second life for a printer','PY','#2F6A9E','The printer that got a second life',
  'It was a gift from China. Its maker had dropped the software, so it sat in its box, brand new and unusable. I reverse-engineered how it talks and wrote it a new app.')]
END=(760,'Next stop','under construction')
TR,DW=4,11; LEG=TR+DW; T=LEG*len(STOPS)      # seconds: travel, dwell, full loop
pc=lambda s:f'{s/T*100:.2f}%'
def wrap(t,z,w):
    L=['']
    for k in t.split():
        n=(L[-1]+' '+k).strip()
        if S.width(n,z)>w: L.append(k)
        else: L[-1]=n
    return L
W,H=840,420; css=''; o=''
o+=f'<rect width="{W}" height="{H}" fill="{PAPER}"/><path transform="translate(-34 0)" d="M482 70C508 122 478 182 526 256H584C538 190 570 122 546 70Z" fill="#BFDDF0"/><rect width="{W}" height="70" fill="{INK}"/>'
o+=f'<circle cx="46" cy="35" r="23" fill="{LINE}"/>'+B.text('H1',46,43.5,24,'#fff','m')+B.text('Harun Yoldaş',84,46,31,'#fff')+S.text('Toward Hisarüstü',814,43,20,'#C9D1D9','r')
o+=f'<path d="M96 146H578" stroke="{LINE}" stroke-width="14"/><path d="M595 146H737" stroke="{LINE}" stroke-width="14" stroke-dasharray="14 10"/>'
for i,(x,n,sub,lg,col,_,_) in enumerate(STOPS):
    o+=f'<circle cx="{x}" cy="146" r="15" fill="#fff" stroke="{INK}" stroke-width="6"/><circle class="s s{i}" cx="{x}" cy="146" r="8" fill="{AMBER}"/>'
    o+=B.text(n,x,195,22,INK,'m')+S.text(sub,x,217,17,'#46505E','m')+f'<rect x="{x-18}" y="226" width="36" height="22" rx="11" fill="{col}"/>'+B.text(lg,x,242.5,15,'#fff','m')
o+=f'<circle cx="{END[0]}" cy="146" r="15" fill="{PAPER}" stroke="#7B8594" stroke-width="5" stroke-dasharray="6 5"/>'+B.text(END[1],END[0],195,22,'#46505E','m')+S.text(END[2],END[0],217,17,'#46505E','m')
# train: dwell, travel, ... then fades out at the last built stop and returns to the first
k=''
for i,s in enumerate(STOPS):
    a=i*LEG; k+=f'{pc(a)}{{transform:translateX({s[0]}px);animation-timing-function:linear}}{pc(a+DW)}{{transform:translateX({s[0]}px);animation-timing-function:cubic-bezier(.45,0,.55,1)}}'
last=(len(STOPS)-1)*LEG+DW
k+=f'{pc(last+2)}{{transform:translateX({STOPS[-1][0]}px);animation-timing-function:step-end}}100%{{transform:translateX({STOPS[0][0]}px)}}'
css+=f'.t{{animation:t {T}s infinite}}@keyframes t{{{k}}}.f{{animation:f {T}s linear infinite}}@keyframes f{{0%{{opacity:0}}{pc(.6)},{pc(last+1)}{{opacity:1}}{pc(last+1.8)},100%{{opacity:0}}}}'
o+=f'<g class="t"><g class="f"><path d="M-46 101h78q14 0 14 14v11h-92z" fill="{INK}"/><path d="M-38 108h17v10h-17zM-15 108h17v10h-17zM8 108h17v10H8z" fill="{AMBER}"/></g></g>'
# passenger display
o+=f'<rect y="256" width="{W}" height="{H-256}" fill="{INK}"/><rect y="256" width="{W}" height="5" fill="{LINE}"/>'
for i,s in enumerate(STOPS):
    a=i*LEG
    b=B.text(s[5],36,303,29,AMBER)
    L=min((wrap(s[6],21,w) for w in range(520,W-71,8)),key=lambda q:(len(q)>3,max(S.width(l,21) for l in q)-min(S.width(l,21) for l in q))); assert len(L)<=3,(s[1],len(L))
    for j,l in enumerate(L): b+=S.text(l,36,335+j*28,21,PAPER)
    o+=f'<g class="s s{i}">{b}</g>'
    e=a+DW
    if a==0: css+=f'.s0{{animation-name:p0}}@keyframes p0{{0%{{opacity:0}}{pc(.5)},{pc(e)}{{opacity:1}}{pc(e+.4)},100%{{opacity:0}}}}'
    else: css+=f'.s{i}{{animation-name:p{i}}}@keyframes p{i}{{0%,{pc(a-.4)}{{opacity:0}}{pc(a+.1)},{pc(e)}{{opacity:1}}{pc(e+.4)},100%{{opacity:0}}}}'
    nx=STOPS[i+1][1] if i+1<len(STOPS) else None
    b=S.text('Next station',36,303,21,'#C9D1D9')+B.text(nx,36,343,36,PAPER) if nx else S.text('End of the line, for now',36,303,21,'#C9D1D9')+B.text('Still digging.',36,343,36,PAPER)
    o+=f'<g class="s n{i}">{b}</g>'
    css+=f'.n{i}{{animation-name:n{i}}}@keyframes n{i}{{0%,{pc(e+.4)}{{opacity:0}}{pc(e+.8)},{pc(a+LEG-.8)}{{opacity:1}}{pc(a+LEG-.4)},100%{{opacity:0}}}}'
css=f'.s{{opacity:0;animation:p0 {T}s linear infinite}}'+css
# start part-way into the first dwell, so the train leaves after 5 s; later stops keep the full dwell
css+=f'.s,.t,.f{{animation-delay:-{DW-5}s}}'
css+=f'@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.s0{{opacity:1}}.t{{transform:translateX({STOPS[0][0]}px)}}}}'
label='Metro map of the H1 Harun Yoldaş line. Stations: '+', '.join(s[1] for s in STOPS)+'. Next stop: under construction.'
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{label}"><style>{css}</style><defs>{B.defs()}{S.defs()}</defs>{o}</svg>'
open(os.path.join(K,'..','assets','h1-line.svg'),'w',encoding='utf-8').write(svg)
# 1px strip that keeps both columns as wide as the map while the stories are closed
open(os.path.join(K,'..','assets','spacer.svg'),'w').write('<svg xmlns="http://www.w3.org/2000/svg" width="600" height="1"/>')
# README stories come from the same text
url={'BogaziciBuddy':'https://bogazicibuddy.com'}
r=f'<img src="assets/h1-line.svg" width="100%" alt="{label}">\n\n'
# 2 x 2 grid of stations; each one opens to its story
r+='<table>\n'
for i,s in enumerate(STOPS):
    n=s[1]
    if i%2==0: r+='<tr>\n'
    r+=f'<td width="50%" valign="top">\n<details>\n<summary><b>{n}</b><br>{s[5]}</summary>\n<br>\n{s[6]}\n'
    if n in url: r+=f'<br><br><a href="{url[n]}">{url[n].split("//")[1]}</a>\n'
    r+='</details>\n'
    # the empty list only indents the strip, so it never overflows the cell
    if i%2==0: r+='<ul><img src="assets/spacer.svg" width="600" height="1" align="left" alt=""></ul>\n'
    r+='</td>\n'
    if i%2: r+='</tr>\n'
r+='</table>\n'
open(os.path.join(K,'..','README.md'),'w',encoding='utf-8',newline='\n').write(r)
