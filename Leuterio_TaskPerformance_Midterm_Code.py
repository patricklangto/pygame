import pygame
import sys 
import math

pygame.init()

screenwidth = 1280
screenheight = 1020

screen = pygame.display.set_mode((screenwidth,screenheight))
pygame.display.set_caption("Exploring Additional Components")
bg = pygame.image.load('C:/Users/defin/Downloads/background-meme1.jpg')
bg = pygame.transform.scale(bg, (screenwidth, screenheight))


#colors
retro_hex1 = pygame.Color("#134686") 
retro_hex2 = pygame.Color("#ED3F27") 
retro_hex3 = pygame.Color("#FEB21A") 
retro_hex4 = pygame.Color("#FDF4E3") 
black = (0,0,0)
def rainbow_color(offset):
    time = pygame.time.get_ticks() / 1000
    color = (time  * 50 + offset) % 360 

    c = color / 60
    x = 1 - abs((c % 2) - 1)

    if c < 1:
        r,g,b = 1, x , 0
    elif c < 2:
        r,g,b = x, 1, 0
    elif c < 3:
        r, g, b = 0, 1, x
    elif c < 4:
        r, g, b = 0, x, 1
    elif c < 5:
        r, g, b = x, 0, 1
    else:
        r, g, b = 1, 0, x

    return (int(r * 255), int(g * 255), int(b * 255))

# shape
def midpoint (point1, point2):
    return ((point1[0] + point2[0]) / 2, (point1[1] + point2[1]) / 2)

def triangle(screen):

    point1 = (screenwidth /2 , screenheight /3)
    point2 = ((screenwidth /6) * 2, (screenheight / 3) * 2  )
    point3 = ((screenwidth /6) * 4, (screenheight / 3) * 2  )

    pygame.draw.polygon(screen, black, [point1, point2, point3], 3)

    mid_ab = midpoint(point1, point2)
    mid_bc = midpoint(point2, point3)
    mid_ca = midpoint(point3, point1)

    topmid_ab = midpoint(point1, mid_ab)
    topmid_bc = midpoint(mid_ab, mid_ca)
    topmid_ca = midpoint(mid_ca, point1)

    leftmid_ab = midpoint(point2, mid_ab)
    leftmid_bc = midpoint(mid_ab, mid_bc)
    leftmid_ca = midpoint(mid_bc, point2)

    rightmid_ab = midpoint(point3, mid_ca)
    rightmid_bc = midpoint(mid_ca, mid_bc)
    rightmid_ca = midpoint(mid_bc, point3)

    centerX = (point1[0] + point2[0] + point3[0]) / 3
    centerY = (point1[1] + point2[1] + point3[1]) / 3
    center = (centerX, centerY)

    triangle = [
        [point1, mid_ab, mid_ca],
        [point2, mid_bc, mid_ab],
        [point3, mid_ca, mid_bc],
        [mid_ab, center, mid_ca],
        [mid_bc, center, mid_ab],    
        [mid_ca, center, mid_bc],  
        [topmid_ab, topmid_bc, topmid_ca],
        [leftmid_ab, leftmid_bc, leftmid_ca],
        [rightmid_ab, rightmid_bc, rightmid_ca]
    ]

    for i, triangle in enumerate(triangle):
        color = rainbow_color(i * 30)
        pygame.draw.polygon(screen, color, triangle, 0)
        pygame.draw.polygon(screen, black, triangle, 2)

running = True
fps = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.blit(bg, (0,0))
    
    triangle(screen)
    
    color = rainbow_color(0)
    font = pygame.font.Font('MagazineLetterByBrntlbrnl-Regular.ttf', 60)
    text = font.render("Welcome to Pygame!", True, (color))
    x, y = ((screenwidth/2) - text.get_width() /2, screenheight /6)
    screen.blit(text, (x,y))
    
    pygame.display.flip()
    fps.tick(60)

pygame.QUIT()
sys.exit()