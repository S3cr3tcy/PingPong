import pygame
WIDTH=800
HEIGHT=600

class Computerpaddle(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((20,100))
        self.image.fill("white")
        self.rect = self.image.get_rect(center=(WIDTH-50,HEIGHT/2))
        self.score=0
    def update(self,ball_y,ball_x,ball_direction):
        if ball_direction>0 and ball_x<WIDTH-75:
            if ball_y>self.rect.y:
                if (ball_y - self.rect.y) > 50:
                    if self.rect.bottom<HEIGHT:
                            self.rect.y+=50
            elif ball_y<self.rect.y:
                if (self.rect.y - ball_y) > 50:
                    if self.rect.top>0:
                            self.rect.y-=50