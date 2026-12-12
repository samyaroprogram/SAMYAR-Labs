# Unit Converter (Kotlin CLI)

A small command-line converter for length (m, km, cm, mm), mass (kg, g, lb), and temperature (C, F, K). Incompatible unit families are rejected.

## Requirements
- Kotlin compiler / Kotlin command-line runner
- JDK 17+

## Run
```powershell
kotlin Main.kt 12 km m
kotlin Main.kt 25 c f
kotlin Main.kt 2 kg lb
```

## Tests
```powershell
kotlin Main.kt --test
```
