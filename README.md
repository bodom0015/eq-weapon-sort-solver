# EverQuest Plane of Guile Weapon Puzzle Solver

Simple Python script that will solve the puzzle from EverQuest's Plane of Guile encounter

## Usage
<img width="408" height="427" alt="Screenshot 2026-11-29 003921" src="https://github.com/user-attachments/assets/6557962e-0580-41d5-860d-1126797de64f" />

For using the solver with a UI, run [WeaponRackPuzzle.exe](https://github.com/bodom0015/eq-weapon-sort-solver/releases/download/1.0.0/WeaponRackSolver.exe)

### Example Puzzles
<img width="823" height="603" alt="1stpuzzle" src="https://github.com/user-attachments/assets/d85ff272-085e-4b16-a67b-6cb831150e71" />

```bash
Loaded Racks: [['spear', 'axe', 'spear', 'axe'], ['spear', 'sword', 'axe'], ['sword', 'axe', 'sword'], ['sword']]

Solved in 10 moves:
1. Move sword: Rack 3 -> Rack 4
2. Move axe: Rack 3 -> Rack 2
3. Move sword: Rack 3 -> Rack 4
4. Move axe: Rack 1 -> Rack 3
5. Move axe: Rack 2 -> Rack 3
6. Move axe: Rack 2 -> Rack 3
7. Move sword: Rack 2 -> Rack 4
8. Move spear: Rack 1 -> Rack 2
9. Move axe: Rack 1 -> Rack 3
10. Move spear: Rack 1 -> Rack 2
```

<img width="823" height="603" alt="2ndpuzzle" src="https://github.com/user-attachments/assets/4304763f-bbe8-4011-8d4f-dba6d0939985" />

```bash
Loaded Racks: [['sword', 'spear', 'sword', 'sword'], ['axe', 'sword', 'spear'], ['axe', 'axe', 'spear', 'spear'], []]

Solved in 10 moves:
1. Move sword: Rack 1 -> Rack 4
2. Move sword: Rack 1 -> Rack 4
3. Move spear: Rack 1 -> Rack 2
4. Move sword: Rack 1 -> Rack 4
5. Move spear: Rack 2 -> Rack 1
6. Move spear: Rack 2 -> Rack 1
7. Move sword: Rack 2 -> Rack 4
8. Move spear: Rack 3 -> Rack 1
9. Move spear: Rack 3 -> Rack 1
10. Move axe: Rack 2 -> Rack 3
```

## Develop
Requirements:
* [Python for Windows](https://www.python.org/downloads/latest/pymanager/)

Now you can run the solver UI:
```bash
python ./solver-ui.py
```

Or run the solver via CLI to solve a particular CSV:
```bash
python ./solver.py puzzle1.csv
python ./solver.py puzzle2.csv
```

### CSV Input Format
```csv
rack1weapon1,rack1weapon2,rack1weapon3,rack1weapon4
rack2weapon1,rack2weapon2,rack2weapon3,rack2weapon4
rack3weapon1,rack3weapon2,rack3weapon3,rack3weapon4
rack4weapon1,rack4weapon2,rack4weapon3,rack4weapon4
```

* Weapons are one of "spear", "sword", or "axe" - these are not case-sensitive
* Empty spaces can be represented as such - e.g. `,,,` is an empty weapon rack

See [`puzzle1.csv`](puzzle1.csv) and [`puzzle2.csv`](puzzle2.csv)

### Packaging
To package as a standalone EXE file, you can install `pyinstaller`
```bash
python -m pip install pyinstaller
```

Then run `pyinstaller` to package the `solver-ui.py` as a Windows executable:
```bash
python -m PyInstaller --onefile --windowed --name WeaponRackSolver solver-ui.py
```
