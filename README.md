# Sudoku Generator

Ein in Python geschriebener Sudoku-Generator, der gültige Rätsel mit konfigurierbarer Schwierigkeit erzeugt. Jedes Puzzle hat garantiert genau eine Lösung.

## Features

- 4 Schwierigkeitsstufen: `easy`, `medium`, `hard`, `expert`
- Eindeutige Lösbarkeit jedes generierten Rätsels
- Reproduzierbare Rätsel via Seed-Parameter
- Nutzbar als CLI-Tool oder als Python-Modul

## Voraussetzungen

- Python 3.10+
- Keine externen Abhängigkeiten

## Verwendung

### Kommandozeile

```bash
# Mittelschweres Rätsel (Standard)
python sudoku_generator.py

# Schwierigkeitsstufe wählen
python sudoku_generator.py -d easy
python sudoku_generator.py -d hard
python sudoku_generator.py -d expert

# Lösung mitanzeigen
python sudoku_generator.py -d medium --show-solution

# Reproduzierbares Rätsel mit festem Seed
python sudoku_generator.py --seed 42
```

**Alle Optionen:**

| Option | Beschreibung |
|---|---|
| `-d`, `--difficulty` | Schwierigkeit: `easy`, `medium`, `hard`, `expert` (Standard: `medium`) |
| `--show-solution` | Lösung nach dem Rätsel ausgeben |
| `--seed` | Zufalls-Seed für reproduzierbare Ergebnisse |

### Als Python-Modul

```python
from sudoku_generator import generate, solve, display

# Rätsel generieren
puzzle, solution = generate("hard")

# Rätsel ausgeben
display(puzzle, title="Mein Rätsel")

# Eigenes Rätsel lösen (0 = leere Zelle)
my_grid = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    # ...
]
solve(my_grid)
display(my_grid, title="Gelöst")
```

## Schwierigkeitsstufen

| Stufe | Leere Felder | Verbleibende Hinweise |
|---|---|---|
| `easy` | 35 | 46 |
| `medium` | 45 | 36 |
| `hard` | 52 | 29 |
| `expert` | 58 | 23 |

## Beispielausgabe

```
Sudoku – Medium
╔═══════╦═══════╦═══════╗
║ 2 6 . ║ 4 . . ║ 9 . . ║
║ 7 . 4 ║ . 9 . ║ 8 . . ║
║ . . 3 ║ . 1 5 ║ . 4 6 ║
╠═══════╬═══════╬═══════╣
║ . . 7 ║ 8 . 4 ║ . . 9 ║
║ . . 8 ║ 1 5 . ║ . . . ║
║ . 1 . ║ 3 . . ║ 4 . 8 ║
╠═══════╬═══════╬═══════╣
║ . 7 . ║ . . . ║ 6 9 4 ║
║ 8 4 5 ║ . . . ║ . 7 3 ║
║ . . 6 ║ 7 . . ║ . . 1 ║
╚═══════╩═══════╩═══════╝
  Clues: 36  |  Empty cells: 45
```

## API-Referenz

### `generate(difficulty="medium")`
Generiert ein neues Sudoku-Rätsel.  
Gibt ein Tupel `(puzzle, solution)` zurück – beides 9×9-Listen, wobei `0` für leere Felder steht.

### `solve(grid, randomize=False)`
Löst ein Rätsel in-place per Backtracking.  
Gibt `True` zurück, wenn eine Lösung gefunden wurde.

### `display(grid, title="")`
Gibt ein 9×9-Gitter formatiert auf der Konsole aus.

### `count_solutions(grid, limit=2)`
Zählt die Lösungen eines Rätsels (bis zum angegebenen Limit).  
Nützlich zur Überprüfung der Eindeutigkeit.
