#!/usr/bin/env python3
"""Rebuild local GitHub assets. Python 3.10+; pip install Pillow."""
from pathlib import Path
from html import escape
import math, random
from PIL import Image, ImageDraw, ImageFont
ROOT=Path(__file__).resolve().parents[1]; ASSETS=ROOT/'assets'; ASSETS.mkdir(exist_ok=True)
THEMES={
 'light':dict(bg='#f8faf8',panel='#fcfdfc',fg='#202923',muted='#626f67',line='#d1dbd3',accent='#326849',soft='#eef4ef',node='#f6f9f6',faint='#92a89a'),
 'dark':dict(bg='#171b19',panel='#1b201d',fg='#e2e8e3',muted='#a0afa5',line='#37443c',accent='#a1c8ac',soft='#202b24',node='#1d2520',faint='#658272')}
DATA={
'en':dict(sub='Human. Curious by nature. Builder by choice.',rows=[('Experience','25+ years and counting'),('Core','Technology'),('Driving force','Strategy to move forward'),('Research','Artificial Intelligence since 2012, long before the hype.'),('Stack','C++, Java, .NET, Python, Rust…'),('Runtime','Continuous evolution'),('Purpose','Creating meaningful impact'),('Status','Never done. Always becoming.')],stack='Beyond a list of languages. Beyond syntax. It’s about meaning.',core=('TECHNOLOGY','My core'),nodes=[('Strategy','Direction'),('Intelligence','Understanding'),('Leadership','Amplification'),('Engineering','Creation'),('Innovation','Evolution'),('Philosophy','Meaning')],note='Everything begins with a connection.',manifesto=[('Technology','is my core.'),('Strategy','is the force that moves me forward.'),('Intelligence','is how I navigate complexity.'),('Leadership','is how I amplify impact.'),('Curiosity','is why I never stop.'),('Meaning','is what connects it all.')],meaning='Meaning is what connects it all.',status='Never done. Always becoming.'),
'pt':dict(sub='Humano. Curioso por natureza. Construtor por escolha.',rows=[('Experiência','Mais de 25 anos e contando'),('Núcleo','Tecnologia'),('Força motriz','Estratégia para avançar'),('Pesquisa','Inteligência Artificial desde 2012, muito antes do hype.'),('Stack','C++, Java, .NET, Python, Rust…'),('Runtime','Evolução contínua'),('Propósito','Criar impacto com significado'),('Status','Sempre em construção. Sempre evoluindo.')],stack='Além de uma lista de linguagens. Além da sintaxe. É sobre significado.',core=('TECNOLOGIA','Meu núcleo'),nodes=[('Estratégia','Direção'),('Inteligência','Compreensão'),('Liderança','Amplificação'),('Engenharia','Criação'),('Inovação','Evolução'),('Filosofia','Significado')],note='Tudo começa com uma conexão.',manifesto=[('Tecnologia','é meu núcleo.'),('Estratégia','é a força que me impulsiona.'),('Inteligência','é como navego pela complexidade.'),('Liderança','é como amplifico meu impacto.'),('Curiosidade','é por que nunca paro.'),('Significado','é o que conecta tudo.')],meaning='Significado é o que conecta tudo.',status='Sempre em construção. Sempre evoluindo.')}
ICONS={
'calendar':'<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M7 2v6m10-6v6M3 11h18"/>',
'layers':'<path d="m12 3 10 5-10 5L2 8Zm-10 9 10 5 10-5M2 16l10 5 10-5"/>',
'compass':'<circle cx="12" cy="12" r="9"/><path d="m16 8-3 5-5 3 3-5Z"/>',
'flask':'<path d="M9 3h6m-5 0v7l-6 9q-1 2 2 2h12q3 0 2-2l-6-9V3M7 15h10"/>',
'code':'<path d="m8 6-6 6 6 6m8-12 6 6-6 6m-2-15-4 18"/>',
'refresh':'<path d="M20 10a8 8 0 0 0-14-5L3 8m0-5v5h5M4 14a8 8 0 0 0 14 5l3-3m0 5v-5h-5"/>',
'target':'<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
'infinity':'<path d="M12 12c-4-8-10-6-10 0s6 8 10 0 10-8 10 0-6 8-10 0Z"/>',
'people':'<circle cx="12" cy="7" r="3"/><path d="M6 21v-3a6 6 0 0 1 12 0v3M4 5a3 3 0 0 0 0 6m16-6a3 3 0 0 1 0 6M2 18v-2a4 4 0 0 1 3-4m14 0a4 4 0 0 1 3 4v2"/>',
'bulb':'<path d="M8 15a7 7 0 1 1 8 0c-2 1-2 3-2 4h-4c0-1 0-3-2-4Zm2 7h4"/>',
'leaf':'<path d="M4 20C1 7 12 3 21 3c0 13-7 19-17 17Zm0 0L17 7"/>',
'brain':'<path d="M12 5C10 0 4 3 5 7c-5 1-5 7-1 8-1 4 4 7 8 4V5Zm0 0c2-5 8-2 7 2 5 1 5 7 1 8 1 4-4 7-8 4M5 7l3 2m-4 6 4-1m11-7-3 2m4 6-4-1"/>'}
PROMPT='eu@richerland.com.br ~ % '

def profile(lang,theme):
 d=DATA[lang]; c=THEMES[theme]; fg=c['fg']; muted=c['muted']; accent=c['accent']; line=c['line']; out=[]
 def add(s):out.append(s)
 def txt(x,y,s,size=16,color=fg,weight=400,anchor='start',mono=False,extra=''):
  font='DejaVu Sans Mono, monospace' if mono else 'DejaVu Sans, sans-serif'
  add(f'<text x="{x}" y="{y}" fill="{color}" font-family="{font}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" {extra}>{escape(s)}</text>')
 def ln(x,y,x2,y2,col=line,extra=''):add(f'<path d="M{x} {y}L{x2} {y2}" stroke="{col}" fill="none" {extra}/>')
 def icon(name,x,y,scale=1,col=muted):add(f'<g transform="translate({x} {y}) scale({scale})" stroke="{col}" stroke-width="1.4" fill="none" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</g>')
 def prompt(x,y,cmd):
  add(f'<text x="{x}" y="{y}" font-family="DejaVu Sans Mono,monospace" font-size="15" fill="{accent}">{escape(PROMPT)}<tspan fill="{fg}">{escape(cmd)}</tspan></text>')
 add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 700" width="1120" height="700" role="img" aria-labelledby="title desc"><title id="title">Richerland — Human Operating System</title><desc id="desc">{escape(d["sub"])} {escape(d["rows"][3][1])}</desc><rect x="1" y="1" width="1118" height="698" rx="13" fill="{c["bg"]}" stroke="{line}"/>')
 for x in [22,36,50]:add(f'<circle cx="{x}" cy="23" r="4" fill="none" stroke="{c["faint"]}"/>')
 txt(71,28,'richerland / README',13,muted,mono=True);txt(1093,28,'zsh — human@system',13,muted,anchor='end',mono=True);ln(1,44,1119,44)
 prompt(27,73,'whoami');txt(26,123,'RICHERLAND',37,fg,600,extra='letter-spacing="7"');ln(28,137,64,137,accent,extra='stroke-width="2"');txt(27,161,d['sub'],16,muted);ln(26,179,595,179)
 prompt(27,205,'system --info')
 ys=[239,276,313,350,406,472,509,546]; icons=['calendar','layers','compass','flask','code','refresh','target','infinity']
 for i,((label,value),y,ic) in enumerate(zip(d['rows'],ys,icons)):
  icon(ic,28,y-17,.76);txt(57,y,label,14,muted);ln(176,y-18,176,y+5)
  if i==3:
   parts=value.split(', ',1);txt(191,y,parts[0]+',',15);txt(191,y+20,parts[1],15)
  elif i==4:
   txt(191,y,value,16); a,b=d['stack'].rsplit('. ',1);txt(191,y+19,a+'.',12,muted,extra='font-style="italic"');txt(191,y+35,b,12,muted,extra='font-style="italic"')
  else:txt(191,y,value,15)
  if i<7:
   sep=454 if i==4 else (y+ys[i+1])/2+1;ln(27,sep,595,sep)
 ln(617,61,617,555)
 prompt(642,73,'mind --graph')
 cx,cy=866,308; positions=[(866,137),(1014,222),(1014,394),(866,479),(718,394),(718,222)];
 add(f'<circle cx="{cx}" cy="{cy}" r="171" fill="none" stroke="{line}" stroke-dasharray="3 5"/><circle cx="{cx}" cy="{cy}" r="83" fill="none" stroke="{c["faint"]}" stroke-dasharray="2 5"/>')
 for i,(x,y) in enumerate(positions):
  ln(cx,cy,x,y,c['faint']);ln(x,y,*positions[(i+1)%6],c['faint']);ln(x,y,*positions[(i+2)%6],line,extra='stroke-dasharray="3 6"')
 add(f'<circle cx="{cx}" cy="{cy}" r="72" fill="{c["soft"]}" stroke="{accent}" stroke-width="1.4"/>');icon('layers',cx-13,cy-43,1.08,accent);txt(cx,cy+7,d['core'][0],16,fg,600,'middle');txt(cx,cy+28,d['core'][1],13,muted,anchor='middle')
 for (x,y),(label,sub),ic in zip(positions,d['nodes'],['compass','brain','people','code','bulb','leaf']):
  add(f'<circle cx="{x}" cy="{y}" r="55" fill="{c["node"]}" stroke="{c["faint"]}"/>');icon(ic,x-10,y-33,.84,accent);txt(x,y+3,label,14,fg,500,'middle');txt(x,y+20,sub,11,muted,anchor='middle')
 txt(cx,550,d['note'],13,muted,anchor='middle',extra='font-style="italic"')
 ln(27,568,1093,568);prompt(27,592,'cat manifesto.md');ln(29,605,29,675,accent,extra='stroke-width="2"')
 for i,(a,b) in enumerate(d['manifesto']):
  x=45+(i%2)*535;y=620+(i//2)*24
  add(f'<text x="{x}" y="{y}" fill="{fg}" font-family="DejaVu Sans,sans-serif" font-size="15"><tspan font-weight="600">{escape(a)}</tspan> {escape(b)}</text>')
 add('</svg>');(ASSETS/f'profile.{lang}.{theme}.svg').write_text('\n'.join(out),encoding='utf-8')

# Raster animation uses a limited palette and original ASCII simulations, not the real programs.
def font(size):
 for name in ['DejaVuSansMono.ttf','/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf','/System/Library/Fonts/Menlo.ttc','C:/Windows/Fonts/consola.ttf']:
  try:return ImageFont.truetype(name,size)
  except OSError:pass
 return ImageFont.load_default(size=size)
F=font(14); SMALL=font(12); TITLE=font(15)
W,H=1120,248; COLS=99; ROWS=10; DX=10.8; DY=15; FPS=8

def playground(lang,theme):
 c=THEMES[theme]; d=DATA[lang]; rng=random.Random(739); frames=[]
 cmds=['sl','aafire','pipes.sh','cbonsai',f'echo "{d["meaning"]}" | nms','sudo stop_learning']
 def frame(cmd,t,stage,idx,fire):
  im=Image.new('RGB',(W,H),c['bg']); p=ImageDraw.Draw(im)
  p.rounded_rectangle((1,1,W-2,H-2),radius=12,fill=c['panel'],outline=c['line']);p.line((1,36,W-2,36),fill=c['line']);p.line((1,218,W-2,218),fill=c['line'])
  p.text((16,9),'>_  The Playground',font=TITLE,fill=c['fg']);p.text((W-190,10),'●  UNIX nostalgia',font=SMALL,fill=c['accent'])
  p.text((16,45),PROMPT,font=F,fill=c['accent']);px=16+p.textlength(PROMPT,font=F);p.text((px,45),cmd,font=F,fill=c['fg']);
  if int(t*2)%2==0:p.text((px+p.textlength(cmd,font=F)+2,45),'▌',font=F,fill=c['accent'])
  def put(x,y,s,dim=False):
   if 0<=y<ROWS:p.text((16+x*DX,67+y*DY),s,font=F,fill=c['muted'] if dim else c['accent'])
  status='shell ready' if lang=='en' else 'terminal pronto'
  if stage=='run':
   status=('running ' if lang=='en' else 'executando ')+['sl','aafire','pipes.sh','cbonsai','nms','sudo'][idx]
   if idx==0:
    art=['               (@@)  ( )  (@)','           ( )   (@)  ( )','          ____','      ___|    |___       ______________',' ____/     __     \\____|              |','|         |  |         |    RUNTIME   |','|___O_____O__O_____O___|__O________O___|','    \\_/   \\_/      \\_/   \\_/      \\_/']
    x=int(COLS-t*25)
    for y,s in enumerate(art):put(x,y,s)
    put(0,8,'_'*98,True)
   elif idx==1:
    chars=' .,:;irsXA253hMHGS#9B&@'
    for x in range(COLS):fire[-1][x]=rng.uniform(.7,1) if rng.random()>.15 else 0
    for y in range(ROWS-1):
     for x in range(COLS):fire[y][x]=max(0,(fire[y+1][(x-1)%COLS]+2*fire[y+1][x]+fire[y+1][(x+1)%COLS])/4-rng.uniform(.015,.08))
    for y,row in enumerate(fire):put(0,y,''.join(chars[int(v*(len(chars)-1))] for v in row),y<4)
   elif idx==2:
    for k,points in enumerate([[(1,2),(23,2),(23,7),(40,7),(40,1),(66,1),(66,8),(96,8)],[(2,8),(12,8),(12,4),(51,4),(51,9),(82,9),(82,0)],[(0,5),(7,5),(7,0),(34,0),(34,9),(73,9),(73,5),(98,5)]]):
     rem=t*27-k*15
     for a,b in zip(points,points[1:]):
      if rem<=0:break
      n=abs(a[0]-b[0])+abs(a[1]-b[1]);f=min(1,rem/n);x=a[0]+(b[0]-a[0])*f;y=a[1]+(b[1]-a[1])*f
      p.line((16+a[0]*DX,75+a[1]*DY,16+x*DX,75+y*DY),fill=c['accent'] if k==0 else c['faint'],width=2);rem-=n
   elif idx==3:
    art=['                       .  . * .  .','              . * .   .\\|/ .   . * .','          . * . \\ .  --*--   . / . * .','             \\ . \\    |    / . /','               \\  \\  /|\\  /  /','                \\  \\/ | \\/  /','                 \\    /|    /','                    \\/ |\\/','                       ||','                [____________]']
    n=min(len(art),int(t*2)+1)
    for y,s in enumerate(art):
     if y>=len(art)-n:put(32,y,s)
    put(1,1,'continuous evolution' if lang=='en' else 'evolucao continua',True)
   elif idx==4:
    msg=d['meaning'];n=int(t*8);noise='ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789#@%';s=''.join(ch if i<n or ch==' ' else rng.choice(noise) for i,ch in enumerate(msg));put((COLS-len(s))//2,4,s);put(2,8,'[ resolved ]' if n>=len(msg) else '[ decoding ]',True)
   elif idx==5:
    if t>.35:put(1,1,'sudo: stop_learning: command not found')
    if t>1.5:put(1,4,PROMPT+'echo $STATUS',True)
    if t>2.6:put(1,6,d['status'])
  elif stage=='end':
   put(0,1,'[ exit status 127 ]' if idx==5 else ('[ exit status 0 ]' if idx in (0,4) else '^C'),True);put(0,3,PROMPT+'▌');status='process exited' if lang=='en' else 'processo encerrado'
  p.text((16,226),'● '+status,font=SMALL,fill=c['muted']);p.text((W-15,226),'sl / aafire / pipes / bonsai / nms',font=SMALL,fill=c['muted'],anchor='ra')
  return im
 durations=[5.5,5,5,5.5,5.5,4.5]
 for idx,cmd in enumerate(cmds):
  fire=[[0.]*COLS for _ in range(ROWS)]
  typing=max(5,math.ceil(len(cmd)/2)+3)
  for i in range(typing):frames.append(frame(cmd[:max(0,(i-2)*2)],i/FPS,'type',idx,fire))
  for i in range(round(durations[idx]*FPS)):frames.append(frame(cmd,i/FPS,'run',idx,fire))
  for i in range(10):frames.append(frame(cmd,i/FPS,'end',idx,fire))
 # Use one palette for all frames to keep compressed deltas small.
 palette=Image.new('RGB',(256,1));colors=list(c.values());from PIL import ImageColor
 rgb=[ImageColor.getrgb(col) for col in colors]
 # Add intermediate tones for antialiased text.
 for a in rgb[:]:
  for b in [ImageColor.getrgb(c['panel']),ImageColor.getrgb(c['bg'])]:
   for k in range(1,12):rgb.append(tuple(round(x+(y-x)*k/12) for x,y in zip(a,b)))
 rgb=(rgb+[(0,0,0)]*256)[:256];palette.putdata(rgb);pal=palette.quantize(colors=256)
 indexed=[f.quantize(palette=pal,dither=Image.Dither.NONE) for f in frames]
 indexed[0].save(ASSETS/f'playground.{lang}.{theme}.gif',save_all=True,append_images=indexed[1:],duration=125,loop=0,optimize=True,disposal=1)
 frames[25].save(ASSETS/f'playground.{lang}.{theme}.png',optimize=True)
 print(lang,theme,len(frames),'frames')

if __name__=='__main__':
 for lang in DATA:
  for theme in THEMES:
   profile(lang,theme);playground(lang,theme)
