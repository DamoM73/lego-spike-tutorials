# Testing and Debugging

!!! learn "On this page we will learn"
    - how to trace a program on paper
    - how to write test cases that check every path
    - how to find and fix a bug one step at a time

!!! terms "Terminology"
    - **trace table** – a table that records the value of each variable and the output as we follow a program one step at a time.
    - **test case** – an input to try, together with the output we expect to see.

A program that runs without an error can still do the wrong thing. On this page we'll check the finished [Drink Mixer](drink-mixer.md#step-3-add-the-stop-button) program in two ways, then practise finding a **bug** in a program that doesn't work.

## Trace the program

Tracing means following a program one step at a time on paper, before we run it. We record what happens in a **trace table**:

1. Choose what the inputs will be, such as pressing the left button once.
2. Make a column for each value that changes, and one for the output.
3. Follow the code from the top. Each time a value or the output changes, add a row with the line number and the new values.
4. Check that the last row matches what the program should do.

This trace table follows the finished Drink Mixer program when the left button is pressed once and nobody presses the right button. The numbers in the **Line** column match the line numbers in the program.

| Step | Line | `mixing` | `stopwatch.time()` | Output |
| --- | --- | --- | --- | --- |
| 1 | 24 | False | not used yet | Motor is still |
| 2 | 37 | False | 0 | Motor starts |
| 3 | 39 | True | 0 | Motor keeps turning |
| 4 | 43 | True | 2000 | Motor keeps turning |
| 5 | 45 | True | about 5000 | Motor stops |
| 6 | 47 | False | about 5000 | Motor is still |

The main loop repeats many times between steps 3 and 5. We don't need a row for every repeat, because nothing changes except the time. Step 4 shows one of them.

## Write test cases

A trace follows one path through the program. To check the whole program, we write one **test case** for each path. We write the expected output **before** we run the program, so we know what we're looking for.

| Test | Input | Expected output | Actual output |
| --- | --- | --- | --- |
| 1 | Nothing pressed | The motor stays still | |
| 2 | Left button pressed once | The motor turns for about 5 seconds and stops | |
| 3 | Right button pressed while the motor is turning | The motor stops straight away | |
| 4 | Left button pressed while the motor is turning | The motor still stops 5 seconds after it started | |
| 5 | Left button pressed again after the motor stops | The motor turns for about 5 seconds again and stops | |

To use the table:

1. Copy it into your notes. The last column is empty because we fill it in when we run the program.
2. Run the program and try each input in order.
3. Write what really happened in the **Actual output** column.
4. Compare the last two columns. If they match, the test passes.

When they don't match, we fix **one** thing and then run **every** test again, because a fix can break something else.

## Debug the program

When a test fails, our program has a bug. Finding and fixing it is called **debugging**. Guessing can make things worse, so we follow the same routine each time:

1. **Read** the error message in the terminal, if there is one. It gives the line number.
2. **Print** the values we aren't sure about.
3. **Change** one thing.
4. **Test** again.

Let's try it. This program is the mixer from [step 2](drink-mixer.md#step-2-start-and-finish-a-drink) without its pseudocode comments, but it has a bug. There's no error message, so we've added a `print()` that shows `mixing` and the time on the stopwatch each time the loop repeats.

```python linenums="1"
--8<-- "examples/planning/testing_debugging/print_values/main.py"
```

!!! primm "PRIMM"
    1. **Predict** what you think will happen. Be specific.
    2. **Run** the program. Press the left button once and watch both the motor and the terminal. Press the centre button to stop the program.
    3. Time to **investigate** the code. What does each line do?

??? note "Code explanation"
    - **lines 1–5** → import the Pybricks commands for the hub, motors, sensors, settings and timing.
    - **line 8** → defines a function called `start_mixer`.
    - **line 9** → sets the stopwatch to `0`, so each drink is timed from its own start.
    - **line 10** → starts the motor turning at 500 degrees per second.
    - **line 12** → defines a function called `stop_mixer`.
    - **line 13** → stops the motor.
    - **line 16** → creates the hub and names it `hub`.
    - **line 17** → creates the motor in Port E, with clockwise as its positive direction, and names it `mixer_motor`.
    - **line 18** → creates a stopwatch and names it `stopwatch`.
    - **line 19** → creates the flag variable `mixing` and sets it to `False`.
    - **line 22** → starts the main loop, which repeats forever.
    - **line 24** → gets the buttons that are being pressed right now and stores them in `pressed`.
    - **line 25** → prints the value of `mixing` and the time on the stopwatch.
    - **line 28** → checks if `mixing` is `False`…
    - **line 29** → …if it is, checks if the left button is one of the pressed buttons…
    - **line 30** → …if it is, calls `start_mixer()` to start the motor.
    - **line 31** → if `mixing` is `True`…
    - **line 32** → …checks if 5 seconds or more have passed…
    - **line 33** → …if they have, calls `stop_mixer()` to stop the motor…
    - **line 34** → …and sets `mixing` to `False`.
    - **line 36** → waits 200 milliseconds so the terminal isn't flooded with values.

### Find the bug

Try to find the bug yourself before reading on.

The motor starts but never stops. The printed values show us why: `mixing` stays `False` while the time goes past 5000. The program only checks the time when `mixing` is `True`, so it never reaches the code that stops the motor.

The missing line is `mixing = True`. It belongs straight after `start_mixer()`, with the same indentation:

```python
if Button.LEFT in pressed:
    start_mixer()
    mixing = True
```

Now we finish the routine. Add the missing line, then test again. When the program works, we can delete the `print()`, because it was only there to help us find the bug.
