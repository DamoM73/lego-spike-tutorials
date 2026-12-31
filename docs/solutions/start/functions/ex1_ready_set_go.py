from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

# Functions
def show_count(number, frequency):
    hub.display.number(number)
    hub.speaker.beep(frequency, 200)
    wait(500)

# Setup
hub = PrimeHub()

# Main loop
while True:
    show_count(3, 400)
    show_count(2, 400)
    show_count(1, 400)
    show_count(0, 800)
    wait(2000)
