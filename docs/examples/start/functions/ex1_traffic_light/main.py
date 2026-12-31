# Exercise 1
# Can you write a function called show_light that turns the status light on in
# a colour and then waits? It should have two parameters: the colour and the
# time in milliseconds. Use it to make the traffic light program shorter.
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
    hub.light.on(Color.GREEN)
    wait(3000)
    hub.light.on(Color.YELLOW)
    wait(1000)
    hub.light.on(Color.RED)
    wait(3000)
