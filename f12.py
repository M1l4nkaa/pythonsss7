from sense_hat import SenseHat
import math, time

sense = SenseHat()

while True:
    north = sense.get_compass()
    sense.clear()
    x = int(3 + math.cos(math.radians(north)) * 3)
    y = int(3 - math.sin(math.radians(north)) * 3)
    sense.set_pixel(x, y, (255,255,255))
    time.sleep(0.1)
