# Game of Life

A Python and Pygame version of **John Horton Conway's Game of Life**. It is a cellular automaton: starting from an initial configuration, the population evolves according to a set of simple rules.

## Features

- Create cells by clicking on the board; hold the left mouse button to add multiple cells in a row.
- Remove a cell, or erase multiple cells by holding the left mouse button starting on a live cell.
- Start or pause the simulation with the spacebar or the button in the top-left corner.
- Zoom in with **Shift + `+`** and zoom out with **Shift + `°`**.
- Resize the window.

## Installation and launch

Python 3.10 or later is required. From the project directory, install the dependencies:

```bash
python -m pip install pygame pygame-widgets
```

Then run the game:

```bash
python pygame_jdlv.py
```

## Rules

Each cell is either alive or dead. At each generation, a cell counts its eight neighbors:

- A live cell survives if it has **2 or 3 live neighbors**; otherwise, it dies.
- A dead cell becomes alive if it has **exactly 3 live neighbors**.

This rule is commonly written as **B3/S23** ("birth at 3, survival at 2 or 3").

## Common patterns

In the diagrams below, `#` represents a live cell and `.` a dead cell. Click the `#` positions to create each pattern.

### Still lifes

These patterns remain unchanged from one generation to the next:

**Block** (a 4-cell still life):

```text
##
##
```

**Beehive** (a 6-cell still life):

```text
.##.
#..#
.##.
```

### Oscillators

These patterns return to their initial state after a fixed number of generations:

**Blinker** — period 2:

```text
###
```

**Toad** — period 2:

```text
.###
###.
```

**Beacon** — period 2:

```text
##..
##..
..##
..##
```

The **Pulsar** is a larger oscillator with period 3; the **penta-decathlon** has period 15.

### Spaceships

Spaceships move while repeating their shape:

**Glider** — a 3 × 3 pattern that moves diagonally every 4 generations:

```text
.#.
..#
###
```

Other well-known spaceships include the **LWSS** (*Lightweight Spaceship*), which moves horizontally.

For more cell patterns, see [Conway's Game of Life on Wikipedia](https://en.wikipedia.org/wiki/Conway%27s_Game_of_Life).
