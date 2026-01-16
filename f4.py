from sense_hat import SenseHat

sense = SenseHat()
sense.clear()

for x in range(8):
    sense.set_pixel(x, 3, (255, 255, 255))
