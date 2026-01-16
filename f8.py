from sense_hat import SenseHat
import time

sense = SenseHat()

while True:
    a = sense.get_accelerometer_raw()
    x = int(3 + a['x'] * 3)
    y = int(3 + a['y'] * 3)
    x = max(0, min(7, x))
    y = max(0, min(7, y))
    sense.clear()
    sense.set_pixel(x, y, (255, 255, 255))
    time.sleep(0.1)
