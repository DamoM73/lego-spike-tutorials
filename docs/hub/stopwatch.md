# StopWatch

!!! learn "On this page we will learn"
    - how to create a stopwatch and read its time
    - how to pause, resume and reset it
    - how to change milliseconds into seconds

!!! terms "Terminology"
    - **elapsed time** – the time that has passed since we started measuring.

A `StopWatch` measures **elapsed time**, just like the stopwatch on a phone, so our programs can tell how long something has taken.

Possible uses:

- timing how long a journey takes
- making something happen after a set time
- measuring how fast someone reacts

## Connect it

The stopwatch is part of the Pybricks code, not a device, so there is nothing to connect.

- See [Setup](../start/setup.md#create-and-run-a-program) for how to create and run each example.
- The stopwatch measures time in milliseconds. There are 1000 milliseconds in 1 second.

## Set it up

We import the Pybricks commands, then create the hub and the stopwatch in the setup. `StopWatch` is imported on line 5:

```python linenums="1"
from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

# Setup
hub = PrimeHub()
stopwatch = StopWatch()
```

The stopwatch starts running as soon as we create it.

!!! tip "`wait()` or `StopWatch`?"
    `wait()` stops the program until the time is up. A stopwatch lets the main loop keep checking buttons and sensors while the time passes.

## Methods

| Method | Parameters | Returns | Description |
| --- | --- | --- | --- |
| `time()` | none | int (ms) | How long the stopwatch has been running |
| `pause()` | none | none | Pauses the stopwatch |
| `resume()` | none | none | Starts a paused stopwatch again |
| `reset()` | none | none | Sets the time back to 0 |

### `time()`

Returns how long the stopwatch has been running, in milliseconds. Any time it spends paused isn't counted.

```python linenums="1"
--8<-- "examples/hub/stopwatch/time/main.py"
```

!!! primm "PRIMM"
    1. **Predict** what you think will happen. Be specific.
    2. **Run** the program and watch the terminal.
    3. Time to **investigate** the code. What does each line do?

??? note "Code explanation"
    - **lines 1–5** → import the Pybricks commands for the hub, motors, sensors, settings and timing.
    - **line 8** → creates the hub and names it `hub`.
    - **line 9** → creates a stopwatch, names it `stopwatch` and starts it running.
    - **line 12** → starts the main loop, which repeats forever.
    - **line 13** → prints the elapsed time in milliseconds.
    - **line 14** → waits 200 milliseconds so the terminal isn't flooded with readings.

### `pause()`

Pauses the stopwatch. The time stays the same until we resume or reset the stopwatch.

```python linenums="1"
--8<-- "examples/hub/stopwatch/pause/main.py"
```

!!! primm "PRIMM"
    1. **Predict** what you think will happen. Be specific.
    2. **Run** the program. Watch the terminal, then press the left button.
    3. Time to **investigate** the code. What does each line do?

??? note "Code explanation"
    - **lines 1–5** → import the Pybricks commands for the hub, motors, sensors, settings and timing.
    - **line 8** → creates the hub and names it `hub`.
    - **line 9** → creates a stopwatch, names it `stopwatch` and starts it running.
    - **line 12** → starts the main loop, which repeats forever.
    - **line 13** → checks if the left button is being pressed…
    - **line 14** → …if it is, pauses the stopwatch.
    - **line 15** → prints the elapsed time in milliseconds.
    - **line 16** → waits 200 milliseconds before the next reading.

### `resume()`

Starts a paused stopwatch again. It carries on from the time it was paused at. In this example, we pause the stopwatch in the setup so it doesn't start until we're ready.

```python linenums="1"
--8<-- "examples/hub/stopwatch/resume/main.py"
```

!!! primm "PRIMM"
    1. **Predict** what you think will happen. Be specific.
    2. **Run** the program. Watch the terminal, then press the right button.
    3. Time to **investigate** the code. What does each line do?

??? note "Code explanation"
    - **lines 1–5** → import the Pybricks commands for the hub, motors, sensors, settings and timing.
    - **line 8** → creates the hub and names it `hub`.
    - **line 9** → creates a stopwatch, names it `stopwatch` and starts it running.
    - **line 10** → pauses the stopwatch straight away.
    - **line 13** → starts the main loop, which repeats forever.
    - **line 14** → checks if the right button is being pressed…
    - **line 15** → …if it is, starts the stopwatch again.
    - **line 16** → prints the elapsed time in milliseconds.
    - **line 17** → waits 200 milliseconds before the next reading.

### `reset()`

Sets the time back to `0`. It doesn't pause or resume the stopwatch: a running stopwatch keeps running from 0, and a paused one stays paused at 0.

This example shows the time in seconds. `// 1000` divides the time by 1000 and keeps only the whole number, which changes milliseconds into whole seconds. For example, `2700 // 1000` gives `2`.

```python linenums="1"
--8<-- "examples/hub/stopwatch/reset/main.py"
```

!!! primm "PRIMM"
    1. **Predict** what you think will happen. Be specific.
    2. **Run** the program. Wait a few seconds, then press the left button.
    3. Time to **investigate** the code. What does each line do?

??? note "Code explanation"
    - **lines 1–5** → import the Pybricks commands for the hub, motors, sensors, settings and timing.
    - **line 8** → creates the hub and names it `hub`.
    - **line 9** → creates a stopwatch, names it `stopwatch` and starts it running.
    - **line 12** → starts the main loop, which repeats forever.
    - **line 14** → gets the buttons that are being pressed right now and stores them in `pressed`.
    - **line 17** → checks if the left button is one of the pressed buttons…
    - **line 18** → …if it is, sets the stopwatch back to `0`.
    - **line 19** → changes the elapsed time into whole seconds and stores it in `seconds`.
    - **line 22** → shows the number of seconds on the display.
    - **line 23** → waits 200 milliseconds before the loop starts again.

!!! warning "The display only counts to 99"
    The light matrix shows whole numbers only up to 99. To measure for longer than 99 seconds, print the time in the terminal instead.

## Documentation

Documentation is the official guide written by the people who made the code library, and we can use it to look up every method and its parameters, including ones that aren't covered on this page.

- [Pybricks — Timing tools](https://docs.pybricks.com/en/stable/tools/index.html)

## Exercises

!!! primm "PRIMM"
    Time to **modify** the code and see what happens.

Starter files are in the `stopwatch` folder of your tutorial files. Solutions are on the [Exercise Solutions](../reference/solutions.md#stopwatch) page.

### Exercise 1

Starter: `stopwatch/ex1_timer`

Can you create a timer? It should:

- show `0` when the program starts
- start timing from 0 when the left button is pressed
- stop when the right button is pressed, and keep showing the time
- show the time in whole seconds

### Exercise 2

Starter: `stopwatch/ex2_ten_seconds`

Can you make the hub beep every 10 seconds, while the status light turns blue whenever the left button is held down? The light should respond straight away, so `wait()` won't work here.

### Exercise 3

Starter: `stopwatch/ex3_in_the_loop`

What happens if we move `stopwatch = StopWatch()` into the main loop? Why do you think this happens?
