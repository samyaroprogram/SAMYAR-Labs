# CSV Analytics CLI (C#)

A dependency-free CSV summary tool. It handles quoted fields and escaped quotes, checks row widths, counts records, and reports min/max/average for numeric columns or non-empty/distinct counts for text columns.

## Requirements
- .NET 8 SDK

## Run
```powershell
dotnet run -- sample.csv
dotnet run -- "C:\path\to\data.csv"
```

## Logic check
```powershell
dotnet run -- --test
```
