# Tic-Tac-Toe AI

This guide starts with downloading the project and ends with running it. Follow the steps in order; no programming experience is required.

## 1. Download the project
1. Open the [SAMYAR LABS repository](https://github.com/samyaroprogram/SAMYAR-Labs).
2. Click the green **Code** button.
3. Select **Download ZIP** and wait for the download to finish.
4. Right-click the downloaded ZIP file, choose **Extract All...**, then click **Extract**.

## 2. Open this project's folder
1. Open the extracted folder, usually named SAMYAR-Labs-main.
2. Open the **03-tictactoe-ai** folder. You should see this project's files here.
3. When this guide asks you to open CMD: click the File Explorer address bar while inside this folder, type cmd, and press Enter. Command Prompt opens in the current folder.
4. Enter the commands below in that CMD window. You do not need to type the folder path manually.

## 3. Requirements
Java Development Kit (JDK) 17 or newer. A JDK is required for both javac and java.

## 4. Run the project
1. In the CMD window opened inside this project folder, run these commands in order:
```powershell
javac TicTacToe.java TicTacToeTest.java
java TicTacToe
```

## 5. How to use it
You play X and the computer plays O. Enter the number of an empty square from 1 to 9. The computer uses minimax.

## 6. Test the project
To run the available checks, enter this command in the same CMD window:
```powershell
java TicTacToeTest
```

## 7. Troubleshooting
If javac is not recognized, install a JDK and add its bin directory to PATH. Check with java -version and javac -version.

---

[Persian guide](README.fa.md) | [Back to project index](../README.md)
