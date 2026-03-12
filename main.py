import pygame as pg
import sys, init, random
import entities, bull

# initializations
pg.init()
pg.mixer.init()

pg.display.set_caption("ShootGame")

clock = pg.time.Clock()

# text stuff
def textSurf(txt, fontsz, textrgb):
    font = pg.font.SysFont("Arial", fontsz)
    text = font.render(txt, 0, textrgb)
    return text

class TextBox(pg.sprite.Sprite):

    def __init__(self, txt, fontsz, textrgb, pos):
        pg.sprite.Sprite.__init__(self)
        self.MouseOver = False

        self.textINIT = txt
        self.fontszINIT = fontsz
        self.rgbINIT = textrgb

        self.rgb = textrgb
        self.texdef = textSurf(txt, fontsz, self.rgb)
        self.rect = pg.Rect(pos[0], pos[1], self.texdef.get_rect()[2], self.texdef.get_rect()[3])

    def hover(self):
        if self.rect.collidepoint(pg.mouse.get_pos()):
            self.rgb = (78, 78, 78)
            self.texdef = textSurf(self.textINIT, self.fontszINIT, self.rgb)
            self.MouseOver = True
        else:
            self.texdef = textSurf(self.textINIT, self.fontszINIT, self.rgbINIT)
            self.MouseOver = False


startButton = TextBox("start", 14, (255, 255, 255), (12, 12))
optionButton = TextBox("options", 14, (255, 255, 255), (12, 34))

mainRun = False
playRun = False

# The game function
def play():

    entities.Play.image = pg.image.load("img/playerRight.png")

    flashTime = 0

    deadTime = 0

    removEnem = True

    flash = False

    playLife = 3

    score = 0

    pg.mixer.Sound.play(pg.mixer.Sound("snd/gamestart.wav"))

    direct = 0

    bulletGroup = pg.sprite.Group()
    bombGroup = pg.sprite.Group()
    enemAGroup = pg.sprite.Group()
    pickupGroup = pg.sprite.Group()
    explodGroup = pg.sprite.Group()


    def explosion(x, y):
        explodGroup.add(entities.Debris(x, y, 8, 0))
        explodGroup.add(entities.Debris(x, y, -8, 0))
        explodGroup.add(entities.Debris(x, y, 0, 8))
        explodGroup.add(entities.Debris(x, y, 0, -8))
        explodGroup.add(entities.Debris(x, y, 6, 6))
        explodGroup.add(entities.Debris(x, y, 6, -6))
        explodGroup.add(entities.Debris(x, y, -6, 6))
        explodGroup.add(entities.Debris(x, y, -6, -6))

    bulletTime = 12
    enemATime = 0

    entities.Play.pos[0] = init.screen.get_width() / 2
    entities.Play.pos[1] = init.screen.get_height() / 2
    entities.Play.rect = pg.Rect(entities.Play.pos[0],
                                 entities.Play.pos[1],
                                 entities.Play.image.get_rect()[2],
                                 entities.Play.image.get_rect()[3])



    playRun = True
    while playRun:

        keys = pg.key.get_pressed()

        # Flashing
        if flash:
            flashTime += 1
            if flashTime % 4 == 0:
                init.screen.fill((255 - (flashTime * 10), 255 - (flashTime * 10), 255 - (flashTime * 10)))
            else:
                init.screen.fill((0, 0, 0))
            if flashTime > 14:
                flashTime = 0
                flash = False
        else:
            init.screen.fill((0, 0, 0))

        scoreBox = TextBox("Score: " + str(score), 12, (255, 255, 255), (0, 0))
        lifeBox = TextBox("Lives: " + str(playLife), 12, (255, 255, 255), (0, 14))
        init.screen.blit(scoreBox.texdef, scoreBox.rect)
        init.screen.blit(lifeBox.texdef, lifeBox.rect)

        for event in pg.event.get():
            if event.type == pg.QUIT:
                playRun = False
                sys.exit()

        bulletTime += 1

        enemATime += 1

        if enemATime % 67 == 0 and len(enemAGroup) < 5:
            enemAGroup.add(entities.EnemA())

        # Enemy A movement & interaction

        for enemyA in enemAGroup:
            enemyA.move()
            init.screen.blit(enemyA.image, enemyA.rect)
            if pg.sprite.spritecollide(enemyA, bulletGroup, 1):
                enemyA.health -= 5
                if enemyA.health <= 0:
                    pg.mixer.Sound.play(pg.mixer.Sound("snd/explode.wav"))
                    enemyA.remove(enemAGroup)
                    score += 10
                    explosion(enemyA.rect[0] + enemyA.rect[2] / 2, enemyA.rect[1] + enemyA.rect[3] / 2)
                    if random.randrange(0, 8) == 1:
                        pickupGroup.add(entities.Pickup(enemyA.rect[0], enemyA.rect[1]))
                    flash = True
                else:
                    pg.mixer.Sound.play(pg.mixer.Sound("snd/hit.wav"))
            elif pg.sprite.spritecollide(enemyA, bombGroup, 1):
                # pg.mixer.Sound.play(pg.mixer.Sound("wwexp2.wav"))
                print(len(enemAGroup))
                pg.sprite.Group.empty(enemAGroup)
            if enemyA.rect[0] >= init.screen.get_width() or enemyA.rect[0] < 0 - enemyA.image.get_width():
                enemyA.remove(enemAGroup)

        for deb in explodGroup:
            deb.move()
            init.screen.blit(deb.image, deb.pos)

        # Enemy B

        

        # Player death
        if pg.sprite.spritecollide(entities.Play, enemAGroup, removEnem):
            if not entities.Play.death:
                flash = True
                removEnem = False
                entities.Play.die()
                pg.mixer.Sound.play(pg.mixer.Sound("snd/explode.wav"))
                explosion(entities.Play.rect[0], entities.Play.rect[1])
                playLife -= 1

        if entities.Play.death:
            deadTime += 1
            if deadTime >= 50:
                if playLife > 0:
                    entities.Play.death = False
                    deadTime = 0
                    removEnem = True
                    entities.Play.pos[0], entities.Play.pos[1] = init.screen.get_width() / 2, init.screen.get_height() / 2
                    entities.Play.rect = pg.Rect(init.screen.get_width() / 2,
                                                 init.screen.get_height() / 2,
                                                 entities.Play.image.get_rect()[2],
                                                 entities.Play.image.get_rect()[3])
                    entities.Play.image = pg.image.load("img/playerRight.png")
                else:
                    playRun = False

        # Pickups, powerups
        for pickup in pickupGroup:
            init.screen.blit(pickup.image, pickup.rect)
            if pg.sprite.spritecollide(entities.Play, pickupGroup, 1):
                pg.mixer.Sound.play(pg.mixer.Sound("snd/bombPickup.wav"))
                score += 5
                pickup.remove(pickupGroup)

        # General movement
        spdPlay = 5
        if keys[pg.K_w]:
            entities.Play.move(0, -spdPlay)
        if keys[pg.K_a]:
            entities.Play.move(-spdPlay, 0)
        if keys[pg.K_s]:
            entities.Play.move(0, spdPlay)
        if keys[pg.K_d]:
            entities.Play.move(spdPlay, 0)

        if not entities.Play.death:
            if keys[pg.K_LEFT]:
                direct = 1
                entities.Play.look(direct)
            if keys[pg.K_RIGHT]:
                direct = 0
                entities.Play.look(direct)

        if entities.Play.pos[0] <= 0:
            entities.Play.pos[0] = 0
        if entities.Play.pos[0] >= init.screen.get_width() - entities.Play.image.get_width():
            entities.Play.pos[0] = init.screen.get_width() - entities.Play.image.get_width()
        if entities.Play.pos[1] <= 0:
            entities.Play.pos[1] = 0
        if entities.Play.pos[1] >= init.screen.get_height() - entities.Play.image.get_height():
            entities.Play.pos[1] = init.screen.get_height() - entities.Play.image.get_height()

        # Bullet/Laser fire
        if keys[pg.K_SPACE] and bulletTime > 12:
            if not entities.Play.death:
                bulletGroup.add(entities.Bull(direct))
                bulletTime = 0
        for bullet in bulletGroup:
            init.screen.blit(bullet.image, bullet.rect)
            bullet.move()
            if bullet.rect[0] > init.screen.get_width() or bullet.rect[0] < 0 - bullet.image.get_width():
                bullet.remove(bulletGroup)
        # Bomb fire
        if keys[pg.K_q] and bulletTime > 30:
            bombGroup.add(entities.Bomb(direct))
            bulletTime = 0
        for bomb in bombGroup:
            init.screen.blit(bomb.image, bomb.rect)
            bomb.move()
            if bomb.rect[0] > init.screen.get_width() or bomb.rect[0] < 0 - bomb.image.get_width():
                bomb.remove(bombGroup)


        if score >= 100:
            score %= 100
            pg.mixer.Sound.play(pg.mixer.Sound("snd/lifeup.wav"))
            playLife += 1


        if keys[pg.K_v]:
            playRun = False



        init.screen.blit(entities.Play.image, entities.Play.rect)

        pg.display.flip()

        clock.tick(60)

# The runner
def main():

    mainRun = True

    optionOpen = False

    while mainRun:

        keys = pg.key.get_pressed()

        for event in pg.event.get():
            if event.type == pg.QUIT:
                mainRun = False
                sys.exit()
            if event.type == pg.MOUSEBUTTONDOWN:
                if startButton.MouseOver:
                    print("GAME START")
                    pg.mixer.Sound.play(pg.mixer.Sound("snd/sel.wav"))
                    play()
                elif optionButton.MouseOver:
                    if optionOpen:
                        optionOpen = False
                        print("options close")
                    else:
                        optionOpen = True
                        print("options open")

                    pg.mixer.Sound.play(pg.mixer.Sound("snd/sel.wav"))

        startButton.hover()
        optionButton.hover()

        init.screen.blit(startButton.texdef, startButton.rect)
        init.screen.blit(optionButton.texdef, optionButton.rect)

        pg.display.flip()

        init.screen.blit(pg.image.load("img/title1 1524.png"), (0,0))

        clock.tick(60)


if __name__ == "__main__":
    main()