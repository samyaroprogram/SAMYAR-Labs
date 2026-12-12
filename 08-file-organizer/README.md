# Safe File Organizer (Go)

Sorts files in one directory into extension-based folders. It skips directories and hidden entries, prints a dry-run plan by default, and chooses a numbered destination name when a collision exists.

## Requirements
- Go 1.20+

## Preview and apply
```powershell
go run . -dir "C:\Users\You\Downloads"
go run . -dir "C:\Users\You\Downloads" -apply
```
Review the preview first. `-apply` performs the moves in the selected folder.

## Tests
```powershell
go test ./...
```
