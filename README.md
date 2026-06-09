# Conway’s Game of Life (Python)

A simple terminal-based implementation of Conway’s Game of Life written in Python.

This project simulates a cellular automaton on a 2D grid where each cell evolves over time based on a fixed set of rules.

---

## What it does

The program creates a grid of cells that can either be alive or dead.  
With each iteration, the grid updates based on the number of live neighbors around each cell.

Even though the rules are simple, the system produces complex and often unpredictable patterns over time.

---

## Rules

For each cell in the grid:

- A live cell with 2 or 3 live neighbors stays alive
- A dead cell with exactly 3 live neighbors becomes alive
- All other cells die or remain dead

---

## How to run

Make sure Python is installed, then run:

```bash
python game.py
