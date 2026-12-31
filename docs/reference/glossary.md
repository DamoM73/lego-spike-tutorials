# Glossary

This glossary lists every technical term used on this site, in alphabetical order. Each term links to the page where it is first explained. Each page lists its new terms in a Terminology callout at the top. Terms already introduced in an earlier tutorial site aren't repeated in those callouts, but they are all listed here.

[A](#a) · [B](#b) · [C](#c) · [D](#d) · [E](#e) · [F](#f) · [G](#g) · [H](#h) · [I](#i) · [L](#l) · [M](#m) · [N](#n) · [O](#o) · [P](#p) · [R](#r) · [S](#s) · [T](#t) · [U](#u) · [V](#v) · [W](#w) · [Y](#y)

## A

- **algorithm** – step-by-step instructions for solving a problem, like a recipe. ([Developing Robot Code](../planning/developing-code.md))
- **ambient light** – the general light in the surroundings. ([Colour Sensor](../sensors/colour.md))
- **angular motor** – a motor that can turn an exact number of degrees because it has a built-in encoder. ([Motor](../motors/motor.md))
- **arc** – a path that follows part of a circle. ([Driving](../drivebase/driving.md))
- **argument** – a value we send into a function when we call it. ([Functions](../start/functions.md))
- **axis** – an imaginary line, called x, y or z, along which something moves or around which it turns. ([IMU](../hub/imu.md))
- **axle track** – the distance between where the two wheels touch the ground, in millimetres. ([Driving](../drivebase/driving.md))

## B

- **Boolean** – a data type that can only be `True` or `False`, called `bool` in Python. ([Motor as a Sensor](../motors/motor-sensor.md))
- **brightness** – how strongly a light shines, from `0` (off) to `100` (fully on). ([Light Matrix](../hub/light-matrix.md))
- **bug** – a mistake in a program that causes unexpected results. ([Testing and Debugging](../planning/testing-debugging.md))

## C

- **calibration** – testing and adjusting a sensor or device so its readings or movements are accurate. ([Calibration](../drivebase/calibration.md))
- **call** – to run a function by using its name, after which the program comes back to where it was. ([Functions](../start/functions.md))
- **character** – a single letter, digit or symbol. ([Light Matrix](../hub/light-matrix.md))
- **coasting** – cutting the power to a motor and letting it spin freely until friction stops it. ([Motor](../motors/motor.md))
- **colour sensor** – a sensor that detects the colour of a surface, how much light it reflects and how bright the room is. ([Colour Sensor](../sensors/colour.md))
- **comment** – a line starting with `#` that Python ignores, written to help humans understand the code. ([Program Structure](../start/program-structure.md))
- **constant** – a variable whose value never changes while the program runs, written in capital letters in Python. ([Status Light](../hub/status-light.md))
- **coordinate** – a pair of numbers, such as `(x, y)`, that gives a position on a screen or display. ([Light Matrix](../hub/light-matrix.md))
- **current** – how much electricity is flowing, measured in milliamps (mA) on the hub. ([Battery](../hub/battery.md))

## D

- **DC motor** – a simple motor without an encoder that can only be turned on and off and have its power set. ([Motor](../motors/motor.md))
- **debugging** – the process of finding and fixing bugs in a program. ([Testing and Debugging](../planning/testing-debugging.md))
- **decision block** – a diamond in a flowchart that asks a question and splits the path based on the answer. ([Flowcharts](../planning/flowcharts.md))
- **default value** – the value a parameter uses when we don't give one, such as a 500 Hz beep for 100 ms. ([Speaker](../hub/speaker.md))
- **define** – to create a function with `def`, giving it a name and a code block that Python remembers but doesn't run yet. ([Functions](../start/functions.md))
- **digital system** – a system that takes input from the real world, processes it and produces output, such as our robot. ([Developing Robot Code](../planning/developing-code.md))
- **distance sensor** – a sensor that measures how far away an object is. ([Distance Sensor](../sensors/distance.md))
- **documentation** – the official guide written by the people who made a code library, explaining every method and its parameters. ([Status Light](../hub/status-light.md))
- **drift** – small errors that add up over time so the robot ends up facing or travelling somewhere different from what we planned. ([Gyro Driving](../drivebase/gyro-driving.md))
- **drive base** – two wheel motors joined together in code so we can drive and turn the whole robot instead of controlling each motor. ([Driving](../drivebase/driving.md))
- **duty cycle** – the percentage of full power sent to a motor, without the motor trying to keep a constant speed. ([Motor](../motors/motor.md))

## E

- **echo** – a sound wave that bounces back off an object. ([Distance Sensor](../sensors/distance.md))
- **elapsed time** – the time that has passed since we started measuring. ([StopWatch](../hub/stopwatch.md))
- **encoder** – a sensor built into a motor that counts how many degrees the motor has turned. ([Motor](../motors/motor.md))
- **event** – something that happens while a program runs, such as a button press or two objects colliding, that the program responds to. ([Program Structure](../start/program-structure.md))
- **event-driven programming** – a style of programming where the program keeps checking for things to happen and then responds to them. ([Program Structure](../start/program-structure.md))

## F

- **firmware** – special software built into a device that makes it work correctly every time we turn it on. ([Setup](../start/setup.md))
- **flag variable** – a variable that stores `True` or `False` to control part of a program, such as `running` remembering whether the motor is turning. ([Fish Feeder](../planning/fish-feeder.md))
- **flow arrow** – an arrow in a flowchart that shows the path the program takes, in one direction only. ([Flowcharts](../planning/flowcharts.md))
- **flowchart** – a diagram that uses shapes and arrows to show each step in a program and how it moves from one step to the next. ([Developing Robot Code](../planning/developing-code.md))
- **for loop** – a loop that repeats its code once for each item in a list or sequence. ([Gyro Driving](../drivebase/gyro-driving.md))
- **force sensor** – a sensor like a button that can tell whether it is touched or pressed and measure how hard it is pressed. ([Force Sensor](../sensors/force.md))
- **frequency** – how many times a sound wave vibrates each second, which sets how high or low a tone sounds. ([Speaker](../hub/speaker.md))
- **function** – a named block of code that we can run again and again whenever we need it. ([Functions](../start/functions.md))
- **function indicator** – a red dashed box drawn around the steps of a function in a flowchart. ([Flowcharts](../planning/flowcharts.md))

## G

- **gyroscope** – a sensor, often called a gyro, that measures how fast something is turning. ([Gyro Driving](../drivebase/gyro-driving.md))

## H

- **heading** – the direction something is facing, measured in degrees. ([IMU](../hub/imu.md))
- **hertz** – the unit of frequency (Hz), meaning one vibration per second. ([Speaker](../hub/speaker.md))
- **hub** – the programmable brick at the centre of the robot that runs our programs and that the motors and sensors plug into. ([Setup](../start/setup.md))

## I

- **IDE** – an Integrated Development Environment, which is an app for writing, running and fixing code. ([Setup](../start/setup.md))
- **import** – the command that tells Python to load a module so our program can use its commands. ([Program Structure](../start/program-structure.md))
- **IMU** – an inertial measurement unit, which is a sensor inside the hub that senses how it is moving and which way it is facing. ([IMU](../hub/imu.md))
- **indentation** – spaces at the start of a line (four in Python) that show which code belongs to a loop or other block. ([Program Structure](../start/program-structure.md))
- **inflow** – a flow arrow going into a flowchart block. ([Flowcharts](../planning/flowcharts.md))
- **input** – information that goes into a program, such as a key press, a mouse click or a sensor reading. ([Program Structure](../start/program-structure.md))
- **input/output block** – a parallelogram in a flowchart, also called an IO block, that shows information moving between the real world and the program. ([Flowcharts](../planning/flowcharts.md))
- **IPO table** – an Input, Process, Output table that maps out what a system takes in, what it decides and what it does. ([Developing Robot Code](../planning/developing-code.md))

## L

- **LEGO SPIKE Prime** – the LEGO robotics kit that provides our robot's hardware, including the hub, motors and sensors. ([Setup](../start/setup.md))
- **library** – a collection of ready-made code that we import to use in our programs. ([Status Light](../hub/status-light.md))
- **light matrix** – the 5×5 grid of lights on the front of the hub that can show pixels, icons, numbers and letters. ([Light Matrix](../hub/light-matrix.md))
- **list** – a collection of items stored in a set order inside `[` and `]`, with commas between them. ([Light Matrix](../hub/light-matrix.md))
- **load** – how hard something is pushing against a motor while it runs, measured in millinewton metres. ([Motor as a Sensor](../motors/motor-sensor.md))
- **local variable** – a variable that only exists inside the function that created it. ([Functions](../start/functions.md))
- **loop indicator** – a grey dashed box drawn around the steps in a flowchart that repeat in a loop. ([Flowcharts](../planning/flowcharts.md))

## M

- **main loop** – the part of a program, inside `while True:`, that repeats forever to read inputs, make decisions and control outputs. ([Program Structure](../start/program-structure.md))
- **method** – a function that belongs to an object or value, written after a dot, such as `name.upper()`. ([Status Light](../hub/status-light.md))
- **millisecond** – one thousandth of a second, so 1000 milliseconds make 1 second. ([Program Structure](../start/program-structure.md))

## N

- **nested if statement** – an `if` statement placed inside another `if` statement, which creates more paths that each need testing. ([Fish Feeder](../planning/fish-feeder.md))
- **newton** – the unit (N) used to measure force, where 1 N is roughly the force of holding a 100 g block of chocolate. ([Force Sensor](../sensors/force.md))

## O

- **object** – a thing in our program, made from a class, that holds its own data and has methods that make it do things, such as a motor or a game character. ([Motor](../motors/motor.md))
- **orientation** – which way something is facing, such as which side of the hub counts as the top of the display. ([Light Matrix](../hub/light-matrix.md))
- **outflow** – a flow arrow coming out of a flowchart block. ([Flowcharts](../planning/flowcharts.md))
- **output** – information or actions that a program sends out, such as text on the screen, a sound or a motor moving. ([Program Structure](../start/program-structure.md))

## P

- **parameter** – a variable name in a function definition that receives a value sent into the function. ([Functions](../start/functions.md))
- **pitch** – turning around the y-axis, like a plane pointing its nose up or down. ([IMU](../hub/imu.md))
- **pixel** – one of the tiny dots of light that make up a screen or display. ([Light Matrix](../hub/light-matrix.md))
- **placeholder** – code that does nothing, such as `pass`, used to fill a gap until we write the real code. ([Developing Robot Code](../planning/developing-code.md))
- **port** – the socket on the hub that a motor or sensor is plugged into, such as `Port.E`. ([Motor](../motors/motor.md))
- **positive direction** – the way a motor turns when we give it a positive speed, either clockwise or anticlockwise. ([Motor](../motors/motor.md))
- **process** – the step where our program works out what to do with its inputs, using calculations and decisions. ([Program Structure](../start/program-structure.md))
- **process block** – a rectangle in a flowchart that shows a step where the code does something, like setting a variable or doing a calculation. ([Flowcharts](../planning/flowcharts.md))
- **pseudocode** – a plan for our code written in plain words, without worrying about the rules of a programming language. ([Developing Robot Code](../planning/developing-code.md))
- **Pybricks** – the software that runs on the robot, together with the app we use to write programs for it in Python. ([Setup](../start/setup.md))
- **Python** – the text-based programming language we use to write our programs. ([Setup](../start/setup.md))

## R

- **radius** – the distance from the centre of a circle to its edge, such as from the centre of an arc to the robot. ([Driving](../drivebase/driving.md))
- **random number** – a number picked by chance, such as a whole number from −180 to 180. ([Developing Robot Code](../planning/developing-code.md))
- **reflected light** – the amount of the sensor's own light that bounces back from a surface, from 0% (black) to 100% (white). ([Colour Sensor](../sensors/colour.md))
- **requirement** – something specific that a system needs to do, such as stopping when an object is within 100 mm. ([Developing Robot Code](../planning/developing-code.md))
- **return** – to send a value back from a function to the code that called it, which also ends the function. ([Functions](../start/functions.md))
- **return value** – the value a function or method sends back to the code that called it. ([Functions](../start/functions.md))
- **roll** – turning around the x-axis, like a plane dipping one wing. ([IMU](../hub/imu.md))
- **running in the background** – running code on a schedule while the main loop keeps doing something else. ([Status Light](../hub/status-light.md))

## S

- **sensor** – a device that detects something about the world around the robot, such as pressure, distance or colour. ([Setup](../start/setup.md))
- **set** – a collection of values with no order and no repeats, such as the buttons being pressed right now. ([Buttons](../hub/buttons.md))
- **setup** – the part of a program that runs once when it starts, for creating devices and giving variables their starting values. ([Program Structure](../start/program-structure.md))
- **stalling** – when a motor is trying to move but can't, even at full power. ([Motor as a Sensor](../motors/motor-sensor.md))
- **status light** – the coloured light around the hub's power button, which our programs can turn on, blink and cycle through colours. ([Status Light](../hub/status-light.md))
- **string** – a group of characters, like letters, numbers or symbols, inside quotation marks. ([Light Matrix](../hub/light-matrix.md))

## T

- **target angle** – the exact position a motor turns to, measured from where it was when the program started. ([Motor](../motors/motor.md))
- **tempo** – the speed of a tune, measured in beats per minute. ([Speaker](../hub/speaker.md))
- **terminal** – the panel in the editor where anything our program prints, and any error messages, are shown. ([Setup](../start/setup.md))
- **terminal block** – a rounded rectangle in a flowchart that shows where a program or function starts and ends. ([Flowcharts](../planning/flowcharts.md))
- **test case** – an input to try, together with the output we expect to see. ([Testing and Debugging](../planning/testing-debugging.md))
- **threshold** – a set value that a reading must reach before the program counts it, such as the force needed for a press. ([Force Sensor](../sensors/force.md))
- **trace table** – a table that records the value of each variable and the output as we follow a program one step at a time. ([Testing and Debugging](../planning/testing-debugging.md))
- **tracing** – following a flowchart step by step with test values to check every path works. ([Flowcharts](../planning/flowcharts.md))
- **tuple** – a group of values written in round brackets that works like a list but can't be changed. ([IMU](../hub/imu.md))
- **turn rate** – how fast the robot turns, in degrees per second. ([Driving](../drivebase/driving.md))

## U

- **ultrasound** – sound that is too high-pitched for people to hear. ([Distance Sensor](../sensors/distance.md))

## V

- **variable** – a named place, like a labelled box, that stores a value our program can use and change. ([Light Matrix](../hub/light-matrix.md))
- **voltage** – how strongly a battery pushes electricity around a circuit, measured in millivolts (mV) on the hub. ([Battery](../hub/battery.md))
- **volume** – how loud a sound is, from `0` (silent) to `100` (loudest). ([Speaker](../hub/speaker.md))

## W

- **wheel diameter** – the width of a wheel in millimetres, measured straight across through its centre. ([Driving](../drivebase/driving.md))
- **wheel slip** – when the wheels turn without the robot moving the same distance, which makes the drive base's measurements wrong. ([Drive Base as a Sensor](../drivebase/drivebase-sensor.md))
- **while loop** – a loop that keeps repeating its code while its condition is `True`. ([Program Structure](../start/program-structure.md))

## Y

- **yaw** – turning around the z-axis, like a car turning left or right. ([IMU](../hub/imu.md))
