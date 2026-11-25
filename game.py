import pgzrun
import random
TITLE= "Good Shot"
WIDTH=500
HEIGHT=500
message= ""
score=0
GameOver=False
winloss=""
minion=Actor("minion")
def draw():
    screen.clear()
    screen.fill(color=(128,0,0))
    minion.draw()
    screen.draw.text(message, (40, 10), fontsize=30, color="cyan")
    screen.draw.text("Score: "+ str(score), (300, 10), fontsize=30, color="black")
    if GameOver:
        screen.draw.text(winloss, (50, 250), fontsize=80, color="cyan")
def place_minion():
    minion.x= random.randint(50, WIDTH-50)
    minion.y= random.randint(50, HEIGHT-50)
def on_mouse_down(pos):
    global message
    global score
    global winloss
    global GameOver
    if minion.collidepoint(pos):
        message= "Good Shot"
        place_minion()
        score +=1
    else:
        message= "You Missed,Try Again"
        score-=1
    if score>30:
        winloss="YOU WIN!"
        GameOver=True
    elif score < -5:
        winloss="YOU LOSE!"
        GameOver=True

place_minion()
pgzrun.go()