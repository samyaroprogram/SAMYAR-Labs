# Conway's Game of Life

A small Java implementation of the cellular automaton. Each generation is computed from the previous grid using the standard birth and survival rules. Edges are treated as empty space.

## Requirements and run
- Java JDK 11 or newer.
- Compile: `javac Main.java`
- Run: `java Main [height] [width] [steps]` (defaults: 20, 40, 100).
- Stop early with Ctrl+C. The terminal clear sequence works in most modern terminals.

## Manual checks
- Run `java Main 10 20 5` and confirm six generations are displayed.
- Use invalid dimensions such as `java Main 2 20 5`; usage should appear and exit code should be 2.
- Review `next`: a live cell survives with 2 or 3 neighbors; a dead cell is born with exactly 3.
