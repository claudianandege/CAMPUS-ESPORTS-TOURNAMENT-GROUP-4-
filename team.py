from .player import Player
from .coach import Coach

class Team:
    """A team must always contain at least one player."""
    def __init__(self, team_id, team_name, players, coach=None):
        self.__team_id = self._text(team_id, "Team ID")
        self.team_name = team_name
        self.__players = []
        self.__coach = None
        initial = list(players) if players is not None else []
        if not initial:
            raise ValueError("A team must have at least one player.")
        for player in initial:
            self.add_player(player)
        if coach is not None:
            self.assign_coach(coach)

    @staticmethod
    def _text(value, label):
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{label} cannot be empty.")
        return value.strip()

    @property
    def team_id(self):
        return self.__team_id

    @property
    def team_name(self):
        return self.__team_name

    @team_name.setter
    def team_name(self, value):
        self.__team_name = self._text(value, "Team name")

    @property
    def players(self):
        return tuple(self.__players)

    @property
    def coach(self):
        return self.__coach

    def add_player(self, player):
        if not isinstance(player, Player):
            raise TypeError("Only Player objects can join a team.")
        if player in self.__players:
            raise ValueError("Player is already in this team.")
        if player.team is not None and player.team is not self:
            raise ValueError("Player already belongs to another team.")
        player._assign_team(self)
        self.__players.append(player)

    def remove_player(self, player):
        if player not in self.__players:
            raise ValueError("Player is not in this team.")
        if len(self.__players) == 1:
            raise ValueError("A team must have at least one player.")
        self.__players.remove(player)
        player._remove_from_team(self)

    def assign_coach(self, coach):
        if not isinstance(coach, Coach):
            raise TypeError("Coach must be a Coach object.")
        if self.__coach is coach:
            return
        if self.__coach is not None:
            self.__coach._remove_team(self)
        self.__coach = coach
        coach._add_team(self)

    def get_team_details(self):
        names = ", ".join(p.name for p in self.__players)
        coach_name = self.__coach.name if self.__coach else "Not assigned"
        return f"{self.team_name} ({self.team_id}) | Players: {names} | Coach: {coach_name}"
