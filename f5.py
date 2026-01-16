from sense_hat import SenseHat
import time

sense = SenseHat()

while True:
    t = sense.get_temperature()
    h = sense.get_humidity()
    p = sense.get_pressure()

    print("------------------------")
    print("Homerseklet: {:.1f} C".format(t))
    print("Paratartalom:    {:.1f} %".format(h))
    print("Nyomas:    {:.1f} hPa".format(p))
    print("------------------------")

    time.sleep(2)
