# Campus Esports Tournament Manager
**CSC2105 – Object Oriented Programming | Advent 2026 | Python 3.x**

## Scope
Console-based, in-memory university esports tournament management. The program registers participants and teams, creates knockout and league tournaments, schedules matches, assigns referees, records scores and calculates standings. It uses only the Python standard library.

## Run
Open this folder in VS Code. Open a terminal at the project root (the folder containing `main.py`).

```bash
python main.py
```

Run all automated tests:

```bash
python -m unittest discover -s tests -v
```

## OOP concepts
- **Encapsulation:** private/name-mangled attributes, properties, read-only identifiers, controlled operations and validation.
- **Abstraction:** `Participant` and `Tournament` are abstract base classes.
- **Inheritance:** Player, Referee and Coach inherit Participant; LeagueTournament and KnockoutTournament inherit Tournament.
- **Polymorphism:** subclasses implement shared `introduce()`, `generate_fixtures()` and `calculate_standings()` interfaces.

## Main business rules
- Player skill rating is an integer from 0 to 100.
- A player belongs to zero or one team; a team must always have at least one player.
- A team has zero or one coach; a coach may coach multiple teams.
- A tournament needs at least two teams to start and cannot exceed its maximum capacity.
- Every match has exactly two different teams, one referee and one tournament.
- Match transitions: Scheduled -> Live -> Completed, or Scheduled -> Cancelled.
- Scores are non-negative integers. A draw has no winner.
- League scoring: win = 3 points, draw = 1 point per team, loss = 0 points.

## Implementation note
The league generator creates a single round-robin schedule. The knockout generator creates one elimination round by pairing teams in registration order; an unpaired team receives a bye. A full multi-round bracket can be added if required by the lecturer.
