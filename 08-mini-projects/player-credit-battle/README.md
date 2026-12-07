# Player Credit Battle

A two-player, five-round terminal game. Each player starts with 100 credit points and chooses a symbol whose numeric value is deducted from their credit. The higher symbol value wins that round.

## Run

From the repository root:

```bash
python 08-mini-projects/player_credit_battle.py
```

No third-party packages are required.

## Rules

- Lowercase letters map to 1–26; uppercase letters map to 27–52.
- Digits map to their numeric values; special symbols have values described in the source file.
- A player cannot spend more credit than they have.
- Each round awards one point to the player with the higher value.
- After five rounds, the higher score wins.

## Concepts to study

Functions, dictionaries, loops, input validation, ASCII character values with `ord()`, game state, and recursion for rematches.

## Practice

Add a scoreboard after every round, allow the players to choose their names, or replace the recursive rematch with a loop. Test invalid symbols and exhausted credits.
