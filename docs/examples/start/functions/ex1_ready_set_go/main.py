# Exercise 1
# The starter program counts down to the start of a race. Can you write a
# function called show_count that shows a number, plays a beep and then waits
# half a second? It should have two parameters: the number and the frequency
# of the beep. Use it to make the program shorter.
#

from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

# Setup
hub = PrimeHub()

# Main loop
while True:
    hub.display.number(3)
    hub.speaker.beep(400, 200)
    wait(500)
    hub.display.number(2)
    hub.speaker.beep(400, 200)
    wait(500)
    hub.display.number(1)
    hub.speaker.beep(400, 200)
    wait(500)
    hub.display.number(0)
    hub.speaker.beep(800, 200)
    wait(500)
    wait(2000)
