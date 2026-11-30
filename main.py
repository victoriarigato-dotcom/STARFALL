"""STARFALL - jogo arcade 2D original para atividade de Linguagem de Programacao Aplicada."""
import pygame, random, math, sys

WIDTH, HEIGHT = 900, 600
FPS = 60
TARGET_SCORE = 150

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('STARFALL | Sobrevivencia Espacial')
clock = pygame.time.Clock()
font = pygame.font.SysFont('consolas', 24)
small = pygame.font.SysFont('consolas', 18)
big = pygame.font.SysFont('consolas', 58, bold=True)

NAVY=(8,12,32); WHITE=(238,244,255); CYAN=(71,220,255); PINK=(255,93,156); GOLD=(255,205,90); RED=(255,80,80); GREEN=(104,255,174)

stars=[(random.randrange(WIDTH),random.randrange(HEIGHT),random.choice([1,1,2])) for _ in range(100)]

def draw_stars():
    screen.fill(NAVY)
    for x,y,r in stars:
        pygame.draw.circle(screen,(95,119,169),(x,y),r)

def text(s, f, color, center):
    surf=f.render(s,True,color); screen.blit(surf,surf.get_rect(center=center))

def player_shape(x,y):
    pts=[(x,y-22),(x-16,y+16),(x,y+8),(x+16,y+16)]
    pygame.draw.polygon(screen,CYAN,pts); pygame.draw.polygon(screen,WHITE,pts,2)
    pygame.draw.circle(screen,(25,70,130),(int(x),int(y-3)),5)
    pygame.draw.polygon(screen,GOLD,[(x-7,y+14),(x,y+28+random.randint(-2,2)),(x+7,y+14)])

def draw_menu():
    draw_stars(); text('STARFALL',big,CYAN,(WIDTH//2,175)); text('SOBREVIVENCIA ESPACIAL',font,WHITE,(WIDTH//2,235))
    player_shape(450,310)
    text('WASD ou SETAS  -  MOVIMENTAR',small,WHITE,(WIDTH//2,405))
    text('ESPACO  -  DISPARAR',small,WHITE,(WIDTH//2,435))
    text('Destrua asteroides e sobreviva!',small,GOLD,(WIDTH//2,475))
    text('ENTER  -  INICIAR',font,GREEN,(WIDTH//2,530))
    pygame.display.flip()

def game_over(won, score):
    draw_stars(); text('MISSAO CONCLUIDA!' if won else 'FIM DE JOGO',big,GREEN if won else RED,(WIDTH//2,220))
    text(f'Pontuacao: {score}',font,WHITE,(WIDTH//2,310))
    text('Voce alcancou a meta!' if won else 'Sua nave foi atingida demais.',small,WHITE,(WIDTH//2,365))
    text('R  -  JOGAR NOVAMENTE     ESC  -  MENU',small,CYAN,(WIDTH//2,450)); pygame.display.flip()

class Asteroid:
    def __init__(self):
        self.x=random.randrange(30,WIDTH-30); self.y=-30; self.r=random.randrange(16,34); self.speed=random.uniform(1.4,3.0)
    def update(self): self.y+=self.speed
    def draw(self):
        pygame.draw.circle(screen,(117,132,158),(int(self.x),int(self.y)),self.r)
        pygame.draw.circle(screen,(70,82,110),(int(self.x-self.r*.25),int(self.y-self.r*.2)),max(3,self.r//5))
        pygame.draw.circle(screen,(180,194,215),(int(self.x+self.r*.3),int(self.y+self.r*.2)),max(2,self.r//7))

class Bullet:
    def __init__(self,x,y): self.x=x; self.y=y
    def update(self): self.y-=8
    def draw(self): pygame.draw.rect(screen,GOLD,(self.x-3,self.y-8,6,14),border_radius=3)

def run_game():
    px,py=WIDTH//2,HEIGHT-75; lives=3; score=0; asteroids=[]; bullets=[]; spawn=0; cooldown=0; game_state='play'
    while game_state=='play':
        dt=clock.tick(FPS)
        for ev in pygame.event.get():
            if ev.type==pygame.QUIT: return 'quit'
        keys=pygame.key.get_pressed(); speed=5
        if keys[pygame.K_LEFT] or keys[pygame.K_a]: px-=speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]: px+=speed
        if keys[pygame.K_UP] or keys[pygame.K_w]: py-=speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]: py+=speed
        px=max(22,min(WIDTH-22,px)); py=max(45,min(HEIGHT-40,py))
        if keys[pygame.K_SPACE] and cooldown<=0: bullets.append(Bullet(px,py-20)); cooldown=12
        cooldown=max(0,cooldown-1); spawn+=1
        if spawn>38: asteroids.append(Asteroid()); spawn=0
        for a in asteroids[:]:
            a.update()
            if a.y>HEIGHT+40: asteroids.remove(a); score+=2
            elif math.hypot(a.x-px,a.y-py)<a.r+18: asteroids.remove(a); lives-=1
        for b in bullets[:]:
            b.update()
            if b.y<0: bullets.remove(b); continue
            for a in asteroids[:]:
                if math.hypot(a.x-b.x,a.y-b.y)<a.r+8:
                    asteroids.remove(a); bullets.remove(b); score+=10; break
        if lives<=0: game_state='lost'
        if score>=TARGET_SCORE: game_state='won'
        draw_stars()
        for a in asteroids: a.draw()
        for b in bullets: b.draw()
        player_shape(px,py)
        text(f'PONTOS: {score}/{TARGET_SCORE}',small,WHITE,(150,25)); text(f'VIDAS: {lives}',small,PINK,(WIDTH-120,25))
        pygame.display.flip()
    return game_state

def main():
    state='menu'
    while state!='quit':
        if state=='menu':
            draw_menu()
            for ev in pygame.event.get():
                if ev.type==pygame.QUIT: state='quit'
                elif ev.type==pygame.KEYDOWN and ev.key==pygame.K_RETURN: state='play'
        elif state=='play':
            result=run_game()
            state=result if result in ('won','lost') else 'quit'
        elif state in ('won','lost'):
            game_over(state=='won',TARGET_SCORE if state=='won' else 0)
            for ev in pygame.event.get():
                if ev.type==pygame.QUIT: state='quit'
                elif ev.type==pygame.KEYDOWN:
                    if ev.key==pygame.K_r: state='play'
                    elif ev.key==pygame.K_ESCAPE: state='menu'
        clock.tick(FPS)
    pygame.quit(); sys.exit()

if __name__=='__main__': main()
