from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

# Functions
def show_light(colour, time):
    hub.light.on(colour)
    wait(time)

# Setup
hub = PrimeHub()

# Main loop
while True:
    show_light(Color.GREEN, 3000)
    show_light(Color.YELLOW, 1000)
    show_light(Color.RED, 3000)
