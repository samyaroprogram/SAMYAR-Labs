# Mandelbrot ASCII / PPM Renderer

A dependency-free C program that renders a Mandelbrot set image as portable pixmap (PPM, P3). PPM files can be opened by many image viewers or converted with ImageMagick.

## Build and run
Requires a C compiler and the C standard library.

```powershell
gcc -std=c11 -O2 main.c -lm -o mandelbrot.exe
.\mandelbrot.exe 800 600 150 > mandelbrot.ppm
```

Arguments: width, height, maximum iterations. Defaults are 100, 40, and 80. The output is a text PPM image written to standard output.

## Manual checks
- Run the command above and open `mandelbrot.ppm` in an image viewer.
- Confirm the file begins with `P3`, then dimensions, then `255`.
- Try a dimension below 10 and confirm usage is printed with exit code 2.
- Reduce iterations and observe a coarser boundary.
