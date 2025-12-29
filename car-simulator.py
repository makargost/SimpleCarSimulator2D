import pygame

fps = 60

RGB_car = {"RED": 227, "GREEN": 74, "BLUE": 0}

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((150, 75))
        self.image.fill((RGB_car["RED"], RGB_car["GREEN"], RGB_car["BLUE"]))

        self.rect = self.image.get_rect()
        self.rect.center = (400, 300)

        self.speed = 5
    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.rect.x -= self.speed
        elif keys[pygame.K_RIGHT]:
            self.rect.x += self.speed
        elif keys[pygame.K_UP]:
            self.rect.y -= self.speed
        elif keys[pygame.K_DOWN]:
            self.rect.y += self.speed
        elif keys[pygame.K_p]:
            self.speed = 0
        elif keys[pygame.K_d]:
            self.speed = 5
pygame.init()

root = pygame.display.set_mode((800, 600))
pygame.display.set_caption('SIMPLE CAR SIMULATOR')

plyr = Player()
players_group = pygame.sprite.Group()
players_group.add(plyr)

clock = pygame.time.Clock()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    players_group.update()
    
    root.fill((128, 128, 128))
    players_group.draw(root)
    
    pygame.display.flip()

    clock.tick(fps)
pygame.quit()
