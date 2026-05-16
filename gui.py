import serial
import time
from vpython import *

ser = 0
PTgraph = graph(title="Pressure readings",xtitle="Time(s)",ytitle="Pressure (psig)",fast=True)
PTcurve = gcurve(color=color.red,label="PT1")


# Calibration offset (psi)
offset = 0

# Called upon user entering calibration offset increment
def calibrate(evt):
	# pull offset from global scope
	global offset
	# extract number from widget event
	inc = evt.number
	# check for validity first
	if inc != None:
		offset = offset + inc

# text input widget for calibration offsets
calibratewidget = winput(bind=calibrate,text="Calibrate",type='numeric')

# Resets graph curve to strip old data
def reset():
	global PTcurve
	PTcurve.delete()
	PTcurve = gcurve(color=color.red,label="PT1")

# Button widget for graph reset
resetbutton = button(bind=reset,text="Reset graph")

while True:
	try:
			ser = serial.Serial('/dev/ttyUSB0',115200,timeout=10)
			print("Connected to /dev/ttyUSB0")
			while True:
					# Reads, converts to string and strips trailing spaces
					raw = ser.readline()
					line = raw.decode('utf-8').rstrip()
					print(line)
					# print to console for saving later
					# Split into list of strings (the words)
					words = line.split(",")
					try:
						# Time is first so it becomes index 0
						t = int(words[0])
						# Voltage reading, parsed to float
						volts = float(words[2])
					except:
						t=0
						volts=0
					# Applying calibration equation to find pressure reading
					pressure = (volts - 500)/1000 * 500/4 + offset
					PTcurve.plot(t/1000,pressure)
	except serial.SerialException as e:
		print(f"Connection lost: {e}")
		ser.close()
	print("Reconnecting in 2s...")
	time.sleep(2)

serial.close('/dev/ttyUSB0')
