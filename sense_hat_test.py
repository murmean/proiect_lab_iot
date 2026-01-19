from sense_hat import SenseHat
import time

sense = SenseHat()
sense.clear()
while True:
	humidity = sense.get_humidity()
	temperature = sense.get_temperature()
	
	print(f'Humidity: {humidity:.1f}%')
	print(f'Temperature: {temperature:.1f}C')

	if humidity < 40:
		sense.show_message('DRY', text_colour = [0, 0, 225])
	elif humidity > 70:
		sense.show_message('WET', text_colour = [255, 0, 0])
	else:
		sense.show_message('OK', text_colour = [0, 255, 0])

	time.sleep(5)
