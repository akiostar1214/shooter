from pygame import *
from random import randint
from time import time as lala

win_width = 700
win_height = 500
window = display.set_mode((win_width,win_height))
display.set_caption('SHOOTER')
#задай фон сцены
background = transform.scale(image.load('galaxy.jpg'), (win_width,win_height))

FPS = 60
clock = time.Clock()    
finish = False
RUN = True
keys_pressed = key.get_pressed()

font.init()

mixer.init()
mixer.music.load('space.ogg')
mixer.music.play()

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y,size_x, size_y, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (size_x,size_y))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys_pressed[K_RIGHT] and self.rect.x < win_width - 80:
            self.rect.x += self.speed
    def fire(self):               
            bullet = Bullet('bullet.png',self.rect.centerx,self.rect.top, 15,20,5)
            bullets.add(bullet)
        

score = 0
lost = 0 

class Monster(GameSprite):
    def update(self):
        global lost 
        self.rect.y += self.speed
        if self.rect.y > win_height:
            self.rect.x = randint(80, win_width - 80)
            self.rect.y = 0
            lost += 1

class Bullet(GameSprite):
#господи помоги я не хочу это делать за что мне все это я ненавижу думать
    def update(self):
        self.rect.y -= self.speed
        if self.rect.y < 0:
            self.kill()
   

monsters = sprite.Group()
bullets = sprite.Group()
asteroids = sprite.Group()

font1 = font.SysFont('Arial', 40) 
hero = Player('rocket.png', 5, win_height - 100, 65,90, 10)

win = font1.render('YOU WIN', True, (225, 215, 0))
lose = font1.render('YOU LOSE!!BASTARD', True, (225, 215, 0))

for i in range(1,6):
    enemy = Monster('ufo.png', randint(0,696), 0, 80, 50, randint(1,2))
    monsters.add(enemy)

for i in range(1,5):
    asteroid = Monster('asteroid.png', randint(0,696), 0, 80, 50, randint(1,2))
    asteroids.add(asteroid)

num_fire = 0
rel_time = False
last_time = 0
while RUN:
    for e in event.get():
        if e.type == QUIT:
            RUN = False
        if e.type == KEYDOWN:
            if e.key == K_SPACE:
                if num_fire < 5 and rel_time == False:
                    hero.fire()
                    num_fire +=1
                if num_fire >= 5 and rel_time == False:
                    rel_time = True
                    last_time = lala()



    if finish != True:
        window.blit(background,(0,0))
        hero.reset()
        hero.update()
        monsters.draw(window)
        monsters.update()
        bullets.draw(window)
        bullets.update()
        asteroids.draw(window)
        asteroids.update()


        cl = sprite.groupcollide(monsters, bullets, True, True)
        for c in cl:
            score += 1
            enemy = Monster('ufo.png', randint(0,696), 0, 80, 50, randint(1,2))
            monsters.add(enemy)
        if score > 10:
            window.blit(win,(200,200))
            finish = True

        ch = sprite.groupcollide(asteroids, bullets,False, False)

        if sprite.spritecollide(hero, monsters, False) or lost > 3 or sprite.spritecollide(hero, asteroids, False) :
            window.blit(lose,(200,200))
            finish = True

        if rel_time:
            now_timer =  lala()
            if now_timer - last_time >=3:
                num_fire = 0
                rel_time = False
            else:
                reload1 = font1.render('Wait, reload...', 1, (150, 0, 0))
                window.blit(reload1, (260,460))
        

        text = font1.render("Счет: " + str(score), 1, (255, 255, 255))
        window.blit(text, (10, 40))

        text_lose = font1.render('Пропущено: ' + str(lost),1, (255,255,255))
        window.blit(text_lose,(10,10))

  
    
    display.update()    
    clock.tick(FPS)


