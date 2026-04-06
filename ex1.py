import pygame
pygame.init() 

pygame.mixer.music.load('msc/jorge.beira.mar.mp3')
pygame.mixer.music.play()
while pygame.mixer.music.get_busy():
    pygame.time.Clock().tick(30)

print("hello word!!!")
