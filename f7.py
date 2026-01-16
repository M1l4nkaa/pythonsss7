from sense_hat import SenseHat
import time, random

sense = SenseHat()
sense.clear()

time.sleep(random.uniform(1, 5))
sense.set_pixel(3, 3, (255, 255, 255))
start = time.time()

while True:
    for e in sense.stick.get_events():
        if e.action == "pressed":
            print("Reakcio ido:", time.time() - start)
            sense.clear()
            exit()
