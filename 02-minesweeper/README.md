# Minesweeper (C++17)

A terminal Minesweeper game on a 9×9 board with ten mines, flags, flood reveal, and a guaranteed safe first click (the clicked cell and its neighbors are mine-free).

## Requirements
- A C++17 compiler (GCC, Clang, or MSVC)

## Build and run
```powershell
g++ -std=c++17 -O2 -Wall -Wextra -pedantic main.cpp -o minesweeper.exe
./minesweeper.exe
```
Enter `r row col` to reveal, `f row col` to toggle a flag, or `q` to quit. Coordinates start at zero.

## Manual test checklist
- First revealed cell and its eight neighbors are safe.
- Revealing a zero cell opens its connected empty area.
- Flags toggle and prevent accidental reveal.
- A mine ends the game; revealing every safe cell wins.
