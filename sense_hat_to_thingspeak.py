from sense_hat import SenseHat
import time 
import requests
import csv
from datetime import datetime

API_KEY = 'AS5H21BNANQXM5XC'
THINGSPEAK_URL = 'https://api.thingspeak.com/update'

CSV_FILE = 'sensor_log.csv'

with open(CSV_FILE, mode = 'a', newline = '') as file:
	writer = csv.writer(file)
	if file.tell() == 0:
		writer.writerow(['timestamp', 'humidity', 'temperature', 'pressure'])


sense = SenseHat()

while True:
	try:
		humidity = sense.get_humidity()
		temperature = sense.get_temperature()
		pressure = sense.get_pressure()
		timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
		payload = {
			'api_key': API_KEY,
			'field1': round(humidity, 2),
			'field2': round(temperature, 2),
			'field3': round(pressure, 2)
			}
		response = requests.get(THINGSPEAK_URL, params=payload)
		
		if response.status_code == 200:
			print('Data succesfully transmited')
		else:
			print('Failed to send data')
		with open(CSV_FILE, 'a', newline='') as file:
			writer = csv.writer(file)
			writer.writerow([
				timestamp,
				round(humidity, 2),
				round(temperature, 2),
				round(pressure, 2)
			])
	except Exception as e:
		print('Error', e)

	time.sleep(20)
