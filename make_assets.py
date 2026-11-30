from pathlib import Path
from html import escape

A=Path('assets'); A.mkdir(exist_ok=True)
BG='#1d2126'; PANEL='#252a30'; WHITE='#f2f2f0'; MUTED='#b7bcc2'; RED='#ed2939'
FONT="'IBM Plex Mono','DejaVu Sans Mono',monospace"
def svg(w,h,body): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>\n'
def put(name,w,h,body): (A/name).write_text(svg(w,h,body))
def text(x,y,s,size=18,color=WHITE,weight='normal',anchor='start'):
 return f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{color}" font-family="{FONT}" font-size="{size}" font-weight="{weight}">{escape(s)}</text>'

put('meteor.svg',1000,38,f'''<defs><linearGradient id="g"><stop stop-color="{RED}" stop-opacity="0"/><stop offset=".5" stop-color="{RED}"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/></linearGradient><filter id="blur"><feGaussianBlur stdDeviation="5"/></filter></defs><path d="M0 19H1000" stroke="#353a40" stroke-width="2"/><g><path d="M0 19H130" stroke="url(#g)" stroke-width="12" filter="url(#blur)"/><path d="M0 19H130" stroke="url(#g)" stroke-width="3"/><circle cx="128" cy="19" r="3" fill="white"/><animateTransform attributeName="transform" type="translate" from="-130 0" to="1000 0" dur="3.4s" repeatCount="indefinite"/></g>''')
put('intro.svg',710,300,f'''<path d="M0 38H710" stroke="{RED}" stroke-width="2"/>{text(0,26,'Hi, I’m Shareef.',34,WHITE,'bold')}{text(0,78,'AI & Data Science Engineering student',17,RED,'bold')}{text(0,121,'I like solving real-life problems with code and data',16)}{text(0,147,'(actually). I’m curious about new ideas and learn',16)}{text(0,173,'best by building things.',16)}{text(0,222,'In my free time, I explore open-source projects',16)}{text(0,248,'and contribute where I can.',16)}''')
for name,title in [('projects','Projects'),('opensource','Open source'),('skills','Skills'),('insights','GitHub, visualized'),('snake','The contribution trail')]:
 put('title-'+name+'.svg',1000,66,f'''<path d="M0 34H315M685 34H1000" stroke="#59616a" stroke-width="1"/><circle cx="333" cy="34" r="3" fill="{RED}"/><circle cx="667" cy="34" r="3" fill="{RED}"/>{text(500,43,title,25,WHITE,'bold','middle')}''')
projects=[('omavibes','OmaVibes','Typing sounds and local analytics','for the Omarchy desktop','QML / OPEN SOURCE'),('crime','India Crime Analytics','Interactive exploration of crime','data across Indian cities','PYTHON / STREAMLIT'),('nlp','NLP Web App','A Flask app for named entity','recognition in text','PYTHON / FLASK')]
for key,title,a,b,tag in projects:
 put('project-'+key+'.svg',330,208,f'''<rect x="1" y="1" width="328" height="206" rx="16" fill="{PANEL}" stroke="#50565d"/><path d="M20 24H310" stroke="{RED}" stroke-width="2"/>{text(20,62,title,21,WHITE,'bold')}{text(20,101,a,13)}{text(20,122,b,13)}{text(20,175,tag,11,RED,'bold')}<path d="M284 168h25m-7-7 7 7-7 7" fill="none" stroke="{WHITE}" stroke-width="2"/>''')
# A decorative network connects the actual projects and technologies named in this profile.
nodes=[(500,305,11,'Shareef'),(288,170,8,'OmaVibes'),(713,155,8,'Crime Analytics'),(730,416,8,'NLP Web App'),(286,454,8,'Open Source'),(153,278,5,'QML'),(188,95,5,'Omarchy'),(479,88,5,'Python'),(844,94,5,'Pandas'),(899,280,5,'Streamlit'),(877,500,5,'Flask'),(560,518,5,'SQL'),(115,500,5,'Wayvibes'),(93,417,5,'Monkeytype'),(130,170,5,'Spaces')]
edges=[(0,i) for i in range(1,5)]+[(1,5),(1,6),(1,12),(2,7),(2,8),(2,9),(2,11),(3,7),(3,10),(4,12),(4,13),(4,14),(4,1),(5,6),(7,8),(7,10),(8,11)]
body=f'<rect width="1000" height="600" rx="18" fill="{BG}"/>'
for i,j in edges:
 x1,y1,*_=nodes[i];x2,y2,*_=nodes[j];body+=f'<path d="M{x1} {y1}L{x2} {y2}" stroke="#697078" stroke-width="1" opacity=".65"/>'
for i,(x,y,r,label) in enumerate(nodes):
 body+=f'<circle cx="{x}" cy="{y}" r="{r*2.2}" fill="none" stroke="{RED if i<5 else WHITE}" opacity=".27"/><circle cx="{x}" cy="{y}" r="{r}" fill="{RED if i<5 else WHITE}"/>'
 body+=text(x,y-24,label,12,WHITE,'bold','middle')
# Small orbital nodes echo the graph view without pretending they are metrics.
import math
for hub in (1,2,3,4):
 hx,hy,*_=nodes[hub]
 for k in range(26):
  angle=2*math.pi*k/26
  radius=37+(k%3)*5
  x=hx+radius*math.cos(angle);y=hy+radius*math.sin(angle)
  body+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.5" fill="{WHITE}" opacity=".72"/>'
  if k%6==0:body+=f'<path d="M{hx} {hy}L{x:.1f} {y:.1f}" stroke="{WHITE}" stroke-opacity=".18"/>'
put('network.svg',1000,600,body)
# Honest placeholders are replaced with real charts on the first workflow run.
L=A/'live';L.mkdir(exist_ok=True)
for key,title in [('languages','Languages'),('timeline','Contribution timeline'),('radar','Language reach'),('area','Weekly activity'),('sankey','Project language flow'),('stars','Stars across my repositories')]:
 (L/(key+'.svg')).write_text(svg(480 if key not in ('timeline','area','sankey') else 1000,290,f'<rect width="100%" height="100%" rx="16" fill="{PANEL}"/>{text(24,48,title,22,WHITE,"bold")}{text(24,150,"Live chart appears after the first GitHub Actions run",14,MUTED)}'))
contrib=[('wayvibes','Wayvibes','Typing-sound runtime for Wayland'),('monkeytype','Monkeytype','Added 14 mechanical soundpacks'),('spaces','Omarchy Spaces','Contributed to the desktop plugin')]
for key,name,desc in contrib:
 put('contrib-'+key+'.svg',330,126,f'''<rect x="1" y="1" width="328" height="124" rx="14" fill="{PANEL}" stroke="#50565d"/><circle cx="28" cy="30" r="5" fill="{RED}"/>{text(44,37,name,19,WHITE,'bold')}{text(20,77,desc,12,MUTED)}<path d="M283 97h26m-7-7 7 7-7 7" fill="none" stroke="{RED}" stroke-width="2"/>''')
put('omarchy.svg',60,60,f'''<rect width="60" height="60" rx="12" fill="{PANEL}"/><circle cx="30" cy="30" r="17" fill="none" stroke="{WHITE}" stroke-width="6"/><path d="M17 42L43 18" stroke="{RED}" stroke-width="5"/>''')
# A local red preview remains visible until the scheduled workflow generates the real snake.
put('live/snake.svg',1000,150,f'''<rect width="1000" height="150" fill="{BG}"/><g fill="{WHITE}">'''+''.join(f'<rect x="{20+i*20}" y="{30+j*20}" width="13" height="13" rx="3" opacity=".75"/>' for i in range(48) for j in range(5) if (i*7+j*13)%8<3)+f'''</g><g fill="{RED}"><rect x="368" y="70" width="13" height="13" rx="3"/><rect x="388" y="70" width="13" height="13" rx="3"/><rect x="408" y="70" width="13" height="13" rx="3"/><rect x="428" y="70" width="13" height="13" rx="3"/><circle cx="438" cy="74" r="1.5" fill="{WHITE}"/></g>''')
