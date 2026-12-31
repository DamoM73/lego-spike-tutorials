# Drink Mixer

!!! learn "On this page we will learn"
    - how to plan a program that uses functions
    - how to use a flag variable to remember what the machine is doing
    - how to turn pseudocode into code, one line at a time
    - how to stop a motor with a timer or a button

!!! terms "Terminology"
    - **flag variable** – a variable that stores `True` or `False` to control part of a program, such as `mixing` remembering whether the motor is turning.
    - **nested if statement** – an `if` statement placed inside another `if` statement, which creates more paths that each need testing.

In this project we'll plan and build the program for a drink mixer. We'll use the same planning steps as [Developing Robot Code](developing-code.md), but this time our plan has functions, a **flag variable** and a way to stop the motor early.

!!! tip "Scenario"
    A smoothie shop wants a machine that stirs a drink for 5 seconds. A motor turns a paddle in the cup. The person making the drink can also stop the machine early.

## What you need

- a motor in **Port E**
- these pages: [Functions](../start/functions.md), [Buttons](../hub/buttons.md), [StopWatch](../hub/stopwatch.md) and [Motor](../motors/motor.md)

We don't need to build a mixer. The class robot works too, because the left wheel can stand in for the paddle.

!!! warning "Lift the robot off the desk"
    If we use the class robot, the left wheel turns when the program runs. Hold the robot up, or rest it on something so its wheels don't touch the desk.

## Plan

### Step 1: Identify the requirements

The mixer needs to:

1. wait until the left button is pressed
2. turn the motor for 5 seconds, then stop
3. stop straight away if the right button is pressed while the motor is turning
4. ignore the left button while the motor is turning
5. be ready to mix another drink

### Step 2: Create an IPO table

| Input | Process | Output |
| --- | --- | --- |
| Left button | If the mixer isn't mixing, start it | Motor turns |
| Time on the stopwatch | If it is 5 seconds or more, stop the mixer | Motor stops |
| Right button | If it is pressed while the mixer is mixing, stop the mixer | Motor stops |

What each input does depends on whether the mixer is already mixing, so our program has to remember that. We use a **flag variable** called `mixing`. It stores `True` while the motor is turning and `False` when it isn't.

### Step 3: Draw a flowchart

Draw your own flowchart for the mixer. See [Flowcharts](flowcharts.md) for what each symbol means and how to show a function.

### Step 4: Write pseudocode

This time we write our pseudocode as comments. That way it can stay in our program, and we can add the code under each line.

```text
# Functions
# start_mixer: set the stopwatch to 0, start the motor
# stop_mixer: stop the motor

# Setup
# Set up the hub, the motor and the stopwatch
# Set mixing to False

# Main loop
# Repeat forever
#     Get the pressed buttons
#     If mixing is False
#         If the left button is pressed
#             Call start_mixer
#             Set mixing to True
#     Otherwise
#         If the right button is pressed or the time is 5 seconds or more
#             Call stop_mixer
#             Set mixing to False
```

The left button is checked by a **nested if statement**: an `if` inside another `if`. The program only checks the left button when `mixing` is `False`, so pressing it while the motor is turning does nothing. That meets requirement 4.

## Build it

We build the program in small steps and test each one before moving on. Each line of our pseudocode stays in the program as a comment, with its code underneath.

### Step 1: Test the first function

We start with one function, `start_mixer()`, and call it once in the setup to check that it works.

```python linenums="1"
--8<-- "examples/planning/drink_mixer/step1_first_function/main.py"
```

!!! primm "PRIMM"
    1. **Predict** what you think will happen. Be specific.
    2. **Run** the program. Press the centre button to stop the program.
    3. Time to **investigate** the code. What does each line do?

??? note "Code explanation"
    - **lines 1–5** → import the Pybricks commands for the hub, motors, sensors, settings and timing.
    - **line 9** → defines a function called `start_mixer`.
    - **line 10** → sets the stopwatch to `0`, so each drink is timed from its own start.
    - **line 11** → starts the motor turning at 500 degrees per second.
    - **line 15** → creates the hub and names it `hub`.
    - **line 16** → creates the motor in Port E, with clockwise as its positive direction, and names it `mixer_motor`.
    - **line 17** → creates a stopwatch and names it `stopwatch`.
    - **line 18** → calls `start_mixer()` once, to test it.
    - **line 21** → starts the main loop, which repeats forever.
    - **line 22** → does nothing yet. `pass` is a placeholder so the loop isn't empty.

Does the mixer do everything we planned yet? What does our program still need?

### Step 2: Start and finish a drink

Now we add `stop_mixer()`, the flag variable and the main loop. The left button starts the mixer, and the stopwatch ends it. We'll add the right button in step 3, so that part of the pseudocode isn't here yet.

```python linenums="1"
--8<-- "examples/planning/drink_mixer/step2_start_and_finish/main.py"
```

!!! primm "PRIMM"
    1. **Predict** what you think will happen. Be specific.
    2. **Run** the program. Press the left button, wait for the motor to stop, then press it again.
    3. Time to **investigate** the code. What does each line do?

??? note "Code explanation"
    - **lines 1–5** → import the Pybricks commands for the hub, motors, sensors, settings and timing.
    - **line 9** → defines a function called `start_mixer`.
    - **line 10** → sets the stopwatch to `0`, so each drink is timed from its own start.
    - **line 11** → starts the motor turning at 500 degrees per second.
    - **line 14** → defines a function called `stop_mixer`.
    - **line 15** → stops the motor.
    - **line 19** → creates the hub and names it `hub`.
    - **line 20** → creates the motor in Port E, with clockwise as its positive direction, and names it `mixer_motor`.
    - **line 21** → creates a stopwatch and names it `stopwatch`.
    - **line 24** → creates the flag variable `mixing` and sets it to `False`, because the motor isn't turning yet.
    - **line 28** → starts the main loop, which repeats forever.
    - **line 30** → gets the buttons that are being pressed right now and stores them in `pressed`.
    - **line 33** → checks if the mixer isn't mixing…
    - **line 35** → …if it isn't, checks if the left button is one of the pressed buttons…
    - **line 37** → …if it is, calls `start_mixer()` to start the motor…
    - **line 39** → …and sets `mixing` to `True` to remember that the motor is turning.
    - **line 41** → if the mixer is mixing…
    - **line 43** → …checks if 5 seconds (5000 milliseconds) or more have passed…
    - **line 45** → …if they have, calls `stop_mixer()` to stop the motor…
    - **line 47** → …and sets `mixing` to `False`, ready for the next drink.

The motor should turn for about 5 seconds for each press.

### Step 3: Add the stop button

Finally, we check the right button while the mixer is mixing. We use `or`, so either the button or the time can stop it.

```python linenums="1"
--8<-- "examples/planning/drink_mixer/step3_stop_button/main.py"
```

!!! primm "PRIMM"
    1. **Predict** what you think will happen. Be specific.
    2. **Run** the program. Press the left button, then press the right button while the motor is turning.
    3. Time to **investigate** the code. What does each line do?

??? note "Code explanation"
    - **lines 1–5** → import the Pybricks commands for the hub, motors, sensors, settings and timing.
    - **line 9** → defines a function called `start_mixer`.
    - **line 10** → sets the stopwatch to `0`, so each drink is timed from its own start.
    - **line 11** → starts the motor turning at 500 degrees per second.
    - **line 14** → defines a function called `stop_mixer`.
    - **line 15** → stops the motor.
    - **line 19** → creates the hub and names it `hub`.
    - **line 20** → creates the motor in Port E, with clockwise as its positive direction, and names it `mixer_motor`.
    - **line 21** → creates a stopwatch and names it `stopwatch`.
    - **line 24** → creates the flag variable `mixing` and sets it to `False`, because the motor isn't turning yet.
    - **line 28** → starts the main loop, which repeats forever.
    - **line 30** → gets the buttons that are being pressed right now and stores them in `pressed`.
    - **line 33** → checks if the mixer isn't mixing…
    - **line 35** → …if it isn't, checks if the left button is one of the pressed buttons…
    - **line 37** → …if it is, calls `start_mixer()` to start the motor…
    - **line 39** → …and sets `mixing` to `True` to remember that the motor is turning.
    - **line 41** → if the mixer is mixing…
    - **line 43** → …checks if the right button is pressed or 5 seconds or more have passed…
    - **line 45** → …if either is true, calls `stop_mixer()` to stop the motor…
    - **line 47** → …and sets `mixing` to `False`, ready for the next drink.

The motor should stop as soon as the right button is pressed. All of our pseudocode is now in the program, so anyone reading the code can see the plan behind it.

## Test it

Our finished program has several paths, and each one needs testing. Go to [Testing and Debugging](testing-debugging.md), where we trace this program and test it with a set of test cases.

## Extend it

- Can you make the status light red while the mixer is mixing and green when it's ready?
- Can you count the drinks and show the count on the display?
- Can you make the hub beep when a drink is finished?
- What happens if `start_mixer()` uses `run_time(500, 5000)` instead of `run(500)`? Predict what each button will do, then try it.

For each new feature, update your IPO table and pseudocode first, then change the code.
