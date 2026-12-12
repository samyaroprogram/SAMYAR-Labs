# Expense Tracker

This guide starts with downloading the project and ends with running it. Follow the steps in order; no programming experience is required.

## 1. Download the project
1. Open the [SAMYAR LABS repository](https://github.com/samyaroprogram/SAMYAR-Labs).
2. Click the green **Code** button.
3. Select **Download ZIP** and wait for the download to finish.
4. Right-click the downloaded ZIP file, choose **Extract All...**, then click **Extract**.

## 2. Open this project's folder
1. Open the extracted folder, usually named SAMYAR-Labs-main.
2. Open the **23-expense-tracker** folder. You should see this project's files here.
3. When this guide asks you to open CMD: click the File Explorer address bar while inside this folder, type cmd, and press Enter. Command Prompt opens in the current folder.
4. Enter the commands below in that CMD window. You do not need to type the folder path manually.

## 3. Requirements
.NET 8 SDK.

## 4. Run the project
1. In the CMD window opened inside this project folder, run these commands in order:
```powershell
dotnet run
```

## 5. How to use it
A console menu opens to add expenses, list entries, and show the total. Enter dates as YYYY-MM-DD and positive amounts using a dot for decimals. Option 4 exits. Data is saved in expenses.csv beside the app output.

## 6. Test the project
Add an entry, exit, and run again to confirm persistence

## 7. Troubleshooting
If dotnet is not recognized, install the .NET 8 SDK. Find expenses.csv in the application output folder. Use one consistent currency; the app does not assign a currency.

---

[Persian guide](README.fa.md) | [Back to project index](../README.md)
