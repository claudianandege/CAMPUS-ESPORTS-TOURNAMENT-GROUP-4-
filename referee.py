from .participant import Participant

class Referee(Participant):
    VALID_LEVELS = ("Level 1", "Level 2", "Level 3")

    def __init__(self, participant_id, name, email, certification_level):
        super().__init__(participant_id, name, email)
        self.certification_level = certification_level
        self.__matches_officiated = 0
        self.__counted_matches = set()

    @property
    def certification_level(self):
        return self.__certification_level

    @certification_level.setter
    def certification_level(self, value):
        if not isinstance(value, str) or value.strip() not in self.VALID_LEVELS:
            raise ValueError("Certification must be Level 1, Level 2 or Level 3.")
        self.__certification_level = value.strip()

    @property
    def matches_officiated(self):
        return self.__matches_officiated

    def officiate_match(self, match):
        if match.referee is not self:
            raise ValueError("This referee is not assigned to this match.")
        if match.status != "Completed":
            raise ValueError("Only completed matches count as officiated.")
        if match.match_id not in self.__counted_matches:
            self.__counted_matches.add(match.match_id)
            self.__matches_officiated += 1

    def introduce(self):
        return f"I am {self.name}, certified at {self.certification_level}."
