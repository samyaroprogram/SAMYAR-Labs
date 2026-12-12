# Synthetic Climate Lab

This guide starts with downloading the project and ends with running it. Follow the steps in order; no programming experience is required.

## 1. Download the project
1. Open the [SAMYAR LABS repository](https://github.com/samyaroprogram/SAMYAR-Labs).
2. Click the green **Code** button.
3. Select **Download ZIP** and wait for the download to finish.
4. Right-click the downloaded ZIP file, choose **Extract All...**, then click **Extract**.

## 2. Open this project's folder
1. Open the extracted folder, usually named SAMYAR-Labs-main.
2. Open the **18-synthetic-climate** folder. You should see this project's files here.
3. When this guide asks you to open CMD: click the File Explorer address bar while inside this folder, type cmd, and press Enter. Command Prompt opens in the current folder.
4. Enter the commands below in that CMD window. You do not need to type the folder path manually.

## 3. Requirements
Go 1.20 or newer.

## 4. Run the project
1. In the CMD window opened inside this project folder, run these commands in order:
```powershell
go run .
```

## 5. How to use it
The app generates an SVG chart from fully synthetic monthly values. The default creates climate.svg with 36 months. For 60 months: go run . -months 60 -out climate.svg. Open the SVG in a browser. These are not real observations or a weather forecast.

## 6. Test the project
To run the available checks, enter this command in the same CMD window:
```powershell
go run . -months 0
```

## 7. Troubleshooting
If go is not recognized, install Go and reopen CMD. If the output is elsewhere, provide a full path with -out.

---

[Persian guide](README.fa.md) | [Back to project index](../README.md)
