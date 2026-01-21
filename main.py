import pygame
import random
pygame.init()
screenwidth,screenheight=500,400
movementspeed = 5
fontsize = 72
backgroundimage=pygame.transform.scale(pygame.image.load("bg.jpg"),(screenwidth,screenheight))
font = pygame.font.SysFont("Times New Roman",fontsize)

class Sprite(pygame.sprite.Sprite):
    def __init__(self, color,width,height):
        super().__init__()
        self.image=pygame.Surface([width,height])
        self.image.fill(pygame.Color("Blue"))
        pygame.draw.rect(self.image,color,pygame.Rect(0,0,width,height))
        self.rect = self.image.get_rect()
    def move(self,xchange,ychange):
        self.rect.x = max(min(self.rect.x+xchange,screenwidth-self.rect.width),0)
        self.rect.y = max(min(self.rect.y+ychange,screenheight-self.rect.height),0)

screen = pygame.display.set_mode((screenwidth,screenheight))
pygame.display.set_caption("Sprite Colizion")
allsprites=pygame.sprite.Group()

Sp1 = Sprite(pygame.Color("Black"),20,30)
Sp1.rect.x,Sp1.rect.y = random.randint(0,screenwidth - Sp1.rect.width),random.randint(0,screenheight-Sp1.rect.height)
allsprites.add(Sp1)

Sp2 = Sprite(pygame.Color("Red"),20,30)
Sp2.rect.x,Sp2.rect.y = random.randint(0,screenwidth - Sp2.rect.width),random.randint(0,screenheight-Sp2.rect.height)
allsprites.add(Sp2)

running,won = True,False
clock = pygame.time.Clock()
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT or (event.type==pygame.KEYDOWN and event.key == pygame.K_x):
            running = False
    if not won:
        keys = pygame.key.get_pressed()
        xchange=(keys[pygame.K_RIGHT]-keys[pygame.K_LEFT])*movementspeed
        ychange=(keys[pygame.K_DOWN]-keys[pygame.K_UP])*movementspeed
        Sp1.move(xchange,ychange)
        if Sp1.rect.colliderect(Sp2.rect):
            allsprites.remove(Sp2)
            won = True
    screen.blit(backgroundimage,(0,0))
    allsprites.draw(screen)
    if won:
        Wintext= font.render("YOU WIN",True,pygame.Color("Black"))
        screen.blit(Wintext,((screenwidth-Wintext.get_width())//2,(screenheight-Wintext.get_height())//2))
    pygame.display.flip()
    clock.tick(90)
pygame.quit()