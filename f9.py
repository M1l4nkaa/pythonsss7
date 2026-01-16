from sense_hat import SenseHat

sense = SenseHat()
t = sense.get_temperature()
h = int(min(8, max(0, (t - 10) / 20 * 8)))

sense.clear()
for y in range(8 - h, 8):
    sense.set_pixel(3, y, (255, 0, 0))
