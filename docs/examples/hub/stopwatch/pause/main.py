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
    if Button.LEFT in hub.buttons.pressed():
        stopwatch.pause()
    print(stopwatch.time())
    wait(200)
