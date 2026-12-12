# Unit Converter

This guide starts with downloading the project and ends with running it. Follow the steps in order; no programming experience is required.

## 1. Download the project
1. Open the [SAMYAR LABS repository](https://github.com/samyaroprogram/SAMYAR-Labs).
2. Click the green **Code** button.
3. Select **Download ZIP** and wait for the download to finish.
4. Right-click the downloaded ZIP file, choose **Extract All...**, then click **Extract**.

## 2. Open this project's folder
1. Open the extracted folder, usually named SAMYAR-Labs-main.
2. Open the **11-unit-converter** folder. You should see this project's files here.
3. When this guide asks you to open CMD: click the File Explorer address bar while inside this folder, type cmd, and press Enter. Command Prompt opens in the current folder.
4. Enter the commands below in that CMD window. You do not need to type the folder path manually.

## 3. Requirements
JDK 11 or newer and the Kotlin compiler (kotlinc).

## 4. Run the project
1. In the CMD window opened inside this project folder, run these commands in order:
```powershell
kotlinc Main.kt -include-runtime -d converter.jar
java -jar converter.jar 12 km m
```

## 5. How to use it
First compile the JAR. Examples: java -jar converter.jar 12 km m (kilometres to metres), java -jar converter.jar 25 c f (Celsius to Fahrenheit), java -jar converter.jar 2 kg lb (kilograms to pounds). Units must belong to compatible groups.

## 6. Test the project
To run the available checks, enter this command in the same CMD window:
```powershell
java -jar converter.jar --test
```

## 7. Troubleshooting
If kotlinc is not recognized, install the Kotlin compiler and add its bin folder to PATH. Make sure a JDK is installed and java -version works.

---

[Persian guide](README.fa.md) | [Back to project index](../README.md)
