# QR Code Studio

This guide starts with downloading the project and ends with running it. Follow the steps in order; no programming experience is required.

## 1. Download the project
1. Open the [SAMYAR LABS repository](https://github.com/samyaroprogram/SAMYAR-Labs).
2. Click the green **Code** button.
3. Select **Download ZIP** and wait for the download to finish.
4. Right-click the downloaded ZIP file, choose **Extract All...**, then click **Extract**.

## 2. Open this project's folder
1. Open the extracted folder, usually named SAMYAR-Labs-main.
2. Open the **24-qr-code-studio** folder. You should see this project's files here.
3. When this guide asks you to open CMD: click the File Explorer address bar while inside this folder, type cmd, and press Enter. Command Prompt opens in the current folder.
4. Enter the commands below in that CMD window. You do not need to type the folder path manually.

## 3. Requirements
Python 3.9 or newer, plus the qrcode package and Pillow. The requirements.txt file is included.

## 4. Run the project
1. In the CMD window opened inside this project folder, run these commands in order:
```powershell
python -m pip install -r requirements.txt
python main.py "https://example.com" --output example.png
```

## 5. How to use it
Install dependencies first. The example creates example.png. Replace the sample URL with your own text or link in quotes: python main.py "Your text" --output my-qr.png. The PNG is saved in the current folder.

## 6. Test the project
Scan example.png with a phone QR reader

## 7. Troubleshooting
If pip is not recognized, use python -m pip. If package installation fails, check your internet connection and retry. Put text containing spaces inside quotes.

---

[Persian guide](README.fa.md) | [Back to project index](../README.md)
