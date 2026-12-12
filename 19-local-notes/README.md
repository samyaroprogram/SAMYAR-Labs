# Local Notes

This guide starts with downloading the project and ends with running it. Follow the steps in order; no programming experience is required.

## 1. Download the project
1. Open the [SAMYAR LABS repository](https://github.com/samyaroprogram/SAMYAR-Labs).
2. Click the green **Code** button.
3. Select **Download ZIP** and wait for the download to finish.
4. Right-click the downloaded ZIP file, choose **Extract All...**, then click **Extract**.

## 2. Open this project's folder
1. Open the extracted folder, usually named SAMYAR-Labs-main.
2. Open the **19-local-notes** folder. You should see this project's files here.
3. When this guide asks you to open CMD: click the File Explorer address bar while inside this folder, type cmd, and press Enter. Command Prompt opens in the current folder.
4. Enter the commands below in that CMD window. You do not need to type the folder path manually.

## 3. Requirements
JDK 11 or newer and the Kotlin compiler (kotlinc).

## 4. Run the project
1. In the CMD window opened inside this project folder, run these commands in order:
```powershell
kotlinc Main.kt -include-runtime -d notes.jar
java -jar notes.jar
```

## 5. How to use it
After building notes.jar, run it. The menu lets you list, add, and delete notes; option 4 exits. Notes are saved in .samyar-notes.json in your Windows home folder and remain after restarting.

## 6. Test the project
Add a note, exit, then reopen the app

## 7. Troubleshooting
If kotlinc is not recognized, install the Kotlin compiler and configure PATH. If java is not recognized, install a JDK. Do not delete the notes file unless you want to remove saved data.

---

[Persian guide](README.fa.md) | [Back to project index](../README.md)
