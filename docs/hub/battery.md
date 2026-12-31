# Battery

!!! learn "On this page we will learn"
    - how to read the battery's voltage and current
    - how to compare the current when a motor is still and when it is running

!!! terms "Terminology"
    - **current** – how much electricity is flowing, measured in milliamps (mA) on the hub.
    - **voltage** – how strongly a battery pushes electricity around a circuit, measured in millivolts (mV) on the hub.

The hub's battery powers the hub, the motors and the sensors. Our programs can measure the battery's **voltage** and the **current** it is supplying.

Possible uses:

- checking the battery before a long run
- comparing how much current different motor speeds use
- finding which parts of a program use the most current

## Connect it

The battery is built into the hub, so we don't need to connect anything.

- See [Setup](../start/setup.md#create-and-run-a-program) for how to create and run each example.
- The `current()` example and the exercise also use the left motor in **Port E**. Lift the robot off the desk before running them, because the left wheel will turn.

## Set it up

The battery is part of the hub. We import the Pybricks commands, then create the hub in the setup:

```python linenums="1"
from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

# Setup
hub = PrimeHub()
```

## Methods

| Method | Parameters | Returns | Description |
| --- | --- | --- | --- |
| `hub.battery.voltage()` | none | int (mV) | The voltage of the battery |
| `hub.battery.current()` | none | int (mA) | The current the battery is supplying |

### `voltage()`

Returns the voltage of the battery in millivolts. There are 1000 millivolts in 1 volt.

```python linenums="1"
--8<-- "examples/hub/battery/voltage/main.py"
```

!!! primm "PRIMM"
    1. **Predict** what you think will happen. Be specific.
    2. **Run** the program and watch the terminal.
    3. Time to **investigate** the code. What does each line do?

??? note "Code explanation"
    - **lines 1–5** → import the Pybricks commands for the hub, motors, sensors, settings and timing.
    - **line 8** → creates the hub and names it `hub`.
    - **line 11** → starts the main loop, which repeats forever.
    - **line 12** → prints the battery's voltage in millivolts.
    - **line 13** → waits 1000 milliseconds (1 second) before the next reading.

### `current()`

Returns the current the battery is supplying right now, in milliamps. This example reads the current before, during and after the left motor runs, so we can compare them.

```python linenums="1"
--8<-- "examples/hub/battery/current/main.py"
```

!!! primm "PRIMM"
    1. **Predict** what you think will happen. Be specific.
    2. **Run** the program. Watch the terminal and compare the three readings.
    3. Time to **investigate** the code. What does each line do?

??? note "Code explanation"
    - **lines 1–5** → import the Pybricks commands for the hub, motors, sensors, settings and timing.
    - **line 8** → creates the hub and names it `hub`.
    - **line 9** → creates the left motor in Port E, with anticlockwise as its positive direction.
    - **line 12** → starts the main loop, which repeats forever.
    - **line 13** → prints the current before the motor runs.
    - **line 14** → starts the left motor turning at 500 degrees per second.
    - **line 15** → waits 1000 milliseconds (1 second) while the motor keeps turning.
    - **line 16** → prints the current while the motor is running.
    - **line 17** → stops the motor.
    - **line 18** → waits 1 second so the motor can come to a stop.
    - **line 19** → prints the current after the motor has stopped.
    - **line 20** → waits 2 seconds before the loop starts again.

!!! tip "Take more than one reading"
    Readings can change from moment to moment, so take several and compare them.

## Documentation

Documentation is the official guide written by the people who made the code library, and we can use it to look up every method and its parameters, including ones that aren't covered on this page.

- [Pybricks — Prime Hub battery](https://docs.pybricks.com/en/stable/hubs/primehub.html#pybricks.hubs.PrimeHub.battery.voltage)

## Exercises

!!! primm "PRIMM"
    Time to **modify** the code and see what happens.

Starter files are in the `battery` folder of your tutorial files. Solutions are on the [Exercise Solutions](../reference/solutions.md#battery) page.

### Exercise 1

Starter: `battery/ex1_two_speeds`

Can you compare the battery current when the motor runs slowly and when it runs fast? Run the left motor at 200 and then at 800 degrees per second, for 1 second each, and print the current each time. Which speed uses more?
