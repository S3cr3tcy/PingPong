import pygame
HEIGHT=600
WIDTH=800

class Paddle(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((20,100))
        self.image.fill("white")
        self.rect = self.image.get_rect(center=(50,HEIGHT/2))
        self.score=0
    def move(self,event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_DOWN:
                if self.rect.bottom<HEIGHT:
                    self.rect.y+=50
            if event.key == pygame.K_UP:
                if self.rect.top>0:
                    self.rect.y-=50