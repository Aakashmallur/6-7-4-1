import pygame


from pygame.locals import *
pygame.init()
screen=pygame.display.set_mode((600,400))
x=300
y=200
speed=1


runing=True
while runing:
    screen.fill((0,0,0))



    for event in pygame.event.get():
        if event.type==QUIT:
            runing=False