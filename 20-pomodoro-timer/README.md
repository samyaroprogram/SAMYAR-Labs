# Pomodoro Timer

A lightweight Tkinter focus timer with configurable work and break lengths, start, pause, reset, and an audible completion bell.

## Requirements and run
- Python 3.10 or newer with Tkinter available.
- Run `python main.py`.
- Default sessions are 25 minutes of work and 5 minutes of break.

## Manual checks
- Start the timer and confirm the display counts down once per second.
- Pause, wait, and confirm the remaining time stays fixed.
- Reset and confirm the active phase returns to its configured duration.
- Set short work/break values (1 minute minimum) and confirm phase switches and bell.
- Close the window while paused and confirm the process exits normally.
