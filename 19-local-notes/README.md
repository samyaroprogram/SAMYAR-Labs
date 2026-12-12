# Local Notes (Kotlin CLI)

A compact terminal notes app. Notes are stored locally as a JSON array in `~/.samyar-notes.json` (the current user's home directory).

## Requirements and run
- Kotlin/JVM compiler and JDK 11 or newer.
- Compile: `kotlinc Main.kt -include-runtime -d notes.jar`
- Run: `java -jar notes.jar`
- Menu actions list, add, and delete notes. Exit with option 4.

## Manual checks
- Add a note containing quotes and a new line; restart and confirm it is retained.
- List notes and confirm numbering starts at 1.
- Delete a valid note, then try an invalid number.
- Confirm the JSON file is created in the home directory.

The app does not sync or upload notes. Keep the local file backed up if its contents matter.
