from abc import ABC, abstractmethod

class Participant(ABC):
    """Abstract base class for all registered participants."""
    def __init__(self, participant_id: str, name: str, email: str):
        self.__participant_id = self._text(participant_id, "Participant ID")
        self.name = name
        self.email = email

    @staticmethod
    def _text(value, label):
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{label} cannot be empty.")
        return value.strip()

    @classmethod
    def _email(cls, value):
        value = cls._text(value, "Email")
        local, sep, domain = value.partition("@")
        if not sep or not local or "." not in domain or domain.startswith(".") or domain.endswith("."):
            raise ValueError("Enter a valid email address.")
        return value

    @property
    def participant_id(self):
        return self.__participant_id

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        self.__name = self._text(value, "Name")

    @property
    def email(self):
        return self.__email

    @email.setter
    def email(self, value):
        self.__email = self._email(value)

    @abstractmethod
    def introduce(self):
        pass

    def get_details(self):
        return f"ID: {self.participant_id}\nName: {self.name}\nEmail: {self.email}"
