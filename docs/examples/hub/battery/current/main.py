from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

# Setup
hub = PrimeHub()
left_motor = Motor(Port.E, Direction.COUNTERCLOCKWISE)

# Main loop
while True:
    print("Before:", hub.battery.current())
    left_motor.run(500)
    wait(1000)
    print("During:", hub.battery.current())
    left_motor.stop()
    wait(1000)
    print("After:", hub.battery.current())
    wait(2000)
