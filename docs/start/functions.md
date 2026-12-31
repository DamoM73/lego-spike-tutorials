# Functions

!!! learn "On this page we will learn"
    - how to define a function and call it
    - where functions go in a robot program
    - how to send a value into a function with a parameter
    - how to get a value back from a function with `return`

We learnt about **functions** with Turtle in Year 7. A function is a named block of code that we can run whenever we need it. Functions work the same way in our robot programs, but now the steps inside them control lights, motors and sensors.

## Define and call a function

When our program needs the same set of steps more than once, we can name the steps once and then use the name:

- **Define** the function with `def`, a name, brackets and a colon. The steps are indented underneath.
- **Call** the function by writing its name followed by brackets.

Defining a function doesn't run it. Python only remembers the steps. They run each time we call the function.

```python linenums="1"
--8<-- "examples/start/functions/define_and_call/main.py"
```

!!! primm "PRIMM"
    1. **Predict** what you think will happen. Be specific.
    2. **Run** the program.
    3. Time to **investigate** the code. What does each line do?

??? note "Code explanation"
    - **lines 1–5** → import the Pybricks commands for the hub, motors, sensors, settings and timing.
    - **line 8** → defines a function called `flash_green`.
    - **line 9** → turns the status light green when the function is called.
    - **line 10** → waits 500 milliseconds (half a second).
    - **line 11** → turns the status light off.
    - **line 12** → waits another 500 milliseconds, which is the last step of the function.
    - **line 15** → creates the hub and names it `hub`.
    - **line 18** → starts the main loop, which repeats forever.
    - **line 19** → calls `flash_green()`, which runs lines 9 to 12 and then comes back to the main loop.

## Where functions go

Python reads our program from top to bottom, and it has to read a function before we call it. That's why functions go near the top. Every program with functions has its parts in this order:

1. **Imports** → load the Pybricks commands.
2. **Functions** → define the functions, under a `# Functions` comment.
3. **Setup** → create the hub, motors, sensors and variables.
4. **Main loop** → listen for events and handle them.

In the example above, `flash_green()` uses `hub`, but `hub` isn't created until the setup. This works because the steps inside a function only run when it is called. By the time the main loop calls `flash_green()`, the setup has already created the hub.

## Send a value into a function

`flash_green()` can only flash green. To flash another colour, we could write another function, but it's better to write one function that can flash **any** colour.

We do this with a **parameter**, which is a variable name inside the function's brackets. The value we send in when we call the function is called an **argument**. In this example, `colour` is the parameter, and `Color.RED` and `Color.BLUE` are the arguments.

```python linenums="1"
--8<-- "examples/start/functions/parameter/main.py"
```

!!! primm "PRIMM"
    1. **Predict** what you think will happen. Be specific.
    2. **Run** the program.
    3. Time to **investigate** the code. What does each line do?

??? note "Code explanation"
    - **lines 1–5** → import the Pybricks commands for the hub, motors, sensors, settings and timing.
    - **line 8** → defines a function called `flash` with one parameter called `colour`.
    - **line 9** → turns the status light on in the colour stored in `colour`.
    - **line 10** → waits 500 milliseconds (half a second).
    - **line 11** → turns the status light off.
    - **line 12** → waits another 500 milliseconds.
    - **line 15** → creates the hub and names it `hub`.
    - **line 18** → starts the main loop, which repeats forever.
    - **line 19** → calls `flash()` and sends in red, so `colour` stores red while the function runs.
    - **line 20** → calls `flash()` again and sends in blue, so `colour` stores blue this time.

## Get a value back

Some functions work something out and send the answer back. We use `return` to send a value back to the code that called the function. The function ends as soon as it reaches `return`. We usually store the returned value in a variable.

This fits with [input, process, output](program-structure.md#input-process-output). The main loop gathers the input and controls the output, and the function does the **process** step: it takes in the pressed buttons and returns a colour.

```python linenums="1"
--8<-- "examples/start/functions/return_value/main.py"
```

!!! primm "PRIMM"
    1. **Predict** what you think will happen. Be specific.
    2. **Run** the program. Press and hold the hub's left button, then let it go.
    3. Time to **investigate** the code. What does each line do?

??? note "Code explanation"
    - **lines 1–5** → import the Pybricks commands for the hub, motors, sensors, settings and timing.
    - **line 8** → defines a function called `choose_colour` with one parameter called `pressed`.
    - **line 9** → checks if the left button is one of the pressed buttons…
    - **line 10** → …if it is, returns red and ends the function.
    - **line 11** → if it isn't…
    - **line 12** → …returns green and ends the function.
    - **line 15** → creates the hub and names it `hub`.
    - **line 18** → starts the main loop, which repeats forever.
    - **line 20** → gets the buttons that are being pressed right now and stores them in `pressed`.
    - **line 23** → calls `choose_colour()`, sends in the pressed buttons and stores the colour it returns in `colour`.
    - **line 26** → turns the status light on in the colour stored in `colour`.

!!! tip "Name functions after what they do"
    Start a function's name with a verb, such as `start_mixer` or `flash_green`. Then we can tell what the function does each time we see it called, without looking back at its steps.

!!! warning "Changing a variable inside a function"
    Setting a variable inside a function makes a new **local variable**. It only exists inside that function, so the main program's variable doesn't change, even if both have the same name. To change the main program's variable, return the new value from the function, or change the variable in the main loop.

## Exercises

!!! primm "PRIMM"
    Time to **modify** the code and see what happens.

Starter files are in the `functions` folder of your tutorial files. Solutions are on the [Exercise Solutions](../reference/solutions.md#functions) page.

### Exercise 1

Starter: `functions/ex1_ready_set_go`

The starter program counts down to the start of a race. Can you write a function called `show_count` that shows a number, plays a beep and then waits half a second? It should have two parameters: the number and the frequency of the beep. Use it to make the program shorter.

### Exercise 2

Starter: `functions/ex2_right_button`

Can you change `choose_colour()` so it returns blue when the right button is pressed? The left button should still return red.

### Exercise 3

Starter: `functions/ex3_missing_call`

What happens if we delete the line `flash_green()` from the main loop, but keep the function? Why do you think this happens?
