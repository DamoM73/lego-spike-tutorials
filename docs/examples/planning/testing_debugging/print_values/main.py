from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

# Functions
def start_mixer():
    stopwatch.reset()
    mixer_motor.run(500)

def stop_mixer():
    mixer_motor.stop()

# Setup
hub = PrimeHub()
mixer_motor = Motor(Port.E, Direction.CLOCKWISE)
stopwatch = StopWatch()
mixing = False

# Main loop
while True:
    # Input
    pressed = hub.buttons.pressed()
    print(mixing, stopwatch.time())

    # Process and output
    if not mixing:
        if Button.LEFT in pressed:
            start_mixer()
    else:
        if stopwatch.time() >= 5000:
            stop_mixer()
            mixing = False

    wait(200)
