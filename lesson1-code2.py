import pygame
pygame.init()
screen=pygame.display.set_mode((600,600))
black=(0,0,0)
white=(255,255,255)
red=(255,0,0)
green=(0,255,0)
blue=(0,0,255)
screen.fill(white)
pygame.display.update()

class Rect():
    def __init__(self,color,dimension):
        self.rect_surf=screen
        self.rect_color=color
        self.rect_dimension=dimension
    def draw(self):
        self.Draw_rect=pygame.draw.rect(self.rect_surf,self.rect_color,self.rect_dimension)
greenRect=Rect(green,(50,20,100,100))
blueRect=Rect(blue,(200,100,160,160))
blackRect=Rect(black,(400,200,200,200))
blackRect.draw()
greenRect.draw()
blueRect.draw()
pygame.display.update()

running=True
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
pygame.quit()