# Exercise 3
# What happens if we move stopwatch = StopWatch() into the main loop? Why do
# you think this happens?
#

from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

# Setup
hub = PrimeHub()
stopwatch = StopWatch()

# Main loop
while True:
    print(stopwatch.time())
    wait(200)
