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

# Setup
# Set up the hub, the motor and the stopwatch
hub = PrimeHub()
mixer_motor = Motor(Port.E, Direction.CLOCKWISE)
stopwatch = StopWatch()
start_mixer()

# Main loop
while True:
    pass
