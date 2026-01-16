from sense_hat import SenseHat
import time

sense = SenseHat()
colors = [(255,0,0),(0,255,0),(0,0,255),(255,255,0)]
i = 0

while True:
    for y in range(2, 6):
        for x in range(2, 6):
            sense.set_pixel(x, y, colors[i % 4])
    i += 1
    time.sleep(0.5)
