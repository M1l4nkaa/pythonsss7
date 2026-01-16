from sense_hat import SenseHat
import random,time
sense=SenseHat()
paddle=3
x=random.randint(0,7)
y=0
while True:
    sense.clear()
    sense.set_pixel(paddle,7,(255,255,255))
    sense.set_pixel(paddle+1,7,(255,255,255))
    sense.set_pixel(x,y,(0,255,0))
    time.sleep(0.4)
    y+=1
    for e in sense.stick.get_events():
        if e.action=="pressed":
            if e.direction=="left": paddle=max(0,paddle-1)
            if e.direction=="right": paddle=min(6,paddle+1)
    if y>7:
        if x in (paddle,paddle+1):
            x=random.randint(0,7); y=0
        else:
            sense.show_message("GAME OVER")
            break
