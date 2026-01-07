# Rock–Paper–Scissors–Plus — AI Game Referee

## Overview

This project implements a minimal AI Game Referee for a modified Rock–Paper–Scissors game using Python and Google ADK. The bot runs a best-of-three game, enforces rules deterministically, maintains state across turns, and provides clear feedback.

## Game Rules

- **Best of 3 rounds**
- **Valid moves:** `rock`, `paper`, `scissors`, `bomb`
- `bomb` can be used **once per player**
- `bomb` beats all moves; `bomb` vs `bomb` is a draw
- Invalid input wastes the round
- Game ends automatically after 3 rounds

## Architecture

### State Model

Game state is stored in a Python dictionary and persists across turns:

- Current round
- User score
- Bot score
- Bomb usage per player
- Game over flag

> **Note:** State is not stored in the prompt.

### Separation of Concerns

| Concern | Component |
|---------|-----------|
| Intent Understanding | `validate_player_move` (ADK tool) |
| Game Logic | `determine_round_winner` (ADK tool) |
| State Mutation | `apply_round_result_to_state` (ADK tool) |
| Response Generation | CLI driver loop |

### Google ADK Usage

- Explicit ADK tools are defined for validation, logic, and state updates
- Tools return structured outputs and perform no I/O
- An ADK agent owns the tools, while the game loop orchestrates flow

## Constraints Compliance

- **Language:** Python
- **Framework:** Google ADK
- No databases, external APIs, UI frameworks, or servers
- Simple CLI conversational loop

## Output

- Round-by-round feedback
- Round number, moves played, and winner shown
- Clear final result: **User wins** / **Bot wins** / **Draw**
