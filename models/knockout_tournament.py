from .tournament import Tournament

class KnockoutTournament(Tournament):
    """Generates one elimination round; an unpaired team receives a bye."""
    def generate_fixtures(self):
        if self.status == "Draft":
            raise ValueError("Start the tournament before generating fixtures.")
        teams = list(self.teams)
        return [(teams[i], teams[i + 1]) for i in range(0, len(teams) - 1, 2)]

    def calculate_standings(self):
        wins = {team: 0 for team in self.teams}
        losses = {team: 0 for team in self.teams}
        draws = {team: 0 for team in self.teams}
        for match in self.matches:
            if match.status != "Completed":
                continue
            winner = match.get_winner()
            if winner is None:
                draws[match.home_team] += 1
                draws[match.away_team] += 1
            else:
                loser = match.away_team if winner is match.home_team else match.home_team
                wins[winner] += 1
                losses[loser] += 1
        rows = [{"team": t, "wins": wins[t], "losses": losses[t], "draws": draws[t]}
                for t in self.teams]
        return sorted(rows, key=lambda r: (r["wins"], -r["losses"]), reverse=True)
