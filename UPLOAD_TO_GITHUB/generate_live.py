"""Render profile charts from GitHub's public profile and repository data."""
import json, math, os
from collections import Counter, defaultdict
from datetime import date
from html import escape
from pathlib import Path
from urllib.request import Request, urlopen

USER='mshareef-git'; OUT=Path('assets/live'); OUT.mkdir(parents=True,exist_ok=True)
TOKEN=os.environ['GITHUB_TOKEN']
BG='#252a30'; WHITE='#f2f2f0'; MUTED='#b7bcc2'; RED='#ed2939'; GRID='#535b64'
FONT="'IBM Plex Mono','DejaVu Sans Mono',monospace"
def req(url,data=None):
 headers={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.github+json','User-Agent':'profile-readme'}
 if data is not None: headers['Content-Type']='application/json';data=json.dumps(data).encode()
 with urlopen(Request(url,data=data,headers=headers),timeout=30) as r:return json.load(r)
def svg(w,h,body):return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>\n'
def save(name,w,h,body):(OUT/name).write_text(svg(w,h,body))
def t(x,y,s,size=16,color=WHITE,weight='normal',anchor='start'):
 return f'<text x="{x}" y="{y}" fill="{color}" text-anchor="{anchor}" font-family="{FONT}" font-size="{size}" font-weight="{weight}">{escape(str(s))}</text>'
def base(w,h,title,sub=''):
 return f'<rect width="{w}" height="{h}" rx="16" fill="{BG}"/>{t(24,38,title,20,WHITE,"bold")}{t(24,60,sub,11,MUTED)}'

gql=req('https://api.github.com/graphql',{'query':f'''query {{ user(login: "{USER}") {{ contributionsCollection {{ contributionCalendar {{ totalContributions weeks {{ contributionDays {{ date contributionCount weekday }} }} }} }} }} }}'''})
if gql.get('errors'): raise RuntimeError(gql['errors'])
cal=gql['data']['user']['contributionsCollection']['contributionCalendar']
days=sorted((d for w in cal['weeks'] for d in w['contributionDays']),key=lambda x:x['date'])
repos=[];page=1
while True:
 batch=req(f'https://api.github.com/users/{USER}/repos?per_page=100&page={page}&type=owner')
 repos += [r for r in batch if not r['fork'] and not r['archived']]
 if len(batch)<100:break
 page+=1
langs=Counter();appear=Counter();byrepo={}
for r in repos:
 data=req(r['languages_url']);byrepo[r['name']]=data
 langs.update(data);appear.update(data.keys())
stars=sum(r['stargazers_count'] for r in repos)
# Total stars badge.
save('stars.svg',480,100,base(480,100,'Stars across my repositories')+t(456,69,stars,37,RED,'bold','end'))
# Donut: language bytes, a code composition chart rather than claimed skill level.
top=langs.most_common(5);other=sum(langs.values())-sum(v for _,v in top)
if other:top.append(('Other',other))
colors=[RED,WHITE,'#c9ced2','#9299a0','#69727b','#474f57']
body=base(480,290,'Languages','Code composition across my public repositories')
if not top: body+=t(24,150,'No public repository languages yet',14,MUTED)
else:
 total=sum(v for _,v in top);start=-math.pi/2;cx=120;cy=177;ro=83;ri=53
 for i,(label,v) in enumerate(top):
  end=start+2*math.pi*v/total
  if end-start>2*math.pi-.001:end=start+2*math.pi-.001
  x1=cx+ro*math.cos(start);y1=cy+ro*math.sin(start);x2=cx+ro*math.cos(end);y2=cy+ro*math.sin(end)
  x3=cx+ri*math.cos(end);y3=cy+ri*math.sin(end);x4=cx+ri*math.cos(start);y4=cy+ri*math.sin(start)
  body+=f'<path d="M{x1:.1f} {y1:.1f} A{ro} {ro} 0 {int(end-start>math.pi)} 1 {x2:.1f} {y2:.1f} L{x3:.1f} {y3:.1f} A{ri} {ri} 0 {int(end-start>math.pi)} 0 {x4:.1f} {y4:.1f}Z" fill="{colors[i]}"/>'
  body+=f'<circle cx="255" cy="{97+i*29}" r="5" fill="{colors[i]}"/>'+t(270,102+i*29,f'{label}  {v/total:.0%}',12)
  start=end
body+=t(120,174,'CODE',14,WHITE,'bold','middle')
save('languages.svg',480,290,body)
# Aggregate daily contributions into rolling calendar weeks.
weeks=[]
for w in cal['weeks']:
 ds=w['contributionDays'];weeks.append(sum(d['contributionCount'] for d in ds))
weeks=weeks[-53:];n=max(1,len(weeks));maxv=max([1]+weeks)
body=base(1000,290,'Contribution timeline','Weekly contributions over the last year')
for v in range(5):
 y=246-v*40;body+=f'<path d="M42 {y}H960" stroke="{GRID}" stroke-opacity=".5"/>'
pts=[(42+i*918/max(1,n-1),246-v*166/maxv) for i,v in enumerate(weeks)]
path=' '.join(('M' if i==0 else 'L')+f'{x:.1f},{y:.1f}' for i,(x,y) in enumerate(pts))
body+=f'<path d="{path}" fill="none" stroke="{WHITE}" stroke-width="2.8" stroke-linejoin="round"/>'
for i in range(0,n,8):
 x,y=pts[i];body+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{RED}"/>'
body+=t(42,275,'52 WEEKS AGO',10,MUTED)+t(960,275,'NOW',10,MUTED,'normal','end')
save('timeline.svg',1000,290,body)
# Radar: factual count of repositories that use each language.
items=appear.most_common(6);body=base(480,320,'Language reach','Number of repositories using each language')
if len(items)>=3:
 cx,cy=239,191;rad=93;mx=max(v for _,v in items);m=len(items)
 for ring in (.33,.66,1):
  ps=[(cx+rad*ring*math.cos(-math.pi/2+2*math.pi*i/m),cy+rad*ring*math.sin(-math.pi/2+2*math.pi*i/m)) for i in range(m)]
  body+='<polygon points="'+' '.join(f'{x:.1f},{y:.1f}' for x,y in ps)+f'" fill="none" stroke="{GRID}"/>'
 ps=[]
 for i,(label,v) in enumerate(items):
  a=-math.pi/2+2*math.pi*i/m;x=cx+rad*v/mx*math.cos(a);y=cy+rad*v/mx*math.sin(a);ps.append((x,y))
  lx=cx+(rad+34)*math.cos(a);ly=cy+(rad+34)*math.sin(a);body+=t(lx,ly,label,11,WHITE,'bold','middle')
 body+='<polygon points="'+' '.join(f'{x:.1f},{y:.1f}' for x,y in ps)+f'" fill="{RED}" fill-opacity=".20" stroke="{RED}" stroke-width="2"/>'
 for x,y in ps:body+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{WHITE}"/>'
else:body+=t(24,160,'Waiting for language data',14,MUTED)
save('radar.svg',480,320,body)
# Stacked area: each weekday's share of contributions per week.
series=[]
for w in cal['weeks'][-53:]:
 row=[0]*7
 for d in w['contributionDays']: row[d['weekday']]=d['contributionCount']
 series.append(row)
body=base(1000,320,'Weekly rhythm','Daily contributions stacked within each week')
maxstack=max([1]+[sum(row) for row in series]);n=len(series);palette=['#fafafa','#d5d9dc','#acb3ba','#808a93','#5e6872','#ed2939','#a71d2a']
for k in range(7):
 upper=[];lower=[]
 for i,row in enumerate(series):
  x=42+i*918/max(1,n-1);lo=sum(row[:k]);hi=lo+row[k]
  lower.append((x,264-lo*174/maxstack));upper.append((x,264-hi*174/maxstack))
 pts=upper+list(reversed(lower));body+='<polygon points="'+' '.join(f'{x:.1f},{y:.1f}' for x,y in pts)+f'" fill="{palette[k]}" opacity=".9"/>'
body+=t(42,301,'52 WEEKS AGO',10,MUTED)+t(960,301,'NOW',10,MUTED,'normal','end')
save('area.svg',1000,320,body)
# Sankey-style flow of code languages in the three featured projects.
featured=['omavibes','Indian-Crime-Analytics','nlp-web-app'];allkeys=Counter()
for name in featured:allkeys.update(byrepo.get(name,{}))
right=[k for k,_ in allkeys.most_common(5)]
body=base(1000,330,'Project language flow','Featured repositories connected to the languages in their code')
leftY=[112,192,272];rightY=[98+i*48 for i in range(len(right))]
for i,name in enumerate(featured):
 data=byrepo.get(name,{});s=sum(data.values()) or 1
 for j,lang in enumerate(right):
  if lang not in data:continue
  width=2+17*data[lang]/s
  body+=f'<path d="M222 {leftY[i]} C450 {leftY[i]}, 530 {rightY[j]}, 760 {rightY[j]}" fill="none" stroke="{RED if i==0 else WHITE}" stroke-opacity=".5" stroke-width="{width:.1f}"/>'
 body+=f'<circle cx="222" cy="{leftY[i]}" r="6" fill="{RED}"/>'+t(20,leftY[i]+5,name,13)
for j,lang in enumerate(right):body+=f'<circle cx="760" cy="{rightY[j]}" r="6" fill="{WHITE}"/>'+t(780,rightY[j]+5,lang,13)
save('sankey.svg',1000,330,body)
print('Rendered live charts from',len(repos),'public repositories and',len(days),'contribution days')
