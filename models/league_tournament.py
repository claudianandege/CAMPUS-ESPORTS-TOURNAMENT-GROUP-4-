from itertools import combinations
from .tournament import Tournament

class LeagueTournament(Tournament):
    """Round-robin tournament: every team plays every other team once."""
    def generate_fixtures(self):
        if self.status == "Draft":
            raise ValueError("Start the tournament before generating fixtures.")
        return list(combinations(self.teams, 2))

    def calculate_standings(self):
        table = {
            team: {"team": team, "played": 0, "wins": 0, "draws": 0,
                   "losses": 0, "points": 0}
            for team in self.teams
        }
        for match in self.matches:
            if match.status != "Completed":
                continue
            home, away = table[match.home_team], table[match.away_team]
            home["played"] += 1
            away["played"] += 1
            if match.home_score > match.away_score:
                home["wins"] += 1
                home["points"] += 3
                away["losses"] += 1
            elif match.away_score > match.home_score:
                away["wins"] += 1
                away["points"] += 3
                home["losses"] += 1
            else:
                home["draws"] += 1
                away["draws"] += 1
                home["points"] += 1
                away["points"] += 1
        return sorted(table.values(),
                      key=lambda r: (r["points"], r["wins"], r["team"].team_name),
                      reverse=True)
