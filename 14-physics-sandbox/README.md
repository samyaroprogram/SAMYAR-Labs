# 2D Physics Sandbox

A small Tkinter playground with gravity, wall bounce, approximate equal-mass ball collisions, and mouse spawning.

## Requirements and run
- Python 3.10 or newer; Tkinter is included with most standard Windows Python installations.
- Run `python main.py` from this folder.
- Click the canvas to add balls. Use **Add ball**, **Clear**, and the gravity slider.

## Manual checks
- Start the app and confirm the initial ball falls and bounces.
- Click several times; new balls should appear at the pointer.
- Balls that touch should separate and exchange some velocity.
- Set gravity to zero and confirm vertical acceleration stops.
- Clear should remove every ball without closing the app.

The simulation is intentionally simple and uses a fixed time step; it is for experimentation, not engineering prediction.
