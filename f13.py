from sense_hat import SenseHat
import time

sense = SenseHat()

TEMP_LIMIT = 30  

while True:
   
    temperature = sense.get_temperature()
    humidity = sense.get_humidity()
    pressure = sense.get_pressure()
    timestamp = time.time()

    
    print("%0.0f, Homerseklet: %.1f C, Paratartalom: %.1f %%, Nyomas: %.1f hPa" %
          (timestamp, temperature, humidity, pressure))

    
    if temperature > TEMP_LIMIT:
        sense.clear((255, 0, 0)) 
        time.sleep(1)
        sense.clear()
    else:
        sense.clear()

    
    time.sleep(5)  
