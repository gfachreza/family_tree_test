from person import Person, Gender
from typing import Optional
import data.seed_data as seed_data


class FamilyTree:
    def __init__(self):
        self.members: dict[str, Person] = {}
        seed_data.seed(self)

    # === Internal helpers === #

    def _add_member(self, person: Person) -> Person:
        self.members[person.name] = person
        return person

    def create_couple(self, male_name: str, female_name: str) -> tuple:
        husband = self._add_member(Person(male_name, Gender.MALE))
        wife = self._add_member(Person(female_name, Gender.FEMALE))
        husband.spouse = wife
        wife.spouse = husband
        return husband, wife

    def add_spouse(self, person: Person, spouse_name: str, spouse_gender: Gender) -> Person:
        spouse = self._add_member(Person(spouse_name, spouse_gender))
        person.spouse = spouse
        spouse.spouse = person
        return spouse

    def add_child_to_couple(self, mother: Person, child: Person) -> Person:
        child.mother = mother
        child.father = mother.spouse
        mother.add_child(child)
        if mother.spouse:
            mother.spouse.add_child(child)
        self._add_member(child)
        return child

    def find(self, name: str) -> Optional[Person]:
        return self.members.get(name)

    # === Public API === #

    def add_child(self, mother_name: str, child_name: str, gender: str) -> str:
        mother = self.find(mother_name)

        if not mother:
            return "PERSON_NOT_FOUND"

        if mother.gender != Gender.FEMALE:
            return "CHILD_ADDITION_FAILED"

        try:
            child_gender = Gender(gender)
        except ValueError:
            return "CHILD_ADDITION_FAILED"

        child = Person(child_name, child_gender)
        self.add_child_to_couple(mother, child)
        return "CHILD_ADDED"

    def get_relationship(self, name: str, relationship: str) -> str:
        person = self.find(name)
        if not person:
            return "PERSON_NOT_FOUND"

        result = self._resolve_relationship(person, relationship)

        if not result:
            return "NONE"

        return " ".join(p.name for p in result)

    def _resolve_relationship(self, person: Person, relationship: str) -> Optional[list]:
        rel = relationship.lower().replace("-", "_")

        relationship_map = {
            "son":            lambda p: p.sons,
            "daughter":       lambda p: p.daughters,
            "siblings":       lambda p: p.siblings,
            "paternal_uncle": lambda p: self._paternal_uncles(p),
            "maternal_uncle": lambda p: self._maternal_uncles(p),
            "paternal_aunt":  lambda p: self._paternal_aunts(p),
            "maternal_aunt":  lambda p: self._maternal_aunts(p),
            "sister_in_law":  lambda p: self._sisters_in_law(p),
            "brother_in_law": lambda p: self._brothers_in_law(p),
        }

        handler = relationship_map.get(rel)
        if not handler:
            return None

        return handler(person)

    # === Relationship resolvers === #

    def _paternal_uncles(self, person: Person) -> list:
        if not person.father:
            return []
        return person.father.brothers

    def _maternal_uncles(self, person: Person) -> list:
        if not person.mother:
            return []
        return person.mother.brothers

    def _paternal_aunts(self, person: Person) -> list:
        if not person.father:
            return []
        return person.father.sisters

    def _maternal_aunts(self, person: Person) -> list:
        if not person.mother:
            return []
        return person.mother.sisters

    def _sisters_in_law(self, person: Person) -> list:
        result = []
        if person.spouse:
            result.extend(person.spouse.sisters)
        for sibling in person.siblings:
            if sibling.gender == Gender.MALE and sibling.spouse:
                result.append(sibling.spouse)
        return result

    def _brothers_in_law(self, person: Person) -> list:
        result = []
        if person.spouse:
            result.extend(person.spouse.brothers)
        for sibling in person.siblings:
            if sibling.gender == Gender.FEMALE and sibling.spouse:
                result.append(sibling.spouse)
        return result