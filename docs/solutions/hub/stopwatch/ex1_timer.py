from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

# Setup
hub = PrimeHub()
stopwatch = StopWatch()
stopwatch.pause()
stopwatch.reset()

# Main loop
while True:
    # Input
    pressed = hub.buttons.pressed()

    # Process
    if Button.LEFT in pressed:
        stopwatch.reset()
        stopwatch.resume()
    elif Button.RIGHT in pressed:
        stopwatch.pause()
    seconds = stopwatch.time() // 1000

    # Output
    hub.display.number(seconds)
    wait(100)
