# 2048 (C#)

A dependency-free 4×4 terminal 2048 game. The move engine is deterministic apart from seeded tile placement, merges equal adjacent tiles once per move, tracks score, and detects a full board with no legal moves.

## Requirements
- .NET 8 SDK

## Run
```powershell
dotnet run
```
Use **W/A/S/D** or the arrow keys. Press **Q** to quit.

## Logic check
```powershell
dotnet run -- --test
```
