import pgzrun
import random

WIDTH=1000
HEIGHT=700
TITLE="PAQUETA CRISPS"

blaster=Actor("blaster")
blaster.pos=500,650
bug=Actor("bug")
bug.pos=random.randint(0,600),40
bug.pos=random.randint(0,600),40



score=0
msg=""
def update():
    global msg
    global score
    if keyboard.left:
        blaster.x= blaster.x-2
    elif keyboard.right:
        blaster.x= blaster.x+2
    bug.y=bug.y+2
    if bug.y>600:
        bug.pos=500,40
    

def draw():

    
    screen.fill("lime")
    bug.draw()
    blaster.draw()
    screen.draw.text(msg,center=(250,250),fontsize=30,color="purple")




















































pgzrun.go()