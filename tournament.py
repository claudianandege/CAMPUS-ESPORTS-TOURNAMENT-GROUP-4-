from abc import ABC, abstractmethod

class Tournament(ABC):
    """Abstract base class for tournament formats."""
    def __init__(self, tournament_id, name, game_title, max_teams):
        self.__tournament_id = self._text(tournament_id, "Tournament ID")
        self.__name = self._text(name, "Tournament name")
        self.__game_title = self._text(game_title, "Game title")
        if type(max_teams) is not int or max_teams < 2:
            raise ValueError("Maximum teams must be an integer of at least 2.")
        self.__max_teams = max_teams
        self.__status = "Draft"
        self.__teams = []
        self.__matches = []

    @staticmethod
    def _text(value, label):
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{label} cannot be empty.")
        return value.strip()

    @property
    def tournament_id(self): return self.__tournament_id
    @property
    def name(self): return self.__name
    @property
    def game_title(self): return self.__game_title
    @property
    def max_teams(self): return self.__max_teams
    @property
    def status(self): return self.__status
    @property
    def teams(self): return tuple(self.__teams)
    @property
    def matches(self): return tuple(self.__matches)

    def register_team(self, team):
        from .team import Team
        if self.__status != "Draft":
            raise ValueError("Teams can only be registered before the tournament starts.")
        if not isinstance(team, Team):
            raise TypeError("Only Team objects can be registered.")
        if team in self.__teams:
            raise ValueError("Team is already registered.")
        if len(self.__teams) >= self.__max_teams:
            raise ValueError("Tournament has reached its maximum team capacity.")
        self.__teams.append(team)

    def start_tournament(self):
        if self.__status != "Draft":
            raise ValueError("Only a draft tournament can be started.")
        if len(self.__teams) < 2:
            raise ValueError("At least two teams are required to start.")
        self.__status = "Ongoing"

    def add_match(self, match):
        if self.__status != "Ongoing":
            raise ValueError("Matches can only be added to an ongoing tournament.")
        if match.tournament is not self:
            raise ValueError("Match belongs to another tournament.")
        if match.home_team not in self.__teams or match.away_team not in self.__teams:
            raise ValueError("Both teams must be registered in this tournament.")
        if match in self.__matches:
            raise ValueError("Match is already registered.")
        self.__matches.append(match)

    def complete_tournament(self):
        if self.__status != "Ongoing":
            raise ValueError("Only an ongoing tournament can be completed.")
        if not self.__matches:
            raise ValueError("Tournament must have matches before completion.")
        if any(m.status not in ("Completed", "Cancelled") for m in self.__matches):
            raise ValueError("All matches must be completed or cancelled.")
        self.__status = "Completed"

    @abstractmethod
    def generate_fixtures(self): pass

    @abstractmethod
    def calculate_standings(self): pass
