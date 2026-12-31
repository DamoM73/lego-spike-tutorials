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
