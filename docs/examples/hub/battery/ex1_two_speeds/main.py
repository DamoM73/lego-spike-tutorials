# Exercise 1
# Can you compare the battery current when the motor runs slowly and when it
# runs fast? Run the left motor at 200 and then at 800 degrees per second, for
# 1 second each, and print the current each time. Which speed uses more?
#

from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

# Setup
hub = PrimeHub()
left_motor = Motor(Port.E, Direction.COUNTERCLOCKWISE)

# Main loop
while True:
    pass
