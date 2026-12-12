# Graphical Calculator

This guide starts with downloading the project and ends with running it. Follow the steps in order; no programming experience is required.

## 1. Download the project
1. Open the [SAMYAR LABS repository](https://github.com/samyaroprogram/SAMYAR-Labs).
2. Click the green **Code** button.
3. Select **Download ZIP** and wait for the download to finish.
4. Right-click the downloaded ZIP file, choose **Extract All...**, then click **Extract**.

## 2. Open this project's folder
1. Open the extracted folder, usually named SAMYAR-Labs-main.
2. Open the **07-calculator** folder. You should see this project's files here.
3. When this guide asks you to open CMD: click the File Explorer address bar while inside this folder, type cmd, and press Enter. Command Prompt opens in the current folder.
4. Enter the commands below in that CMD window. You do not need to type the folder path manually.

## 3. Requirements
Python 3.9 or newer with Tkinter. The official Windows Python installer normally includes Tkinter.

## 4. Run the project
1. In the CMD window opened inside this project folder, run these commands in order:
```powershell
python calculator.py
```

## 5. How to use it
A calculator window opens. Enter an arithmetic expression and press Enter. Escape clears the display. Parentheses and recent history are supported.

## 6. Test the project
To run the available checks, enter this command in the same CMD window:
```powershell
python -m unittest -v
```

## 7. Troubleshooting
If the window does not open, your Python installation may lack Tkinter. Modify the official Windows Python installation to include Tcl/Tk. If python is not recognized, enable Add Python to PATH.

---

[Persian guide](README.fa.md) | [Back to project index](../README.md)
