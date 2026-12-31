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
    if stopwatch.time() >= 10000:
        hub.speaker.beep()
        stopwatch.reset()

    if Button.LEFT in hub.buttons.pressed():
        hub.light.on(Color.BLUE)
    else:
        hub.light.off()
