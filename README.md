# Spacemath

A space shooter where getting hit by meteors forces you to solve algebra.

You fly around, dodge rocks, collect fuel, and shoot lasers. When a meteor catches you, the game pauses and throws an inequality at you. Solve it fast to score more points. Get it wrong and you see the answer before getting back to the action.

Two players take turns. Whoever has more points after 15 minutes wins.

## How to play

**Movement:** Arrow keys or WASD

**Shoot:** Spacebar (costs fuel)

**Boost speed:** Hold Shift (drains fuel faster)

**Submit answer:** Enter

**Reset your work:** Type `\r` and press Enter

**Backspace on fractions:** Works, though it can feel weird

## The math problems

The game generates random inequalities with fractions. Something like:

```
(3x+5)/(2) - (7x-4)/(3) > (2x+8)/(4) + (9x-6)/(5)
```

You solve for x and type your answer in the format `x>3` or `x<-2`.

The answer input supports `<=` and `>=` which convert to the proper symbols.

## Requirements

- Python 3
- Pygame
- SymPy

```bash
pip install pygame sympy
```

## Running it

```bash
python main.py
```

Press `i` on the main menu to see instructions. Press Enter to start.

## What the stats mean

- **Score:** Points from solving problems (faster = more points)
- **Heart:** Lives remaining (starts at 10)
- **Fuel:** Powers lasers and boost (starts at 30, collect oil drops to refill)

## Two-player mode

Player 1 goes first. When they run out of time or hearts, Player 2 gets a fresh spaceship and 15 minutes. The higher score wins.

## Notes

- Hitting meteors with your laser 3 times prevents the next collision from triggering a math problem
- Oil drops spawn every 15 seconds and give +10 fuel
- Solving in under 40 seconds gives 8 points, under 60 gives 6, under 90 gives 4, otherwise 2
- Wrong answers show the correct solution for 1 second before resuming