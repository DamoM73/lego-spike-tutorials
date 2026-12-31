from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

# Functions
def start_feed():
    feeder_motor.reset_angle(0)
    feeder_motor.run(200)

# Setup
hub = PrimeHub()
feeder_motor = Motor(Port.E, Direction.CLOCKWISE)
start_feed()

# Main loop
while True:
    pass
