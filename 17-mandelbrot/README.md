# Mandelbrot Explorer

This guide starts with downloading the project and ends with running it. Follow the steps in order; no programming experience is required.

## 1. Download the project
1. Open the [SAMYAR LABS repository](https://github.com/samyaroprogram/SAMYAR-Labs).
2. Click the green **Code** button.
3. Select **Download ZIP** and wait for the download to finish.
4. Right-click the downloaded ZIP file, choose **Extract All...**, then click **Extract**.

## 2. Open this project's folder
1. Open the extracted folder, usually named SAMYAR-Labs-main.
2. Open the **17-mandelbrot** folder. You should see this project's files here.
3. When this guide asks you to open CMD: click the File Explorer address bar while inside this folder, type cmd, and press Enter. Command Prompt opens in the current folder.
4. Enter the commands below in that CMD window. You do not need to type the folder path manually.

## 3. Requirements
A C compiler such as GCC (MSYS2/MinGW-w64) or Clang.

## 4. Run the project
1. In the CMD window opened inside this project folder, run these commands in order:
```powershell
gcc main.c -O2 -o mandelbrot.exe -lm
.\mandelbrot.exe > mandelbrot.ppm
```

## 5. How to use it
Compile the program first. The second command writes mandelbrot.ppm. For a larger image: .\mandelbrot.exe 800 600 150 > mandelbrot.ppm. Open the PPM with an image viewer that supports PPM, or convert it to PNG.

## 6. Test the project
Open mandelbrot.ppm with an image viewer that supports PPM

## 7. Troubleshooting
If gcc is not recognized, install GCC and add its bin folder to PATH. Keep the > redirection: image data is written to standard output.

---

[Persian guide](README.fa.md) | [Back to project index](../README.md)
