from PIL import Image, ImageDraw, ImageFont
import random, math, os
W,H=900,600; base='/mnt/data/STARFALL/prints'; os.makedirs(base,exist_ok=True)
random.seed(4)
try: f='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; fb='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
except: f=fb=None
font=lambda sz,b=False: ImageFont.truetype(fb if b else f,sz) if f else ImageFont.load_default()
navy=(8,12,32); cyan=(71,220,255); white=(238,244,255); pink=(255,93,156); gold=(255,205,90); green=(104,255,174); red=(255,80,80)
def make():
 im=Image.new('RGB',(W,H),navy); d=ImageDraw.Draw(im)
 for i in range(130):
  x=random.randrange(W); y=random.randrange(H); r=random.choice([1,1,2]); d.ellipse((x-r,y-r,x+r,y+r),fill=(95,119,169))
 return im,d
def centered(d,s,y,ft,color):
 b=d.textbbox((0,0),s,font=ft); d.text(((W-(b[2]-b[0]))//2,y),s,font=ft,fill=color)
def ship(d,x,y):
 d.polygon([(x,y-24),(x-18,y+17),(x,y+8),(x+18,y+17)],fill=cyan,outline=white); d.ellipse((x-5,y-8,x+5,y+2),fill=(25,70,130)); d.polygon([(x-7,y+15),(x,y+32),(x+7,y+15)],fill=gold)
im,d=make(); centered(d,'STARFALL',145,font(58,True),cyan); centered(d,'SOBREVIVENCIA ESPACIAL',220,font(24),white); ship(d,450,310); centered(d,'WASD ou SETAS  -  MOVIMENTAR',395,font(18),white); centered(d,'ESPACO  -  DISPARAR',425,font(18),white); centered(d,'Destrua asteroides e sobreviva!',465,font(18),gold); centered(d,'ENTER  -  INICIAR',520,font(24,True),green); im.save(base+'/01_menu.png')
im,d=make(); ship(d,450,510)
for x,y,r in [(200,160,28),(300,240,20),(650,120,32),(760,330,25),(540,290,19),(120,410,33)]:
 d.ellipse((x-r,y-r,x+r,y+r),fill=(117,132,158)); d.ellipse((x-r*.3,y-r*.2,x-r*.3+r*.2,y-r*.2+r*.2),fill=(70,82,110))
for x,y in [(450,400),(450,320),(300,460)]:d.rounded_rectangle((x-3,y-8,x+3,y+8),radius=3,fill=gold)
d.text((25,15),'PONTOS: 80/150',font=font(18),fill=white); d.text((760,15),'VIDAS: 2',font=font(18),fill=pink); im.save(base+'/02_jogabilidade.png')
im,d=make(); centered(d,'MISSAO CONCLUIDA!',205,font(48,True),green); centered(d,'Pontuacao: 150',300,font(26),white); centered(d,'Voce alcancou a meta!',355,font(20),white); centered(d,'R - JOGAR NOVAMENTE     ESC - MENU',440,font(18),cyan); im.save(base+'/03_vitoria.png')
im,d=make(); centered(d,'FIM DE JOGO',205,font(48,True),red); centered(d,'Pontuacao: 60',300,font(26),white); centered(d,'Sua nave foi atingida demais.',355,font(20),white); centered(d,'R - JOGAR NOVAMENTE     ESC - MENU',440,font(18),cyan); im.save(base+'/04_derrota.png')
