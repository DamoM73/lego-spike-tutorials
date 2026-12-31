# Fish Feeder

!!! learn "On this page we will learn"
    - how to plan a program that uses functions
    - how to use a flag variable to remember what the robot is doing
    - how to stop a motor partway through its movement
    - why `run()` lets us check a sensor and `run_angle()` doesn't

!!! terms "Terminology"
    - **flag variable** – a variable that stores `True` or `False` to control part of a program, such as `running` remembering whether the motor is turning.
    - **nested if statement** – an `if` statement placed inside another `if` statement, which creates more paths that each need testing.

In this project we'll plan and build the program for an automatic fish feeder. We'll use the same planning steps as [Developing Robot Code](developing-code.md), but this time our plan has functions, a **flag variable** and a way to stop the motor early.

!!! tip "Scenario"
    An automatic feeder turns a drum to drop food into a fish tank. A 12-tooth gear on the motor turns a 36-tooth gear on the drum, so the motor turns 270° to turn the drum 90°.

The drum's gear has three times as many teeth as the motor's gear, so the motor has to turn three times as far as the drum: 3 × 90° = 270°.

## What you need

- a motor in **Port E**
- the force sensor in **Port B**, which is our stop sensor
- these pages: [Functions](../start/functions.md), [Motor](../motors/motor.md), [Motor as a Sensor](../motors/motor-sensor.md) and [Force Sensor](../sensors/force.md)

We don't need to build a feeder. The class robot works too, because the left wheel can stand in for the drum.

!!! warning "Lift the robot off the desk"
    If we use the class robot, the left wheel turns when the program runs. Hold the robot up, or rest it on something so its wheels don't touch the desk.

## Plan

### Step 1: Identify the requirements

The feeder needs to:

1. wait until the left button is pressed
2. turn the motor 270°, then stop
3. stop straight away if the force sensor is pressed while the motor is turning
4. ignore the left button while the motor is turning
5. be ready to feed again

### Step 2: Create an IPO table

| Input | Process | Output |
| --- | --- | --- |
| Left button | If the motor isn't running, start a feed | Motor turns |
| Motor angle | If the angle is 270 or more, end the feed | Motor stops |
| Force sensor | If it is pressed while the motor is running, end the feed | Motor stops |

Two of these processes depend on whether the motor is running, so our program has to remember that. We use a **flag variable** called `running`. It stores `True` while the motor is turning and `False` when it isn't.

### Step 3: Draw a flowchart

Draw your own flowchart for the feeder. See [Flowcharts](flowcharts.md) for what each symbol means and how to show a function.

### Step 4: Write pseudocode

This time we write our pseudocode as comments. That way it can stay in our program, and we can add the code under each line.

```text
# Functions
# start_feed: set the motor angle to 0, start the motor
# stop_feed: stop the motor

# Setup
# Set up the hub, the motor and the stop sensor
# Set running to False

# Main loop
# Repeat forever
#     If running is False
#         If the left button is pressed
#             Call start_feed
#             Set running to True
#     Otherwise
#         If the stop sensor is pressed or the motor angle is 270 or more
#             Call stop_feed
#             Set running to False
```

The left button is checked by a **nested if statement**: an `if` inside another `if`. The program only checks the left button when `running` is `False`, so pressing it while the motor is turning does nothing. That meets requirement 4.

## Build it

We build the program in small steps and test each one before moving on.

### Step 1: Test the first function

We start with one function, `start_feed()`, and call it once in the setup to check that it works.

```python linenums="1"
--8<-- "examples/planning/fish_feeder/step1_first_function/main.py"
```

!!! primm "PRIMM"
    1. **Predict** what you think will happen. Be specific.
    2. **Run** the program. Press the centre button when you want to stop it.
    3. Time to **investigate** the code. What does each line do?

??? note "Code explanation"
    - **lines 1–5** → import the Pybricks commands for the hub, motors, sensors, settings and timing.
    - **line 8** → defines a function called `start_feed`.
    - **line 9** → sets the motor's angle to `0`, so each feed is measured from its own start.
    - **line 10** → starts the motor turning at 200 degrees per second.
    - **line 13** → creates the hub and names it `hub`.
    - **line 14** → creates the motor in Port E, with clockwise as its positive direction, and names it `feeder_motor`.
    - **line 15** → calls `start_feed()` once, to test it.
    - **line 18** → starts the main loop, which repeats forever.
    - **line 19** → does nothing yet. `pass` is a placeholder so the loop isn't empty.

The motor should turn and keep going, because nothing tells it to stop. Stop the program with the centre button.

### Step 2: Start and finish a feed

Now we add `stop_feed()`, the flag variable and the main loop. The left button starts a feed, and the motor's angle ends it.

```python linenums="1"
--8<-- "examples/planning/fish_feeder/step2_start_and_finish/main.py"
```

!!! primm "PRIMM"
    1. **Predict** what you think will happen. Be specific.
    2. **Run** the program. Press the left button, wait for the motor to stop, then press it again.
    3. Time to **investigate** the code. What does each line do?

??? note "Code explanation"
    - **lines 1–5** → import the Pybricks commands for the hub, motors, sensors, settings and timing.
    - **line 8** → defines a function called `start_feed`.
    - **line 9** → sets the motor's angle to `0`, so each feed is measured from its own start.
    - **line 10** → starts the motor turning at 200 degrees per second.
    - **line 12** → defines a function called `stop_feed`.
    - **line 13** → stops the motor.
    - **line 16** → creates the hub and names it `hub`.
    - **line 17** → creates the motor in Port E, with clockwise as its positive direction, and names it `feeder_motor`.
    - **line 18** → creates the flag variable `running` and sets it to `False`, because the motor isn't turning yet.
    - **line 21** → starts the main loop, which repeats forever.
    - **line 23** → gets the buttons that are being pressed right now and stores them in `pressed`.
    - **line 26** → checks if the motor isn't running…
    - **line 27** → …if it isn't, checks if the left button is one of the pressed buttons…
    - **line 28** → …if it is, calls `start_feed()` to start the motor…
    - **line 29** → …and sets `running` to `True` to remember that the motor is turning.
    - **line 30** → if the motor is running…
    - **line 31** → …checks if it has turned 270 degrees or more…
    - **line 32** → …if it has, calls `stop_feed()` to stop the motor…
    - **line 33** → …and sets `running` to `False`, ready for the next feed.

The motor should turn about 270° for each press.

!!! tip "`run()` or `run_angle()`?"
    `run_angle()` makes the program wait until the turn is finished, so it can't check the stop sensor. `run()` starts the motor and lets the main loop keep checking.

### Step 3: Add the stop sensor

Finally, we create the stop sensor in the setup and check it while the motor is running. We use `or`, so either the sensor or the angle can end the feed.

```python linenums="1"
--8<-- "examples/planning/fish_feeder/step3_stop_sensor/main.py"
```

!!! primm "PRIMM"
    1. **Predict** what you think will happen. Be specific.
    2. **Run** the program. Press the left button, then press the force sensor while the motor is turning.
    3. Time to **investigate** the code. What does each line do?

??? note "Code explanation"
    - **lines 1–5** → import the Pybricks commands for the hub, motors, sensors, settings and timing.
    - **line 8** → defines a function called `start_feed`.
    - **line 9** → sets the motor's angle to `0`, so each feed is measured from its own start.
    - **line 10** → starts the motor turning at 200 degrees per second.
    - **line 12** → defines a function called `stop_feed`.
    - **line 13** → stops the motor.
    - **line 16** → creates the hub and names it `hub`.
    - **line 17** → creates the motor in Port E, with clockwise as its positive direction, and names it `feeder_motor`.
    - **line 18** → creates the force sensor in Port B and names it `stop_sensor`.
    - **line 19** → creates the flag variable `running` and sets it to `False`, because the motor isn't turning yet.
    - **line 22** → starts the main loop, which repeats forever.
    - **line 24** → gets the buttons that are being pressed right now and stores them in `pressed`.
    - **line 27** → checks if the motor isn't running…
    - **line 28** → …if it isn't, checks if the left button is one of the pressed buttons…
    - **line 29** → …if it is, calls `start_feed()` to start the motor…
    - **line 30** → …and sets `running` to `True` to remember that the motor is turning.
    - **line 31** → if the motor is running…
    - **line 32** → …checks if the stop sensor is pressed or the motor has turned 270 degrees or more…
    - **line 33** → …if either is true, calls `stop_feed()` to stop the motor…
    - **line 34** → …and sets `running` to `False`, ready for the next feed.

The motor should stop as soon as the sensor is pressed.

## Test it

Our finished program has several paths, and each one needs testing. Go to [Testing and Debugging](testing-debugging.md), where we trace this program and test it with a set of test cases.

## Extend it

- Can you make the status light green while the drum is turning?
- Can you count the feeds and show the count on the display?
- Can you make the hub beep when a feed is stopped early?

For each one, update your IPO table and pseudocode first, then change the code.
