# Testing and Debugging

!!! learn "On this page we will learn"
    - how to trace a program on paper
    - how to write test cases that check every path
    - how to find and fix a bug one step at a time

!!! terms "Terminology"
    - **trace table** – a table that records the value of each variable and the output as we follow a program one step at a time.
    - **test case** – an input to try, together with the output we expect to see.

A program that runs without an error can still do the wrong thing. On this page we'll check the finished [Fish Feeder](fish-feeder.md#step-3-add-the-stop-sensor) program in two ways, then practise finding a **bug** in a program that doesn't work.

## Trace the program

Tracing means following a program one step at a time on paper, before we run it. We record what happens in a **trace table**:

1. Choose what the inputs will be, such as pressing the left button once.
2. Make a column for each value that changes, and one for the output.
3. Follow the code from the top. Each time something important happens, add a row with the new values.
4. Check that the last row matches what the program should do.

This trace table follows the finished Fish Feeder program when the left button is pressed once and nobody touches the stop sensor.

| Step | What happens | `running` | Motor angle | Output |
| --- | --- | --- | --- | --- |
| 1 | Setup runs | False | 0 | Motor is still |
| 2 | Left button is pressed, so `start_feed()` runs | True | 0 | Motor starts |
| 3 | Angle is less than 270, so nothing changes | True | 100 | Motor keeps turning |
| 4 | Angle reaches 270, so `stop_feed()` runs | False | about 270 | Motor stops |

The main loop repeats many times between steps 3 and 4. We don't need a row for every repeat, because nothing changes except the angle.

## Write test cases

A trace follows one path through the program. To check the whole program, we write one **test case** for each path. We write the expected result **before** we run the program, so we know what we're looking for.

| Test | Input | Expected result | Actual result |
| --- | --- | --- | --- |
| 1 | Nothing pressed | The motor stays still | |
| 2 | Left button pressed once | The motor turns about 270° and stops | |
| 3 | Stop sensor pressed while the motor is turning | The motor stops straight away | |
| 4 | Left button pressed while the motor is turning | Nothing changes | |
| 5 | Left button pressed again after the motor stops | The motor turns about 270° again and stops | |

To use the table:

1. Copy it into your notes. The last column is empty because we fill it in when we run the program.
2. Run the program and try each input in order.
3. Write what really happened in the **Actual result** column.
4. Compare the last two columns. If they match, the test passes.

When the results don't match, we fix **one** thing and then run **every** test again, because a fix can break something else.

## Debug the program

When a test fails, our program has a bug. Finding and fixing it is called **debugging**. Guessing can make things worse, so we follow the same routine each time:

1. **Read** the error message in the terminal, if there is one. It gives the line number.
2. **Print** the values we aren't sure about.
3. **Change** one thing.
4. **Test** again.

Let's try it. This program is the feeder from [step 2](fish-feeder.md#step-2-start-and-finish-a-feed), but it has a bug. There's no error message, so we've added a `print()` that shows `running` and the motor's angle each time the loop repeats.

```python linenums="1"
--8<-- "examples/planning/testing_debugging/print_values/main.py"
```

!!! primm "PRIMM"
    1. **Predict** what you think will happen. Be specific.
    2. **Run** the program. Press the left button once and watch both the motor and the terminal. Press the centre button to stop the program.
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
    - **line 18** → creates the flag variable `running` and sets it to `False`.
    - **line 21** → starts the main loop, which repeats forever.
    - **line 23** → gets the buttons that are being pressed right now and stores them in `pressed`.
    - **line 24** → prints the value of `running` and the motor's angle.
    - **line 27** → checks if `running` is `False`…
    - **line 28** → …if it is, checks if the left button is one of the pressed buttons…
    - **line 29** → …if it is, calls `start_feed()` to start the motor.
    - **line 30** → if `running` is `True`…
    - **line 31** → …checks if the motor has turned 270 degrees or more…
    - **line 32** → …if it has, calls `stop_feed()` to stop the motor…
    - **line 33** → …and sets `running` to `False`.
    - **line 35** → waits 200 milliseconds so the terminal isn't flooded with values.

### Find the bug

Try to find the bug yourself before reading on.

The motor starts but never stops. The printed values show us why: `running` stays `False` while the angle goes past 270. The program only checks the angle when `running` is `True`, so it never reaches the code that stops the motor.

The missing line is `running = True`. It belongs straight after `start_feed()`, with the same indentation:

```python
if Button.LEFT in pressed:
    start_feed()
    running = True
```

Now we finish the routine. Add the missing line, then test again. When the program works, we can delete the `print()`, because it was only there to help us find the bug.
