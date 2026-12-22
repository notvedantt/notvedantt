"""Refresh GitHub profile cards with Python 3.10+ (standard library only)."""
from pathlib import Path
from html import escape
from datetime import date, timedelta
import argparse, json, re, textwrap, urllib.request

root=Path(__file__).resolve().parents[1]
config=json.loads((root/'profile.json').read_text(encoding='utf-8-sig'))
user=config['handle']
assert re.fullmatch(r'[a-zA-Z0-9-]+',user)
assets=root/'assets'
green='#64ed9f'
white='#f0f4ff'
muted='#adb8cb'
def calendar(raw):
    cells=dict(re.findall(r'data-date="([0-9-]+)"[^>]*?\bid="(contribution-day-component-[^"]+)"',raw))
    tips=dict(re.findall(r'for="(contribution-day-component-[^"]+)"[^>]*>\s*(No|[0-9,]+) contributions? on ',raw))
    end=date.fromisoformat(max(cells))
    # Reject incomplete responses instead of writing misleading zeros.
    counts=[]
    for i in range(364,-1,-1):
        key=cells[(end-timedelta(days=i)).isoformat()]
        n=tips[key]
        counts.append(0 if n=='No' else int(n.replace(',','')))
    return {'end':end.isoformat(),'counts':counts}

def box(x,y,w,h,c,r=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>'
def label(x,y,s,size=16,color=white,bold=400,mono=False):
    font='monospace' if mono else 'Arial, sans-serif'
    return f'<text x="{x}" y="{y}" font-family="{font}" font-weight="{bold}" font-size="{size}" fill="{color}">{escape(str(s))}</text>'
# Pixel font for the three section labels.
glyphs=dict(zip('>ABOUTPRJECSIVY',[
'10080402040810','0e11111f111111','1e11111e11111e','0e11111111110e','1111111111110e','1f040404040404','1e11111e101010','1e11111e141211','0702020212120c','1f10101e10101f','0f10101010100f','0f10100e01011e','0e04040404040e','11111111110a04','11110a04040404']))
def heading(x,y,title,k=2):
    return ''.join(box(x+(n*7+j)*k,y+i*k,k,k,green) for n,a in enumerate('> '+title) if a!=' ' for i,b in enumerate(bytes.fromhex(glyphs[a])) for j in range(5) if b & (16>>j))
def save(file,w,h,content,card=True):
    bg=box(0,0,w,h,'#2a3241',16)+box(1,1,w-2,h-2,'#161c26',15) if card else ''
    data=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{bg}{content}</svg>\n'
    (assets/file).write_text(data,encoding='utf-8',newline='\n')

sprites={
'wallet':('#ffc469','#473020',['............','......###...','...###..#...','.##.....#...','############','#..........#','#......#####','#......#..#.','#......#####','#..........#','############','............']),
'radar':('#ff7759','#432630',['....####....','..##....##..','.#.......##.','.#......#.#.','#...##.#...#','#..#.##....#','#..#.##.#..#','#...#..#...#','.#...##...#.','.#........#.','..##....##..','....####....']),
'brain':('#ab91ff','#2f2854',['..##....##..','.#..#..#..#.','.#..#..#..#.','#.###..###.#','#...#..#...#','.##.#..#.##.','#...#..#...#','#.#.#..#.#.#','.##.#..#.##.','..#.#..#.#..','...##..##...','............']),
'chart':('#6ee4b2','#153d3a',['............','.........###','..........##','....##...#.#','...#..#.#...','..#....#..##','.#........##','....##....##','....##.##.##','.##.##.##.##','.##.##.##.##','............']),
'wave':('#65bbff','#193652',['............','......####..','.....##..##.','....##....#.','...###..#...','...##..###..','..###...###.','..####...#..','.######.....','###..###..##','............','###..###..##'])}
def render(history):
    a=heading(32,27,'ABOUT')+label(32,87,config['name'],34,white,700)
    a+=label(32,120,config['bio'],18)+label(32,150,config['focus'],17,muted)
    a+=label(32,189,'@'+user,15,green,400,True)
    # A pixel portrait inspired by the identicon in the reference.
    a+=box(710,43,130,130,white)+box(714,47,122,122,'#202639')+box(718,51,114,114,'#fff6e2')
    for i,row in enumerate(['10101','00000','11011','10101']):
        for j,b in enumerate(row):
            if b=='1':a+=box(730+18*j,72+18*i,18,18,'#e7b478')
    save('profile.svg',880,216,a)
    counts=history['counts']
    best=run=0
    for n in counts:
        run=run+1 if n else 0
        best=max(best,run)
    stats=[(sum(counts),'CONTRIBUTIONS'),(sum(n>0 for n in counts),'ACTIVE DAYS'),(str(best)+'d','BEST STREAK'),(sum(counts[-30:]),'LAST 30 DAYS')]
    a=''
    for i,(v,key) in enumerate(stats):
        x=32+i*218
        if i:a+=box(x-22,22,1,48,'#30394a')
        a+=label(x,44,v,32,white,700,True)+label(x,69,key,14,muted,400,True)
    save('metrics.svg',880,92,a)
    save('projects-title.svg',880,44,heading(2,12,'PROJECTS',3)+box(231,22,645,2,'#283a3a'),False)
    links=[]
    for i,p in enumerate(config['projects']):
        repo=p['repo']
        if not re.fullmatch(r'[\w-]+/[\w.-]+',repo):raise ValueError(repo)
        color,bg,rows=sprites[p['icon']]
        a=box(18,25,84,84,bg,9)
        for y,row in enumerate(rows):
            for x,bit in enumerate(row):
                if bit=='#':a+=box(30+x*5,37+y*5,5,5,color)
        name=repo.split('/')[1]
        a+=label(120,34,name,19,white,700)
        lines=textwrap.wrap(p['description'],36)
        if len(lines)>3:raise ValueError('Shorten project description for '+name)
        for j,s in enumerate(lines):a+=label(120,59+19*j,s,15,muted)
        a+=box(121,116,9,9,color,2)+label(138,125,p['language'],14,white,400,True)
        a+=f'<path d="M397 125l13 -13m-11 0h11v11" stroke="{color}" stroke-width="2" fill="none"/>'
        file=f'project-{i+1}.svg'
        save(file,432,146,a)
        alt=escape(name+' — '+p['description']+' '+p['language'])
        links.append(f'  <a href="https://github.com/{repo}"><img width="49%" src="./assets/{file}" alt="{alt}"></a>')
    end=date.fromisoformat(history['end'])
    start=end-timedelta(days=364)
    a=heading(32,26,'ACTIVITY')+label(32,70,'LAST 365 DAYS',14,muted,400,True)
    a+=label(613,40,'Through '+end.strftime('%d %b %Y'),15,muted,400,True)
    colors=['#252e3c','#115340','#147852','#26ae6c',green]
    offset=(start.weekday()+1)%7
    for i,v in enumerate(counts):
        col,row=divmod(offset+i,7)
        a+=box(32+col*15,91+row*15,12,12,colors[min(v,4)],2)
    a+=label(32,225,'GitHub contributions',14,muted,400,True)+label(647,225,'Less',14,muted,400,True)
    for i,c in enumerate(colors):a+=box(694+i*17,214,12,12,c,2)
    a+=label(786,225,'More',14,muted,400,True)
    save('calendar.svg',880,248,a)
    md=root/'README.md'
    new='\n\n'.join('<p>\n'+'\n'.join(links[i:i+2])+'\n</p>' for i in range(0,len(links),2))
    old=md.read_text(encoding='utf-8-sig')
    left,right='<!-- projects -->','<!-- /projects -->'
    before,rest=old.split(left)
    _,after=rest.split(right)
    md.write_text(before+left+'\n'+new+'\n'+right+after,encoding='utf-8',newline='\n')
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--refresh',action='store_true')
    parser.add_argument('--html',type=Path)
    args=parser.parse_args()
    cache=root/'scripts'/'activity.json'
    if args.refresh or args.html:
        if args.html:
            raw=args.html.read_text(encoding='utf8')
        else:
            request=urllib.request.Request(f'https://github.com/users/{user}/contributions',headers={'Accept-Language':'en-US','User-Agent':'GitHub-profile-calendar'})
            with urllib.request.urlopen(request,timeout=25) as response:
                raw=response.read().decode()
        history=calendar(raw)
        cache.write_text(json.dumps(history)+'\n',encoding='utf8',newline='\n')
    else:
        history=json.loads(cache.read_text())
    render(history)
    print(history['end'],sum(history['counts']),'contributions')
