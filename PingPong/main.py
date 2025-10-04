import pygame
from playerpaddle import Paddle
from ball import Ball
from computerpaddle import Computerpaddle

pygame.init()

HEIGHT=600
WIDTH=800
FPS=60
clock=pygame.time.Clock()
screen=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Ping Pong") 

font=pygame.font.SysFont("Arial",20)
font2=pygame.font.SysFont("Arial",60)

gamewin=font2.render("YOU WIN", True, "green")
gamewin_rect=gamewin.get_rect(center=(WIDTH/2,HEIGHT/2))

gameover=font2.render("YOU LOSE", True, "red")
gameover_rect=gameover.get_rect(center=(WIDTH/2,HEIGHT/2))

gameloop=True
gamewin_check=False
gamelose_check=False

playerpaddle=Paddle()
ball=Ball()
computerpaddle=Computerpaddle()

object_group=pygame.sprite.Group()
object_group.add(playerpaddle,ball,computerpaddle)



while gameloop:
    screen.fill("black")
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            gameloop=False
        playerpaddle.move(event)

    if gamewin_check==True:
        screen.blit(gamewin,gamewin_rect)
        pygame.display.update()
        pygame.time.delay(1500) 
        gameloop=False
        break

    if gamelose_check==True:
        screen.blit(gameover,gameover_rect)
        pygame.display.update()
        pygame.time.delay(1500)
        gameloop=False
        break

    ball.update()
    computerpaddle.update(ball.rect.y,ball.rect.x,ball.xdirection)
    object_group.draw(screen)

    scoretextplayer=font.render(f"Player score: {playerpaddle.score}",True,"white")
    scorerectplayer=scoretextplayer.get_rect(centerx=WIDTH/4,top=20)
    screen.blit(scoretextplayer,scorerectplayer)

    scoretextcomputer=font.render(f"Computer score: {computerpaddle.score}",True,"white")
    scorerectcomputer=scoretextcomputer.get_rect(centerx=WIDTH*3/4,top=20)
    screen.blit(scoretextcomputer,scorerectcomputer)

    if pygame.sprite.collide_rect(ball,playerpaddle):
        if ball.rect.centery < playerpaddle.rect.centery:
            if (playerpaddle.rect.right - ball.rect.left) > (ball.rect.bottom - playerpaddle.rect.top):
                ball.collision_vertical()
            else:
                ball.collision_horizontal()
        elif ball.rect.centery > playerpaddle.rect.centery:
            if (playerpaddle.rect.right - ball.rect.left) > (playerpaddle.rect.bottom - ball.rect.top):
                ball.collision_vertical()
            else:
                ball.collision_horizontal()

    if pygame.sprite.collide_rect(ball,computerpaddle):
        if ball.rect.centery < computerpaddle.rect.centery:
            if (ball.rect.right - computerpaddle.rect.left) > (ball.rect.bottom - computerpaddle.rect.top):
                ball.collision_vertical()
            else:
                ball.collision_horizontal()
        elif ball.rect.centery > computerpaddle.rect.centery:
            if (ball.rect.right - computerpaddle.rect.left) > (computerpaddle.rect.bottom - ball.rect.top):
                ball.collision_vertical()
            else:
                ball.collision_horizontal()

    if ball.rect.right>WIDTH:
        playerpaddle.score+=1
        ball.rect.centerx=700
        ball.rect.y=300
        ball.collision_horizontal()
        if playerpaddle.score>=5:
            gamewin_check=True

    if ball.rect.left<0:
        computerpaddle.score+=1
        ball.rect.centerx=100
        ball.rect.y=300
        ball.collision_horizontal()
        if computerpaddle.score>=5:
            gamelose_check=True

    clock.tick(FPS)
    pygame.display.flip()

pygame.quit()