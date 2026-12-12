# Safe File Organizer

This guide starts with downloading the project and ends with running it. Follow the steps in order; no programming experience is required.

## 1. Download the project
1. Open the [SAMYAR LABS repository](https://github.com/samyaroprogram/SAMYAR-Labs).
2. Click the green **Code** button.
3. Select **Download ZIP** and wait for the download to finish.
4. Right-click the downloaded ZIP file, choose **Extract All...**, then click **Extract**.

## 2. Open this project's folder
1. Open the extracted folder, usually named SAMYAR-Labs-main.
2. Open the **08-file-organizer** folder. You should see this project's files here.
3. When this guide asks you to open CMD: click the File Explorer address bar while inside this folder, type cmd, and press Enter. Command Prompt opens in the current folder.
4. Enter the commands below in that CMD window. You do not need to type the folder path manually.

## 3. Requirements
Go 1.20 or newer, with the go command available on PATH.

## 4. Run the project
1. In the CMD window opened inside this project folder, run these commands in order:
```powershell
go run . -dir "C:\Users\YOUR-NAME\Downloads"
```

## 5. How to use it
The first command is a dry run and moves nothing. Replace YOUR-NAME with your Windows account folder. Review the plan. Only if it is correct, run: go run . -dir "C:\Users\YOUR-NAME\Downloads" -apply. For your first test, use a temporary test folder, not your real Downloads folder.

## 6. Test the project
To run the available checks, enter this command in the same CMD window:
```powershell
go test ./...
```

## 7. Troubleshooting
If go is not recognized, install Go and reopen CMD. Put paths with spaces inside quotes. Without -apply, the program only previews changes by design.

---

[Persian guide](README.fa.md) | [Back to project index](../README.md)
