from enum import Enum
from typing import Optional, List


class Gender(Enum):
    MALE = "Male"
    FEMALE = "Female"


class Person:
    def __init__(self, name: str, gender: Gender):
        self.name = name
        self.gender = gender
        self.mother: Optional["Person"] = None
        self.father: Optional["Person"] = None
        self.spouse: Optional["Person"] = None
        self.children: List["Person"] = []

    def add_child(self, child: "Person"):
        self.children.append(child)

    @property
    def sons(self) -> List["Person"]:
        return [c for c in self.children if c.gender == Gender.MALE]

    @property
    def daughters(self) -> List["Person"]:
        return [c for c in self.children if c.gender == Gender.FEMALE]

    @property
    def siblings(self) -> List["Person"]:
        if not self.mother:
            return []
        return [c for c in self.mother.children if c != self]

    @property
    def brothers(self) -> List["Person"]:
        return [s for s in self.siblings if s.gender == Gender.MALE]

    @property
    def sisters(self) -> List["Person"]:
        return [s for s in self.siblings if s.gender == Gender.FEMALE]

    def __repr__(self):
        return f"Person({self.name}, {self.gender.value})"
