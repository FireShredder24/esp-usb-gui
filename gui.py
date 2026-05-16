import serial
import time
from vpython import *

ser = 0
PTgraph = graph(title="Pressure readings",xtitle="Time(s)",ytitle="Pressure (psig)",fast=True)
PTcurve = gcurve(graph=PTgraph, color=color.red,label="PT1")

LCgraph = graph(title="Load cell thrust",xtitle="Time(s)",ytitle="Thrust(lb)",fast=True)
LCcurve = gcurve(graph=LCgraph, color=color.blue,label="LC1")

# Calibration offset (psi)
offset = 0
offsetLC = 0

# Called upon user entering calibration offset increment
def calibrate(evt):
	# pull offset from global scope
	global offset
	# extract number from widget event
	inc = evt.number
	# check for validity first
	if inc != None:
		offset = offset + inc

def calibrateLC(evt):
	global offsetLC
	inc = evt.number
	if inc != None:
		offsetLC = offsetLC + inc


# Resets graph curve to strip old data
def reset():
	global PTcurve
	PTcurve.delete()
	PTcurve = gcurve(graph=PTgraph, color=color.red,label="PT1")

def resetLC():
	global LCcurve
	LCcurve.delete()
	LCcurve = gcurve(graph=LCgraph, color=color.blue,label="LC1")

wtext(text="Pressure transducer reading:  ")
PTreadout = wtext(text="0.0")
wtext(text="psig  ")
# text input widget for calibration offsets
calibratewidget = winput(bind=calibrate,text="Cal PT",type='numeric')
# Button widget for graph reset
resetbutton = button(bind=reset,text="Reset PT graph")

# spacer
scene.append_to_caption('\n')

wtext(text="Load cell reading:  ")
LCreadout = wtext(text="0.0")
wtext(text="lb  ")
calibrateLCwidget = winput(bind=calibrateLC,text="Cal LC",type='numeric')
resetLCbutton = button(bind=resetLC,text="Reset LC graph")
while True:
	try:
			ser = serial.Serial('/dev/ttyUSB0',115200,timeout=10)
			print("Connected to /dev/ttyUSB0")
			while True:
					# Reads, converts to string and strips trailing spaces
					raw = ser.readline().decode('utf-8').rstrip()
					# print to console for saving later
					# Split into list of strings (the words)
					words = raw.split(",")
					try:
						# Time is first so it becomes index 0
						t = int(words[0])
						# Voltage reading, parsed to float
						volts = float(words[2])
						voltsLC = float(words[4])
					except:
						t=0
						volts=0
						voltsLC=0
					# Applying calibration equation to find pressure reading
					pressure = (volts - 0.5) * 500/4 + offset
					thrust = voltsLC*366.33907 - 210.58092
					PTcurve.plot(t/1000,pressure)
					LCcurve.plot(t/1000,thrust)
					PTreadout.text = f"{pressure:0.1f}"
					LCreadout.text = f"{thrust:0.1f}"
					print(f"{raw},{PTreadout.text},{LCreadout.text}")
	except serial.SerialException as e:
		print(f"Connection lost: {e}")
		ser.close()
	print("Reconnecting in 2s...")
	time.sleep(2)

serial.close('/dev/ttyUSB0')
