from sense_hat import SenseHat
import time

sense = SenseHat()
sense.clear()

x = y = 3
dx, dy = 1, 0
step_limit = 1
step_count = 0
direction_changes = 0

for i in range(64):
    sense.set_pixel(x, y, (255, 255, 255))
    time.sleep(0.05)

    x += dx
    y += dy
    step_count += 1

    if step_count == step_limit:
        step_count = 0
        dx, dy = -dy, dx      
        direction_changes += 1

        if direction_changes % 2 == 0:
            step_limit += 1
