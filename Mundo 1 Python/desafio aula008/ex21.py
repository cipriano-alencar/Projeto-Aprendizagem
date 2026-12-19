print('{:=^50}'.format('AULA QUE APRENDEU COLOCAR MUSICA'))
import pygame
pygame.init()
pygame.mixer.music.load('aulamp.mp3')
pygame.mixer.music.play()
pygame.event.wait()
n = input('teste: ')