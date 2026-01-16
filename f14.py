from sense_hat import SenseHat

sense = SenseHat()
t = sense.get_temperature()
h = sense.get_humidity()

if t > 25:
    sense.show_message("Napos")
elif h > 70:
    sense.show_message("Esos")
else:
    sense.show_message("Felhos")
