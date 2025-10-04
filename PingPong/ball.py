import pygame

class Ball(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((25,25))
        self.image.fill("white")
        self.rect = self.image.get_rect(center=(75,300))
        self.xvelocity=5
        self.yvelocity=5
        self.xdirection=1
        self.ydirection=-1
        self.score=0
    def update(self):
        self.rect.x = self.rect.x + (self.xvelocity*self.xdirection)
        self.rect.y = self.rect.y + (self.yvelocity*self.ydirection)
        if self.rect.top<0 or self.rect.bottom>600:
            self.yvelocity*=-1
        #if self.rect.x>775:
            #self.xvelocity*=-1
    def collision_vertical(self):
        self.yvelocity*=-1
    def collision_horizontal(self):
        self.xvelocity*=-1