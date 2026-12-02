from .participant import Participant
from .referee import Referee
from .team import Team
from .match import Match
from .league_tournament import LeagueTournament
from .knockout_tournament import KnockoutTournament

class TournamentManager:
    """Coordinates participant, team, tournament and match administration."""
    def __init__(self):
        self.__participants = {}
        self.__teams = {}
        self.__tournaments = {}
        self.__match_number = 0

    @property
    def participants(self): return tuple(self.__participants.values())
    @property
    def teams(self): return tuple(self.__teams.values())
    @property
    def tournaments(self): return tuple(self.__tournaments.values())

    def register_participant(self, participant):
        if not isinstance(participant, Participant):
            raise TypeError("Only Participant objects can be registered.")
        if participant.participant_id in self.__participants:
            raise ValueError("Participant ID is already registered.")
        self.__participants[participant.participant_id] = participant

    def add_team(self, team):
        if not isinstance(team, Team):
            raise TypeError("Only Team objects can be registered.")
        if team.team_id in self.__teams:
            raise ValueError("Team ID is already registered.")
        self.__teams[team.team_id] = team

    def create_tournament(self, tournament_type, tournament_id, name, game_title, max_teams):
        kind = tournament_type.strip().lower() if isinstance(tournament_type, str) else ""
        if kind == "league":
            tournament = LeagueTournament(tournament_id, name, game_title, max_teams)
        elif kind == "knockout":
            tournament = KnockoutTournament(tournament_id, name, game_title, max_teams)
        else:
            raise ValueError("Tournament type must be 'league' or 'knockout'.")
        if tournament.tournament_id in self.__tournaments:
            raise ValueError("Tournament ID is already registered.")
        self.__tournaments[tournament.tournament_id] = tournament
        return tournament

    def register_team(self, team, tournament):
        if self.__teams.get(team.team_id) is not team:
            raise ValueError("Register the team with the manager first.")
        if self.__tournaments.get(tournament.tournament_id) is not tournament:
            raise ValueError("Tournament is not managed by this manager.")
        tournament.register_team(team)

    def schedule_match(self, tournament, home_team, away_team, referee, scheduled_time):
        if self.__tournaments.get(tournament.tournament_id) is not tournament:
            raise ValueError("Tournament is not managed by this manager.")
        if not isinstance(referee, Referee) or self.__participants.get(referee.participant_id) is not referee:
            raise ValueError("Referee must be registered with the manager.")
        self.__match_number += 1
        match = Match(f"M{self.__match_number:03d}", home_team, away_team,
                      referee, scheduled_time, tournament)
        tournament.add_match(match)
        return match

    def assign_referee(self, referee, match):
        if not isinstance(referee, Referee) or self.__participants.get(referee.participant_id) is not referee:
            raise ValueError("Referee must be registered with the manager.")
        if match.status != "Scheduled":
            raise ValueError("Referee can only be changed before the match starts.")
        match._assign_referee(referee)

    def record_result(self, match, home_score, away_score):
        if match.status == "Scheduled":
            match.start_match()
        match.record_score(home_score, away_score)
        match.complete_match()

    def display_tournaments(self):
        if not self.__tournaments:
            return "No tournaments have been created."
        lines = ["TOURNAMENTS"]
        for t in self.__tournaments.values():
            lines.append(f"{t.tournament_id}: {t.name} | {type(t).__name__} | "
                         f"{t.status} | Teams: {len(t.teams)} | Matches: {len(t.matches)}")
        return "\n".join(lines)
