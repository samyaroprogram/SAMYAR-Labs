# Expense Tracker (C#)

A local console expense tracker with add, list, and total operations. Data is persisted in a CSV file beside the built application.

## Requirements and run
- .NET 8 SDK.
- Run `dotnet run` in this folder.
- Enter dates as `YYYY-MM-DD`, amounts as positive numbers using `.` for decimals, and use option 4 to exit.
- The CSV file is `expenses.csv` in the application output directory.

## Manual checks
- Add an expense with a note containing a comma and quotation mark.
- List entries and confirm the note is preserved.
- Exit and restart; data should load from CSV.
- Check the total and try invalid or negative amounts.

Amounts are stored as decimal values. The app does not assume a currency; enter values consistently in your chosen currency.
