from sense_hat import SenseHat
import time
import random

sense = SenseHat()
sense.clear()


snake = [(3, 3)]
dx, dy = 1, 0


food = (random.randint(0, 7), random.randint(0, 7))

while True:
    sense.clear()

 
    for x, y in snake:
        sense.set_pixel(x, y, (0, 255, 0))  
    sense.set_pixel(food[0], food[1], (255, 0, 0))  

    
    for event in sense.stick.get_events():
        if event.action == "pressed":
            if event.direction == "up":
                dx, dy = 0, -1
            elif event.direction == "down":
                dx, dy = 0, 1
            elif event.direction == "left":
                dx, dy = -1, 0
            elif event.direction == "right":
                dx, dy = 1, 0

   
    head_x = snake[0][0] + dx
    head_y = snake[0][1] + dy
    new_head = (head_x, head_y)


    if (head_x < 0 or head_x > 7 or
        head_y < 0 or head_y > 7 or
        new_head in snake):
        sense.show_message("GAME OVER")
        break

    snake.insert(0, new_head)

  
    if new_head == food:
        food = (random.randint(0, 7), random.randint(0, 7))
    else:
        snake.pop()

    time.sleep(0.4)
