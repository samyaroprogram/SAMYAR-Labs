# Signal Waveform Lab

This guide starts with downloading the project and ends with running it. Follow the steps in order; no programming experience is required.

## 1. Download the project
1. Open the [SAMYAR LABS repository](https://github.com/samyaroprogram/SAMYAR-Labs).
2. Click the green **Code** button.
3. Select **Download ZIP** and wait for the download to finish.
4. Right-click the downloaded ZIP file, choose **Extract All...**, then click **Extract**.

## 2. Open this project's folder
1. Open the extracted folder, usually named SAMYAR-Labs-main.
2. Open the **15-waveform-lab** folder. You should see this project's files here.
3. When this guide asks you to open CMD: click the File Explorer address bar while inside this folder, type cmd, and press Enter. Command Prompt opens in the current folder.
4. Enter the commands below in that CMD window. You do not need to type the folder path manually.

## 3. Requirements
A C++17 compiler such as GCC/g++ or MSVC.

## 4. Run the project
1. In the CMD window opened inside this project folder, run these commands in order:
```powershell
g++ -std=c++17 -O2 -Wall -Wextra -pedantic main.cpp -o waveform.exe
.\waveform.exe sine 1000 sine.csv
```

## 5. How to use it
The command creates 1,000 sine samples in sine.csv. For square: .\waveform.exe square 1000 square.csv. For sawtooth: .\waveform.exe sawtooth 1000 saw.csv. Open the CSV in Excel or a text editor.

## 6. Test the project
Open generated CSV in a spreadsheet

## 7. Troubleshooting
If g++ is not recognized, install GCC and add its bin folder to PATH. Compile first to create waveform.exe, then generate CSV files.

---

[Persian guide](README.fa.md) | [Back to project index](../README.md)
