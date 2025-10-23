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




score=1
msg=""
list=[]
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
    for bullet in list:
        bullet.y=bullet.y-2
        if bug.colliderect(bullet):
            bug.pos=random.randint(0,600),40
            list.remove(bullet)
            msg="You now have " + str (score)+"points"
            score=score+1
        elif bullet.y<0:
            list.remove(bullet)
        
            
            
            
def draw():

    screen.fill("lime")

    for i in range(4):
        bug.draw()
    for bullet in list:
        bullet.draw()
    blaster.draw()
    screen.draw.text(msg,center=(250,250),fontsize=30,color="purple")


def on_key_down(key):
    if key==key.E:
        Bullet=Actor("bullet")
        Bullet.pos=blaster.pos
        list.append(Bullet)
    
    





















































pgzrun.go()