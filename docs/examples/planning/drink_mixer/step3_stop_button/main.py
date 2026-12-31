from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

# Functions
# start_mixer: set the stopwatch to 0, start the motor
def start_mixer():
    stopwatch.reset()
    mixer_motor.run(500)

# stop_mixer: stop the motor
def stop_mixer():
    mixer_motor.stop()

# Setup
# Set up the hub, the motor and the stopwatch
hub = PrimeHub()
mixer_motor = Motor(Port.E, Direction.CLOCKWISE)
stopwatch = StopWatch()

# Set mixing to False
mixing = False

# Main loop
# Repeat forever
while True:
    # Get the pressed buttons
    pressed = hub.buttons.pressed()

    # If mixing is False
    if not mixing:
        # If the left button is pressed
        if Button.LEFT in pressed:
            # Call start_mixer
            start_mixer()
            # Set mixing to True
            mixing = True
    # Otherwise
    else:
        # If the right button is pressed or the time is 5 seconds or more
        if Button.RIGHT in pressed or stopwatch.time() >= 5000:
            # Call stop_mixer
            stop_mixer()
            # Set mixing to False
            mixing = False
