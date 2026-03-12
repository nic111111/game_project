import pygame as pg
import os, init, random

pg.init()
pg.mixer.init()


# Player class

class Player(pg.sprite.Sprite):

    def __init__(self):
        pg.sprite.Sprite.__init__(self)
        self.image = pg.image.load("img/playerRight.png")
        self.rect = pg.Rect(init.screen.get_width() / 2, init.screen.get_height() / 2, self.image.get_rect()[2],
                            self.image.get_rect()[3])
        self.pos = [self.rect[0], self.rect[1], self.rect[2], self.rect[3]]
        self.dire = 0
        self.death = False

    def move(self, x, y):
        if not self.death:
            self.pos[0] += x
            self.pos[1] += y
            self.rect = pg.Rect(self.pos[0], self.pos[1], self.image.get_rect()[2], self.image.get_rect()[3])

    def look(self, dir):
        self.dire = dir
        if self.dire == 0:
            self.image = pg.image.load("img/playerRight.png")
        if self.dire == 1:
            self.image = pg.image.load("img/playerLeft.png")

    def die(self):
        self.death = True
        print("DO SOMETHING HERE:")
        self.image = pg.image.load("img/deb.png")


Play = Player()


# Laser/Bullet class

class Bull(pg.sprite.Sprite):

    def __init__(self, dir):
        pg.sprite.Sprite.__init__(self)
        pg.mixer.Sound.play(pg.mixer.Sound("snd/lasshoot.wav"))
        self.image = pg.image.load("img/laser.png")
        self.rect = pg.Rect(Play.rect.centerx,
                            Play.rect.centery,
                            self.image.get_rect()[2],
                            self.image.get_rect()[3])
        self.pos = [self.rect[0], self.rect[1], self.rect[2], self.rect[3]]
        self.dir = dir

    def move(self):
        if self.dir == 0:
            self.pos[0] += 9
        elif self.dir == 1:
            self.pos[0] -= 9
        self.rect = pg.Rect(self.pos[0], self.pos[1], self.image.get_rect()[2], self.image.get_rect()[3])


class Bomb(pg.sprite.Sprite):

    def __init__(self, dir):
        pg.sprite.Sprite.__init__(self)
        pg.mixer.Sound.play(pg.mixer.Sound("snd/lasshoot.wav"))
        self.image = pg.image.load("img/bomb.png")
        self.rect = pg.Rect(Play.rect.centerx,
                            Play.rect.centery,
                            self.image.get_rect()[2],
                            self.image.get_rect()[3])
        self.pos = [self.rect[0], self.rect[1], self.rect[2], self.rect[3]]
        self.dir = dir

    def move(self):
        if self.dir == 0:
            self.pos[0] += 9
        elif self.dir == 1:
            self.pos[0] -= 9
        self.rect = pg.Rect(self.pos[0], self.pos[1], self.image.get_rect()[2], self.image.get_rect()[3])


# Enemy1 class

class EnemA(pg.sprite.Sprite):

    def __init__(self):
        pg.sprite.Sprite.__init__(self)
        self.chanceSpawn = random.randrange(0, 2)
        if self.chanceSpawn == 0:
            self.image = pg.image.load("img/enemAright.png")
            self.rect = pg.Rect(0,
                                random.randrange(0, init.screen.get_height() - self.image.get_height()),
                                self.image.get_rect()[2],
                                self.image.get_rect()[3])
        elif self.chanceSpawn == 1:
            self.image = pg.image.load("img/enemAleft.png")
            self.rect = pg.Rect(init.screen.get_width(),
                                random.randrange(0, init.screen.get_height() - self.image.get_height()),
                                self.image.get_rect()[2],
                                self.image.get_rect()[3])
        self.pos = [self.rect[0], self.rect[1], self.rect[2], self.rect[3]]
        self.health = 6
        self.spd = random.randrange(4, 6)

    def move(self):
        if self.chanceSpawn == 0:
            self.pos[0] += self.spd
        elif self.chanceSpawn == 1:
            self.pos[0] -= self.spd
        self.rect = pg.Rect(self.pos[0],
                            self.pos[1],
                            self.image.get_rect()[2],
                            self.image.get_rect()[3])


# Enemy2 class

class EnemB(pg.sprite.Sprite):

    def __init__(self):
        pg.sprite.Sprite.__init__(self)
        self.image = pg.image.load("img/testCreature.png")
        self.rect = pg.Rect(random.randrange(0, init.screen.get_width() - self.image.get_width()),
                                0,
                                self.image.get_rect()[2],
                                self.image.get_rect()[3])
        self.health = random.randrange(0, 34)
        self.pos = [self.rect[0],
                    self.rect[1]]
        self.spd = 1

    def move(self):
        self.pos[1] += self.spd
        self.rect = pg.Rect(self.rect[0],
                                self.pos[1],
                                self.image.get_rect()[2],
                                self.image.get_rect()[3])
        if self.pos[1] >= pg.mouse.get_pos()[1]:
            self.spd = -5


# Pickups

class Pickup(pg.sprite.Sprite):

    def __init__(self, x, y):
        pg.sprite.Sprite.__init__(self)
        self.image = pg.image.load("img/testCreature.png")
        self.rect = pg.Rect(x, y, self.image.get_rect()[2], self.image.get_rect()[3])


class Debris(pg.sprite.Sprite):

    def __init__(self, x, y, xdir, ydir):
        pg.sprite.Sprite.__init__(self)
        self.xd = xdir
        self.yd = ydir
        self.image = pg.image.load("img/deb.png")
        self.rect = pg.Rect(x, y, self.image.get_rect()[2], self.image.get_rect()[3])
        self.pos = [self.rect[0], self.rect[1], self.rect[2], self.rect[3]]

    def move(self):
        self.pos[0] += self.xd
        self.pos[1] += self.yd
