# Exercise 3
# What happens if we delete the line flash_green() from the main loop, but
# keep the function? Why do you think this happens?
#

from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

# Functions
def flash_green():
    hub.light.on(Color.GREEN)
    wait(500)
    hub.light.off()
    wait(500)

# Setup
hub = PrimeHub()

# Main loop
while True:
    flash_green()
    hub.speaker.beep()
    wait(1000)
