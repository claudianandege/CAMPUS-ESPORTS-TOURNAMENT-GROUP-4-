from .participant import Participant

class Coach(Participant):
    def __init__(self, participant_id, name, email, years_experience):
        super().__init__(participant_id, name, email)
        self.years_experience = years_experience
        self.__teams = set()

    @property
    def years_experience(self):
        return self.__years_experience

    @years_experience.setter
    def years_experience(self, value):
        if type(value) is not int or value < 0:
            raise ValueError("Years of experience must be a non-negative integer.")
        self.__years_experience = value

    @property
    def teams(self):
        return tuple(self.__teams)

    def assign_team(self, team):
        team.assign_coach(self)

    def _add_team(self, team):
        self.__teams.add(team)

    def _remove_team(self, team):
        self.__teams.discard(team)

    def introduce(self):
        return f"I am {self.name}, with {self.years_experience} years of coaching experience."
