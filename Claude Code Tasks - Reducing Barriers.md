# Claude Code tasks: site changes for Reducing Barriers (8.1a)

These instructions add what the Year 8 unit *Reducing Barriers* needs to *Lego Spike Python Coding*. Work in `D:\GIT\lego-spike-tutorials`. Do the tasks in order. Stop and ask Damien at each step marked **Confirm first**, and report the output of the checks after each task.

## Why these changes are needed

| The unit's lessons | What the site has now |
| --- | --- |
| Use functions in Lessons 6–9 and 27–32 | No example, exercise or solution defines a function |
| Point to a StopWatch page and its Exercise 1 in Lesson 8 | `StopWatch` is imported everywhere but never explained |
| Plan with pseudocode that has functions, a flag variable and a stop check in Lesson 27 | The pseudocode in Developing Robot Code has none of these |
| Use trace tables, test cases and a debugging routine in Lessons 27, 29 and 31 | Only a short "Test it" checklist |
| Read the battery current in Lesson 32 | Nothing about the battery |

## Rules

- Read `VSCODE_CLAUDE_TASKS.md` first. Follow its **Context** section for the class robot, folder layout, example rules, page templates and writing style. Its numbered tasks are finished, so don't do them again.
- Use the `tutorial-page-style`, `tutorial-code-files` and `tutorial-glossary-record` skills if they are installed. The site is for Year 8, so there is no need to ask for the year level.
- Before writing, read `docs/hub/buttons.md`, `docs/start/program-structure.md` and `docs/planning/developing-code.md`. Match their voice, callouts and layout.
- Copy the code in this file exactly, because the unit's slides use the same names and structure. If something looks wrong, ask before changing it.
- The order in every program that has functions is: imports, `# Functions`, `# Setup`, `# Main loop`.
- Don't add functions to the existing examples. They stay as they are.
- Don't add examples of assistive robots or robots that help people around the college. That is the students' assessment task.
- After every example, add the standard PRIMM callout and a `??? note "Code explanation"` box that covers every line of code.
- Every new content page starts with a `learn` callout. Add a `terms` callout only where a task lists new terms.
- Run Python and Zensical from the repo's virtual environment (`.venv`).

## Task 0: Create a branch and check the starting point

1. Check the working tree is clean and `main` is up to date. If there are uncommitted changes, stop and ask.
2. Create a branch called `reducing-barriers-unit`. Pushing to `main` publishes the live site, so all the work stays on this branch.
3. Run the four checks below and confirm the results before changing anything.

| Command | Expected result now |
| --- | --- |
| `python scripts/make_zip.py` | `129 programs` and no `WARNING` lines |
| `python scripts/update_starters.py` | `0 starter file(s) updated` |
| `python scripts/check_explanations.py` | `0 issue(s) found` |
| `zensical build --clean` | `No issues found` |

## Task 1: Update Program Structure

In `docs/start/program-structure.md`, replace the paragraph that starts "Every robot program on this site has the same structure" with:

> Every robot program on this site has the same structure: a **setup** section that runs once, followed by a **main loop** that runs over and over. Some programs also have a **functions** section above the setup, which we will learn about in [Functions](functions.md). Once we know this structure, we can read any example and know where to add our own code.

Change nothing else on this page.

## Task 2: Add a Functions page

Create `docs/start/functions.md`, titled `# Functions`. Use the lesson page template. In `zensical.toml`, add `{ "Functions" = "start/functions.md" }` after Program Structure.

We learnt functions with Turtle in Year 7, so write this page as a short recap that moves on to robots.

**Learning intentions**

- how to define a function and call it
- where functions go in a robot program
- how to send a value into a function with a parameter
- how to get a value back from a function with `return`

**Sections**

1. `## Define and call a function`: name a set of steps once, then call it when we need it. Defining a function doesn't run it. Use the `define_and_call` example.
2. `## Where functions go`: imports, functions, setup, main loop. Python has to read a function before we call it. A function can use the devices we create in the setup, because it only runs when it is called.
3. `## Send a value into a function`: use the `parameter` example. One function flashes any colour.
4. `## Get a value back`: use the `return_value` example. Link it to input, process and output: the function does the process step.
5. A `tip` titled "Name functions after what they do": start the name with a verb, such as `start_feed` or `flash_green`.
6. A `warning` titled "Changing a variable inside a function": setting a variable inside a function makes a new local variable, so the main program's variable doesn't change. Return the new value, or change the variable in the main loop.
7. `## Exercises`, using the wording below.

**Exercise wording**

- **Exercise 1** (`functions/ex1_traffic_light`): Can you write a function called `show_light` that turns the status light on in a colour and then waits? It should have two parameters: the colour and the time in milliseconds. Use it to make the traffic light program shorter.
- **Exercise 2** (`functions/ex2_right_button`): Can you change `choose_colour()` so it returns blue when the right button is pressed? The left button should still return red.
- **Exercise 3** (`functions/ex3_missing_call`): What happens if we delete the line `flash_green()` from the main loop, but keep the function? Why do you think this happens?

**Examples and starters**

`docs/examples/start/functions/define_and_call/main.py`

```python
from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

# Functions
def flash_green():
    hub.light.on(Color.GREEN)
    wait(500)
    hub.light.off()
    wait(500)

# Setup
hub = PrimeHub()

# Main loop
while True:
    flash_green()
```

`docs/examples/start/functions/parameter/main.py`

```python
from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

# Functions
def flash(colour):
    hub.light.on(colour)
    wait(500)
    hub.light.off()
    wait(500)

# Setup
hub = PrimeHub()

# Main loop
while True:
    flash(Color.RED)
    flash(Color.BLUE)
```

`docs/examples/start/functions/return_value/main.py`

```python
from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

# Functions
def choose_colour(pressed):
    if Button.LEFT in pressed:
        return Color.RED
    else:
        return Color.GREEN

# Setup
hub = PrimeHub()

# Main loop
while True:
    # Input
    pressed = hub.buttons.pressed()

    # Process
    colour = choose_colour(pressed)

    # Output
    hub.light.on(colour)
```

`docs/examples/start/functions/ex1_traffic_light/main.py`

```python
from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

# Setup
hub = PrimeHub()

# Main loop
while True:
    hub.light.on(Color.GREEN)
    wait(3000)
    hub.light.on(Color.YELLOW)
    wait(1000)
    hub.light.on(Color.RED)
    wait(3000)
```

`docs/examples/start/functions/ex2_right_button/main.py`

```python
from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

# Functions
def choose_colour(pressed):
    if Button.LEFT in pressed:
        return Color.RED
    else:
        return Color.GREEN

# Setup
hub = PrimeHub()

# Main loop
while True:
    # Input
    pressed = hub.buttons.pressed()

    # Process
    colour = choose_colour(pressed)

    # Output
    hub.light.on(colour)
```

`docs/examples/start/functions/ex3_missing_call/main.py`

```python
from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

# Functions
def flash_green():
    hub.light.on(Color.GREEN)
    wait(500)
    hub.light.off()
    wait(500)

# Setup
hub = PrimeHub()

# Main loop
while True:
    flash_green()
    hub.speaker.beep()
    wait(1000)
```

**Solutions**

`docs/solutions/start/functions/ex1_traffic_light.py`

```python
from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

# Functions
def show_light(colour, time):
    hub.light.on(colour)
    wait(time)

# Setup
hub = PrimeHub()

# Main loop
while True:
    show_light(Color.GREEN, 3000)
    show_light(Color.YELLOW, 1000)
    show_light(Color.RED, 3000)
```

`docs/solutions/start/functions/ex2_right_button.py`

```python
from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

# Functions
def choose_colour(pressed):
    if Button.LEFT in pressed:
        return Color.RED
    elif Button.RIGHT in pressed:
        return Color.BLUE
    else:
        return Color.GREEN

# Setup
hub = PrimeHub()

# Main loop
while True:
    # Input
    pressed = hub.buttons.pressed()

    # Process
    colour = choose_colour(pressed)

    # Output
    hub.light.on(colour)
```

Exercise 3 needs a written answer on the solutions page: the hub still beeps every second, but the light never flashes. Defining a function only tells Python what its steps are. The steps don't run until we call it.

**Glossary**

The terms on this page were introduced on the Turtle site, so the page has no `terms` callout. Add them to `docs/reference/glossary.md` with these definitions, linked to Functions:

- **argument** – a value we send into a function when we call it.
- **call** – to run a function by using its name, after which the program comes back to where it was.
- **define** – to create a function with `def`, giving it a name and a code block that Python remembers but doesn't run yet.
- **function** – a named block of code that we can run again and again whenever we need it.
- **local variable** – a variable that only exists inside the function that created it.
- **return** – to send a value back from a function to the code that called it, which also ends the function.

`parameter` and `return value` are already in the glossary. Change their links to Functions, because it is now the first page that explains them.

## Task 3: Add a StopWatch page

Create `docs/hub/stopwatch.md`, titled `# StopWatch`. Use the device page template. In `zensical.toml`, add `{ "StopWatch" = "hub/stopwatch.md" }` after IMU.

**Facts to use** (checked against the Pybricks 4.1.1 library)

| Method | Parameters | Returns | Description |
| --- | --- | --- | --- |
| `time()` | none | int (ms) | How long the stopwatch has been running |
| `pause()` | none | none | Pauses the stopwatch |
| `resume()` | none | none | Starts a paused stopwatch again |
| `reset()` | none | none | Sets the time back to 0 |

- The stopwatch is part of the Pybricks code, not a device, so there is nothing to connect.
- It starts running as soon as we create it.
- `reset()` doesn't pause or resume it. A running stopwatch keeps running from 0, and a paused one stays paused at 0.
- `// 1000` changes milliseconds into whole seconds.
- The light matrix shows whole numbers only up to 99.

**Learning intentions**

- how to create a stopwatch and read its time
- how to pause, resume and reset it
- how to change milliseconds into seconds

**New term** for the `terms` callout and glossary: **elapsed time** – the time that has passed since we started measuring.

**Possible uses:** timing how long a journey takes, making something happen after a set time, and measuring how fast someone reacts.

Add a `tip` titled "`wait()` or `StopWatch`?": `wait()` stops the program until the time is up. A stopwatch lets the main loop keep checking buttons and sensors while the time passes.

Link to the official documentation at `https://docs.pybricks.com/en/stable/tools/index.html`, and check that the link works.

**Exercise wording**

- **Exercise 1** (`stopwatch/ex1_timer`): Can you create a timer? It should:
    - show `0` when the program starts
    - start timing from 0 when the left button is pressed
    - stop when the right button is pressed, and keep showing the time
    - show the time in whole seconds
- **Exercise 2** (`stopwatch/ex2_ten_seconds`): Can you make the hub beep every 10 seconds, while the status light turns blue whenever the left button is held down? The light should respond straight away, so `wait()` won't work here.
- **Exercise 3** (`stopwatch/ex3_in_the_loop`): What happens if we move `stopwatch = StopWatch()` into the main loop? Why do you think this happens?

Exercise 1 must stay a timer, because Lesson 8 already points to it.

**Examples and starters**

`docs/examples/hub/stopwatch/time/main.py`

```python
from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

# Setup
hub = PrimeHub()
stopwatch = StopWatch()

# Main loop
while True:
    print(stopwatch.time())
    wait(200)
```

`docs/examples/hub/stopwatch/pause/main.py`

```python
from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

# Setup
hub = PrimeHub()
stopwatch = StopWatch()

# Main loop
while True:
    if Button.LEFT in hub.buttons.pressed():
        stopwatch.pause()
    print(stopwatch.time())
    wait(200)
```

`docs/examples/hub/stopwatch/resume/main.py`

```python
from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

# Setup
hub = PrimeHub()
stopwatch = StopWatch()
stopwatch.pause()

# Main loop
while True:
    if Button.RIGHT in hub.buttons.pressed():
        stopwatch.resume()
    print(stopwatch.time())
    wait(200)
```

`docs/examples/hub/stopwatch/reset/main.py`

```python
from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

# Setup
hub = PrimeHub()
stopwatch = StopWatch()

# Main loop
while True:
    # Input
    pressed = hub.buttons.pressed()

    # Process
    if Button.LEFT in pressed:
        stopwatch.reset()
    seconds = stopwatch.time() // 1000

    # Output
    hub.display.number(seconds)
    wait(200)
```

`docs/examples/hub/stopwatch/ex1_timer/main.py`

```python
from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

# Setup
hub = PrimeHub()
stopwatch = StopWatch()

# Main loop
while True:
    pass
```

`docs/examples/hub/stopwatch/ex2_ten_seconds/main.py`

```python
from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

# Setup
hub = PrimeHub()
stopwatch = StopWatch()

# Main loop
while True:
    pass
```

`docs/examples/hub/stopwatch/ex3_in_the_loop/main.py`

```python
from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

# Setup
hub = PrimeHub()
stopwatch = StopWatch()

# Main loop
while True:
    print(stopwatch.time())
    wait(200)
```

**Solutions**

`docs/solutions/hub/stopwatch/ex1_timer.py`

```python
from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

# Setup
hub = PrimeHub()
stopwatch = StopWatch()
stopwatch.pause()
stopwatch.reset()

# Main loop
while True:
    # Input
    pressed = hub.buttons.pressed()

    # Process
    if Button.LEFT in pressed:
        stopwatch.reset()
        stopwatch.resume()
    elif Button.RIGHT in pressed:
        stopwatch.pause()
    seconds = stopwatch.time() // 1000

    # Output
    hub.display.number(seconds)
    wait(100)
```

`docs/solutions/hub/stopwatch/ex2_ten_seconds.py`

```python
from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

# Setup
hub = PrimeHub()
stopwatch = StopWatch()

# Main loop
while True:
    if stopwatch.time() >= 10000:
        hub.speaker.beep()
        stopwatch.reset()

    if Button.LEFT in hub.buttons.pressed():
        hub.light.on(Color.BLUE)
    else:
        hub.light.off()
```

Exercise 3 needs a written answer: the time stays at or near 0. Each time the loop repeats, the program makes a new stopwatch that starts from 0. Devices and stopwatches belong in the setup, so they are created only once.

## Task 4: Add a Fish Feeder page

Create `docs/planning/fish-feeder.md`, titled `# Fish Feeder`. Use the project page template. In `zensical.toml`, add `{ "Fish Feeder" = "planning/fish-feeder.md" }` after Flowcharts.

This page shows how to plan and build a program with functions, a flag variable and a stop. The unit's slides use the same feeder, so keep the names, the numbers and the pseudocode.

At the end of Step 4 in `docs/planning/developing-code.md`, add: "For a plan that uses functions, see [Fish Feeder](fish-feeder.md)."

**Scenario:** an automatic feeder turns a drum to drop food into a fish tank. A 12-tooth gear on the motor turns a 36-tooth gear on the drum, so the motor turns 270° to turn the drum 90°.

**Learning intentions**

- how to plan a program that uses functions
- how to use a flag variable to remember what the robot is doing
- how to stop a motor partway through its movement
- why `run()` lets us check a sensor and `run_angle()` doesn't

**New terms** for the `terms` callout and glossary

- **flag variable** – a variable that stores `True` or `False` to control part of a program, such as `running` remembering whether the motor is turning.
- **nested if statement** – an `if` statement placed inside another `if` statement, which creates more paths that each need testing.

**What you need:** a motor in Port E and the force sensor in Port B. The class robot works without a feeder, because the left wheel can stand in for the drum. Lift the robot off the desk.

**Requirements**

1. Wait until the left button is pressed.
2. Turn the motor 270°, then stop.
3. Stop straight away if the force sensor is pressed while the motor is turning.
4. Ignore the left button while the motor is turning.
5. Be ready to feed again.

**IPO table**

| Input | Process | Output |
| --- | --- | --- |
| Left button | If the motor isn't running, start a feed | Motor turns |
| Motor angle | If the angle is 270 or more, end the feed | Motor stops |
| Force sensor | If it is pressed while the motor is running, end the feed | Motor stops |

**Pseudocode**, in a `text` block. Explain that we write it as comments so it can stay in our program and we can add code under each line.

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

Don't draw a flowchart. Add a line asking us to draw our own, with a link to Flowcharts.

**Build it** in three steps, each with its example:

1. **Test the first function.** The motor turns and keeps going, because nothing tells it to stop. Stop the program with the centre button.
2. **Start and finish a feed.** The motor turns about 270° for each press.
3. **Add the stop sensor.** The motor stops as soon as the sensor is pressed.

Add a `tip` titled "`run()` or `run_angle()`?": `run_angle()` makes the program wait until the turn is finished, so it can't check the stop sensor. `run()` starts the motor and lets the main loop keep checking.

`docs/examples/planning/fish_feeder/step1_first_function/main.py`

```python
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
```

`docs/examples/planning/fish_feeder/step2_start_and_finish/main.py`

```python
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
        if feeder_motor.angle() >= 270:
            stop_feed()
            running = False
```

`docs/examples/planning/fish_feeder/step3_stop_sensor/main.py`

```python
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
```

**Test it:** link to Testing and Debugging, where we test this program.

**Extend it** (no starters or solutions):

- Can you make the status light green while the drum is turning?
- Can you count the feeds and show the count on the display?
- Can you make the hub beep when a feed is stopped early?

## Task 5: Add a Testing and Debugging page

Create `docs/planning/testing-debugging.md`, titled `# Testing and Debugging`. Use the guide page template. In `zensical.toml`, add `{ "Testing and Debugging" = "planning/testing-debugging.md" }` after Fish Feeder.

**Learning intentions**

- how to trace a program on paper
- how to write test cases that check every path
- how to find and fix a bug one step at a time

**New terms** for the `terms` callout and glossary

- **trace table** – a table that records the value of each variable and the output as we follow a program one step at a time.
- **test case** – an input to try, together with the output we expect to see.

Also add these to the glossary only, linked to this page, because the Turtle site introduced them:

- **bug** – a mistake in a program that causes unexpected results.
- **debugging** – the process of finding and fixing bugs in a program.

**1. `## Trace the program`**

Trace the finished Fish Feeder program when the left button is pressed once and nobody touches the stop sensor.

| Step | What happens | `running` | Motor angle | Output |
| --- | --- | --- | --- | --- |
| 1 | Setup runs | False | 0 | Motor is still |
| 2 | Left button is pressed, so `start_feed()` runs | True | 0 | Motor starts |
| 3 | Angle is less than 270, so nothing changes | True | 100 | Motor keeps turning |
| 4 | Angle reaches 270, so `stop_feed()` runs | False | about 270 | Motor stops |

**2. `## Write test cases`**

There is one test for each path. Leave the last column empty on the page, and explain that we fill it in when we run the program.

| Test | Input | Expected result | Actual result |
| --- | --- | --- | --- |
| 1 | Nothing pressed | The motor stays still | |
| 2 | Left button pressed once | The motor turns about 270° and stops | |
| 3 | Stop sensor pressed while the motor is turning | The motor stops straight away | |
| 4 | Left button pressed while the motor is turning | Nothing changes | |
| 5 | Left button pressed again after the motor stops | The motor turns about 270° again and stops | |

Explain that when the results don't match, we fix one thing and run every test again, because a fix can break something else.

**3. `## Debug the program`**

Teach this routine as a numbered list:

1. Read the error message in the terminal, if there is one. It gives the line number.
2. Print the values we aren't sure about.
3. Change one thing.
4. Test again.

Then use the `print_values` example. It is the step 2 feeder with a bug: the motor starts but never stops. The printed values show that `running` stays `False` while the angle goes past 270. The missing line is `running = True` after `start_feed()`. Explain the bug under a separate `### Find the bug` heading below the PRIMM callout, not in the introduction.

`docs/examples/planning/testing_debugging/print_values/main.py`

```python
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
running = False

# Main loop
while True:
    # Input
    pressed = hub.buttons.pressed()
    print(running, feeder_motor.angle())

    # Process and output
    if not running:
        if Button.LEFT in pressed:
            start_feed()
    else:
        if feeder_motor.angle() >= 270:
            stop_feed()
            running = False

    wait(200)
```

Don't make up an error message for this page. If a real one from a hub would help, ask Damien for it.

Don't use these bugs as examples, because students find them in Lesson 29: a missing colon after `while True`, `=` instead of `==`, and a stop check outside the loop.

## Task 6: Add a Battery page. **Confirm first**

Ask Damien whether to do this task. The unit needs it only if the robot's energy criterion (RC5) keeps using battery current, and that reading hasn't been tested on a hub yet. If the answer is no, skip to Task 7.

Create `docs/hub/battery.md`, titled `# Battery`. Use the device page template. In `zensical.toml`, add `{ "Battery" = "hub/battery.md" }` after StopWatch.

| Method | Parameters | Returns | Description |
| --- | --- | --- | --- |
| `hub.battery.voltage()` | none | int (mV) | The voltage of the battery |
| `hub.battery.current()` | none | int (mA) | The current the battery is supplying |

**Learning intentions**

- how to read the battery's voltage and current
- how to compare the current when a motor is still and when it is running

**New terms** for the `terms` callout and glossary

- **current** – how much electricity is flowing, measured in milliamps (mA) on the hub.
- **voltage** – how strongly a battery pushes electricity around a circuit, measured in millivolts (mV) on the hub.

Add a `tip` titled "Take more than one reading": readings can change from moment to moment, so take several and compare them. Don't state typical values, because none have been measured. Link to the Prime Hub documentation used on the other hub pages.

- **Exercise 1** (`battery/ex1_two_speeds`): Can you compare the battery current when the motor runs slowly and when it runs fast? Run the left motor at 200 and then at 800 degrees per second, for 1 second each, and print the current each time. Which speed uses more?

After the solution code, add: "Compare several readings for each speed. The numbers depend on the hub, the motor and how charged the battery is."

`docs/examples/hub/battery/voltage/main.py`

```python
from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

# Setup
hub = PrimeHub()

# Main loop
while True:
    print(hub.battery.voltage())
    wait(1000)
```

`docs/examples/hub/battery/current/main.py`

```python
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
```

`docs/examples/hub/battery/ex1_two_speeds/main.py`

```python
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
    pass
```

`docs/solutions/hub/battery/ex1_two_speeds.py`

```python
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
    left_motor.run(200)
    wait(1000)
    print("Slow:", hub.battery.current())
    left_motor.run(800)
    wait(1000)
    print("Fast:", hub.battery.current())
```


## Task 7: Update the pages that list everything

1. `docs/reference/solutions.md`: add sections for Functions (after Program Structure), StopWatch (after IMU) and Battery if it was added. Match the order of the menu, and check that each page's "Exercise Solutions" link goes to the right section.
2. `docs/reference/glossary.md`: check that every new term is in alphabetical order and that the letter links at the top still match the headings.
3. `docs/index.md`: mention the stopwatch in the **Hub** bullet. Change the **Planning** line to say it also covers functions, testing and debugging. If Battery was added, mention it in the **Hub** bullet too.
4. `VSCODE_CLAUDE_TASKS.md`: under **Example rules**, add that programs with functions use the order imports, `# Functions`, `# Setup`, `# Main loop`. Change the expected number of programs to the new count.

## Task 8: Run the final checks

Run these in order.

| Command | Expected result |
| --- | --- |
| `python scripts/update_starters.py` | Updates the new starter files. Run it a second time and it reports `0 starter file(s) updated` |
| `python scripts/make_zip.py` | `149 programs` with Battery, or `146 programs` without it, and no `WARNING` lines |
| `python scripts/check_explanations.py` | `0 issue(s) found` |
| `zensical build --clean` | `No issues found` |

Then check that:

- new pages use the "we" voice and Australian English
- only the six callout types are used, and no page has an open `!!! note`
- each new external link opens
- `git diff main --stat` shows no changes to existing example or solution files

Commit to `reducing-barriers-unit`. Give Damien a list of the files changed, the check results and any new glossary terms, then run `zensical serve` so the pages can be read at http://localhost:8000.

## Task 9: Publish. **Confirm first**

Only after Damien has read the pages and tested the code on a hub:

1. Merge `reducing-barriers-unit` into `main` and push. This publishes the site.
2. Watch the **Deploy site** workflow until it finishes.
3. Check that the new pages open on https://damom73.github.io/lego-spike-tutorials/ and that the tutorial zip downloads with the expected number of programs.

## Tests for Damien (not for Claude Code)

The code was checked in a simple simulation, not on a hub. Before publishing, run these on the class robot:

- **Functions:** `return_value` turns the light red while the left button is held.
- **StopWatch:** Exercise 1 starts from 0 with the left button and stops with the right.
- **Fish Feeder:** step 3 passes all five test cases. The motor may turn a little past 270°, because `stop()` lets it coast.
- **Testing and Debugging:** in `print_values`, the motor doesn't stop and `running` stays `False`.
- **Battery:** the "During" reading is clearly higher than "Before" and "After", several times in a row.
