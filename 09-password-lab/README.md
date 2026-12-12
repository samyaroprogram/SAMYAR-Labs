# Password Strength Lab (Rust)

A local educational estimator that scores length and character variety and flags a few common patterns. It reads one line, does not save it, and does not generate or retain credentials. The result is a heuristic, not a guarantee of account security.

## Requirements
- Rust stable toolchain (Cargo)

## Run
```powershell
cargo run
```
Enter sample text when prompted. Avoid entering a real password.

## Tests
```powershell
cargo test
```
