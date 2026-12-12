# Password Strength Lab

This guide starts with downloading the project and ends with running it. Follow the steps in order; no programming experience is required.

## 1. Download the project
1. Open the [SAMYAR LABS repository](https://github.com/samyaroprogram/SAMYAR-Labs).
2. Click the green **Code** button.
3. Select **Download ZIP** and wait for the download to finish.
4. Right-click the downloaded ZIP file, choose **Extract All...**, then click **Extract**.

## 2. Open this project's folder
1. Open the extracted folder, usually named SAMYAR-Labs-main.
2. Open the **09-password-lab** folder. You should see this project's files here.
3. When this guide asks you to open CMD: click the File Explorer address bar while inside this folder, type cmd, and press Enter. Command Prompt opens in the current folder.
4. Enter the commands below in that CMD window. You do not need to type the folder path manually.

## 3. Requirements
The stable Rust toolchain and Cargo. This is an educational estimator; never enter a real password or confidential text.

## 4. Run the project
1. In the CMD window opened inside this project folder, run these commands in order:
```powershell
cargo run
```

## 5. How to use it
The program asks for sample text and prints a rough estimate. Use only a made-up sample, never a real password. Input is not saved. This score is not a security guarantee.

## 6. Test the project
To run the available checks, enter this command in the same CMD window:
```powershell
cargo test
```

## 7. Troubleshooting
If cargo is not recognized, install Rust using rustup.rs and reopen CMD. The first build may need internet access to download toolchain components.

---

[Persian guide](README.fa.md) | [Back to project index](../README.md)
