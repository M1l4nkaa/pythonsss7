from sense_hat import SenseHat
sense = SenseHat()
x=y=3
sense.clear()
sense.set_pixel(x,y,(255,255,255))
while True:
    for e in sense.stick.get_events():
        if e.action=="pressed":
            sense.set_pixel(x,y,(0,0,0))
            if e.direction=="up": y=max(0,y-1)
            if e.direction=="down": y=min(7,y+1)
            if e.direction=="left": x=max(0,x-1)
            if e.direction=="right": x=min(7,x+1)
            sense.set_pixel(x,y,(255,255,255))
