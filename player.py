from .participant import Participant

class Player(Participant):
    """Competitor with a gamertag and skill rating from 0 to 100."""
    def __init__(self, participant_id, name, email, gamertag, skill_rating):
        super().__init__(participant_id, name, email)
        self.gamertag = gamertag
        self.skill_rating = skill_rating
        self.__team = None

    @property
    def gamertag(self):
        return self.__gamertag

    @gamertag.setter
    def gamertag(self, value):
        self.__gamertag = self._text(value, "Gamertag")

    @property
    def skill_rating(self):
        return self.__skill_rating

    @skill_rating.setter
    def skill_rating(self, value):
        if type(value) is not int or not 0 <= value <= 100:
            raise ValueError("Skill rating must be an integer from 0 to 100.")
        self.__skill_rating = value

    @property
    def team(self):
        return self.__team

    def _assign_team(self, team):
        if self.__team is not None and self.__team is not team:
            raise ValueError("A player can belong to only one team at a time.")
        self.__team = team

    def _remove_from_team(self, team):
        if self.__team is team:
            self.__team = None

    def update_skill_rating(self, rating):
        self.skill_rating = rating

    def introduce(self):
        return f"I am {self.name}; gamertag: {self.gamertag}; skill: {self.skill_rating}/100."
