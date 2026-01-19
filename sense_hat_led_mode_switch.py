from sense_hat import SenseHat
import time

sense = SenseHat()
sense.clear()

GREEN = (0 ,255, 0)
YELLOW = (255, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
WHITE = (255, 255, 255)


MODE_HUMIDITY = 0
MODE_TEMPERATURE = 1
current_mode = MODE_TEMPERATURE

def handle_joystick(event):
	global current_mode

	if event.action == 'pressed':
		if event.direction == 'left':
			current_mode = MODE_HUMIDITY
			sense.show_message('H', text_colour = BLUE)
		elif event.direction == 'right':
			current_mode = MODE_TEMPERATURE
			sense.show_message('T', text_colour = RED)
		elif event.direction == 'middle':
			sense.clear()

sense.stick.direction_any = handle_joystick

def humidity_color(h):
	if h > 75:
		return RED
	elif h > 60 or h < 30:
		return YELLOW
	else:
		return GREEN

def temperature_color(t):
	if t > 32: 
		return RED
	elif t > 26 or t < 18:
		return YELLOW
	else: 
		return GREEN
try:
	while True:
		humidity = sense.get_humidity()
		temperature = sense.get_temperature()
		
		if current_mode == MODE_HUMIDITY:
			color = humidity_color(humidity)
			sense.clear(color)
			print(f'MODE: HUMIDITY {humidity: .1f}%')
		
		elif current_mode == MODE_TEMPERATURE:
			color = temperature_color(temperature)
			sense.clear(color)
			print(f'MODE: TEMPERATURE {temperature: .1f}C')

		time.sleep(1)
except KeyboardInterrupt:
	sense.clear()
