# Memory Match (TypeScript + browser JavaScript)

An accessible 4×4 memory-card game with keyboard-operable buttons, move and pair counters, mismatch delay, and restart. `game.ts` contains the typed deck/shuffle helper; `game.js` is the ready-to-run browser implementation so no build tools are required.

## Requirements and run
- A modern browser
- Open `index.html` directly, or run `python -m http.server 8000` and visit `http://localhost:8000`.
- To type-check the helper, install TypeScript and run `tsc --noEmit --target ES2020 game.ts`.

## Manual test checklist
- All 16 cards appear and each symbol has exactly two copies.
- Buttons work with Tab and Enter/Space and expose pressed/disabled state.
- Matching pairs stay visible; mismatches hide again after a short delay.
- Counters update and Restart creates a fresh game.
