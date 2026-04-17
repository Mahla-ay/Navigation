import tkinter as tk
from tkinter import messagebox
import pygame
import random
def exit():
    global m
    m= txt.get()
    root.destroy()
def path(a):
    global rows
    global cols
    global search
    search=[[False]* cols for _ in range(rows)]
    def dfs(r,c):
        if r<0 or r>= rows or c<0 or c>= cols:
            return False
        if search[r][c]or a[r][c]==1:
            return False
        search[r][c] = True
        if r == rows -1:
            return True
        if (dfs(r+1,c) or dfs(r-1, c) or dfs(r, c+1) or dfs(r,c-1)):
            return True
        search[r][c]= False
        return False
    for col in range(cols):
        if a[0][col]==0 and not search[0][col]:
            if dfs(0,col):
                return True
    return False
root= tk.Tk()
root.geometry('300x200')
root.title('my tinkerbell')
tk.Label(root, text= 'Enter dimension e.g. 5x6:').place(x=90,y= 50)
txt= tk.StringVar()
tk.Entry(root, textvariable= txt ).place(x=100,y= 80)
tk.Button(root, text= 'Done', command= exit). place(x=140,y= 110)

root.mainloop()
b,c= m.split("x")
rows= int(b)
cols= int(c)
a=[[random.randint(0,1) for _ in range(cols)]for _ in range(rows)]
#--------------------------------------------------------------------
pygame.init()
w= cols*80 + 200
h= rows*80 + 200

screen= pygame.display.set_mode((w,h))
clock= pygame.time.Clock()
start= pygame.time.get_ticks()
running= True
screen.fill((107,181,255))
while running:
    x= 100
    y= 100
    for i in range(rows):
        x=100
        for j in range(cols):
            if a[i][j] == 0:
                pygame.draw.rect(screen,(255,255,255), (x,y,80,80))
                x+=80
            else:
                pygame.draw.rect(screen,(0,0,0), (x,y,80,80))
                x+=80
        y+=80
        current= pygame.time.get_ticks()
        if current-start >= 1000:
            if path(a):
                for i in range(rows):
                    for j in range(cols):
                        if search[i][j]:
                            pygame.draw.rect(screen,(0,255,255), (j*80 + 100,i*80+ 100 ,80,80))
            else:
                font = pygame.font.SysFont('Arial', 40)
                text = font.render("No path found!", 1, (255, 0, 0))
                textpos = text.get_rect()
                textpos.centerx = screen.get_rect().centerx
                textpos.centery = screen.get_rect().centery
                screen.blit(text, textpos)
                        
            
                        
                    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
    pygame.display.flip()
pygame.quit()