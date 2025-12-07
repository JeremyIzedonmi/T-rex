import pygame
from pygame import draw, display

pygame.init()
screen = display.set_mode()

myRect1 = pygame.Rect(90,150,80,25)
myRect2 = pygame.Rect(180,150,35,150)      
myRect3 = pygame.Rect(225,150,35,100)
myRect4 = pygame.Rect(270,150,35,150)
myRect5 = pygame.Rect(315,130,35,70)
myRect6 = pygame.Rect(360,95,70,80)                    
myRect7 = pygame.Rect(430,120,50,55)
myRect8 = pygame.Rect(370,110,10,10)
myRect9 = pygame.Rect(410,110,10,10)

draw.rect(screen, "green", myRect1)
draw.rect(screen, "green", myRect2)
draw.rect(screen, "green", myRect3)
draw.rect(screen, "green", myRect4)                   
draw.rect(screen, "green", myRect5)
draw.rect(screen, "green", myRect6)
draw.rect(screen, "green", myRect7)
draw.rect(screen, "Black", myRect8)
draw.rect(screen, "Black", myRect9)
while True:  
  
  
  
  
  
  display.update()



