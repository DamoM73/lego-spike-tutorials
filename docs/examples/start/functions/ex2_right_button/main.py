# Exercise 2
# Can you change choose_colour() so it returns blue when the right button is
# pressed? The left button should still return red.
#

from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

# Functions
def choose_colour(pressed):
    if Button.LEFT in pressed:
        return Color.RED
    else:
        return Color.GREEN

# Setup
hub = PrimeHub()

# Main loop
while True:
    # Input
    pressed = hub.buttons.pressed()

    # Process
    colour = choose_colour(pressed)

    # Output
    hub.light.on(colour)
