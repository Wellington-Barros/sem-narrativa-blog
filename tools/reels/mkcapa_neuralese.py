from PIL import Image, ImageDraw, ImageFont
import math, sys
BASE='/home/claude/sem-narrativa-blog'
OUT=BASE+'/src/assets/capa-ias-linguagem-neuralese.jpg'
PREV=sys.argv[1] if len(sys.argv)>1 else None
ref=Image.open(BASE+'/src/assets/capa-voto-nulo-e-em-branco.jpg').convert('RGB')
W,H=1200,600
top=ref.getpixel((10,8)); mid=ref.getpixel((10,300)); bot=ref.getpixel((10,592))
box=ref.getpixel((66,300))
im=Image.new('RGB',(W,H)); px=im.load()
def lerp(a,b,t): return tuple(int(a[i]*(1-t)+b[i]*t) for i in range(3))
for y in range(H):
    t=y/(H-1)
    c=lerp(top,mid,t/0.6) if t<0.6 else lerp(mid,bot,(t-0.6)/0.4)
    for x in range(W): px[x,y]=c
im.paste(ref.crop((62,50,380,100)),(62,50))
d=ImageDraw.Draw(im,'RGBA')
X0=606
for y in range(H):
    t=y/H
    d.line([(X0,y),(W,y)],fill=(int(18+30*t),int(14+8*t),int(46+60*t),255))
F='/usr/share/fonts/opentype/inter/'
bold=lambda s: ImageFont.truetype(F+'Inter-Bold.otf',s)
med=lambda s: ImageFont.truetype(F+'Inter-Medium.otf',s)
white=(255,255,255); amber=(246,184,72)
d.text((650,64),'O ALERTA DO NEURALESE, ITEM POR ITEM',font=med(17),fill=(200,200,225))
red=(210,73,63); grn=(46,158,91); orn=(208,138,28); blu=(96,140,232)
rows=[('Alerta do presidente da Microsoft','Texto publicado em 8 de dezembro','VERDADEIRO',grn),
      ('IAs trocando números, não palavras','Estudado por pesquisadores desde 2017','DOCUMENTADO',grn),
      ('Sistema onde isso aconteceu','O texto não aponta nenhum nem cita estudos','NÃO CITADO',orn),
      ('Já acontece em produtos em uso','Estudos só mostram situações de pesquisa','SEM PROVA',orn),
      ('Lei de segurança de IA nos EUA','Smith pede aprovação no 1º semestre de 2027','PEDIDO POLÍTICO',blu)]
y=118
mx=0
for t,txt,tag,col in rows:
    d.ellipse([650,y+6,664,y+20],fill=col+(255,))
    d.text((680,y),t,font=bold(19),fill=white)
    d.text((680,y+28),txt,font=med(15),fill=(205,205,225))
    mx=max(mx,d.textbbox((680,y),t,font=bold(19))[2],d.textbbox((680,y+28),txt,font=med(15))[2])
    tf=bold(12)
    tb=d.textbbox((0,0),tag,font=tf)
    tw=tb[2]-tb[0]+16
    tx=W-40-tw
    bg=tuple(int(c*0.35) for c in col)
    d.rounded_rectangle([tx,y-22,tx+tw,y],radius=6,fill=bg+(255,))
    d.text((tx+8,y-20-tb[1]+2),tag,font=tf,fill=col)
    y+=80
d.text((72,150),'IAs numa língua secreta?',font=bold(40),fill=white)
tw1=d.textbbox((72,150),'IAs numa língua secreta?',font=bold(40))[2]
f=bold(35); t='fato ou narrativa?'
bb=d.textbbox((0,0),t,font=f)
bx0,by0=62,222; bx1,by1=bx0+bb[2]-bb[0]+34,by0+78
d.rectangle([bx0,by0,bx1,by1],fill=box)
d.text((bx0+17,by0+4-bb[1]+8),t,font=f,fill=white)
lw=0
for i,s2 in enumerate(['O que o presidente da Microsoft','disse, o que falta provar e quais','interesses estão em jogo.']):
    d.text((72,340+i*42),s2,font=med(30),fill=(235,235,245))
    lw=max(lw,d.textbbox((72,340+i*42),s2,font=med(30))[2])
print('larguras: titulo',tw1,'linhas',lw,'painel',mx)
ov=Image.new('RGBA',(W,H),(0,0,0,0)); od=ImageDraw.Draw(ov)
pts=[(x,560+14*math.sin(x/190.0)+7*math.sin(x/70.0)) for x in range(0,W+1,4)]
od.polygon(pts+[(W,H),(0,H)],fill=(124,76,214,235))
im=Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB')
im.save(OUT,quality=92)
if PREV: im.save(PREV)
print(im.size,bx1)
