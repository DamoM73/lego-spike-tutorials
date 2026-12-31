from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

# Functions
def start_feed():
    feeder_motor.reset_angle(0)
    feeder_motor.run(200)

def stop_feed():
    feeder_motor.stop()

# Setup
hub = PrimeHub()
feeder_motor = Motor(Port.E, Direction.CLOCKWISE)
stop_sensor = ForceSensor(Port.B)
running = False

# Main loop
while True:
    # Input
    pressed = hub.buttons.pressed()

    # Process and output
    if not running:
        if Button.LEFT in pressed:
            start_feed()
            running = True
    else:
        if stop_sensor.pressed() or feeder_motor.angle() >= 270:
            stop_feed()
            running = False
