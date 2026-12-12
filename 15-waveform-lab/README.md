# Signal Waveform Lab

A C++17 command-line generator for sampled sine, square, and sawtooth signals in CSV format.

## Build and run
Requires a C++17 compiler (MSVC, GCC, or Clang).

```powershell
g++ -std=c++17 -O2 main.cpp -o waveform.exe
.\waveform.exe sine 1000 sine.csv
.\waveform.exe square 500 square.csv
.\waveform.exe sawtooth 2000 saw.csv
```

Arguments are waveform, sample count, and output path. Defaults are `sine`, `1000`, and `waveform.csv`. Sampling uses 1 kHz and a 5 Hz signal.

## Manual checks
- Generate each of the three waveforms and confirm the CSV header and row count.
- Values should stay within -1 and +1.
- Try an unknown waveform and confirm the program prints usage and exits with code 2.
- Try an unwritable path and confirm a clear error is shown.
