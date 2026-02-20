import unittest
from family_tree import FamilyTree
from person import Gender


class TestAddChild(unittest.TestCase):

    def setUp(self):
        self.tree = FamilyTree()

    def test_add_child_success(self):
        result = self.tree.add_child("Flora", "Minerva", "Female")
        self.assertEqual(result, "CHILD_ADDED")
        minerva = self.tree.find("Minerva")
        self.assertIsNotNone(minerva)
        self.assertEqual(minerva.gender, Gender.FEMALE)

    def test_add_child_mother_not_found(self):
        result = self.tree.add_child("Luna", "Lola", "Female")
        self.assertEqual(result, "PERSON_NOT_FOUND")

    def test_add_child_to_male_fails(self):
        result = self.tree.add_child("Ted", "Bella", "Female")
        self.assertEqual(result, "CHILD_ADDITION_FAILED")

    def test_add_child_invalid_gender(self):
        result = self.tree.add_child("Flora", "Unknown", "Alien")
        self.assertEqual(result, "CHILD_ADDITION_FAILED")

    def test_added_child_has_correct_mother(self):
        self.tree.add_child("Flora", "Minerva", "Female")
        minerva = self.tree.find("Minerva")
        self.assertEqual(minerva.mother.name, "Flora")

    def test_added_child_has_correct_father(self):
        self.tree.add_child("Flora", "Minerva", "Female")
        minerva = self.tree.find("Minerva")
        self.assertEqual(minerva.father.name, "Bill")


class TestGetRelationship(unittest.TestCase):

    def setUp(self):
        self.tree = FamilyTree()
        self.tree.add_child("Flora", "Minerva", "Female")

    def test_maternal_aunt(self):
        # Remus's maternal aunt = Victoire's sisters = Dominique + Minerva (just added)
        result = self.tree.get_relationship("Remus", "Maternal-Aunt")
        self.assertIn("Dominique", result)
        self.assertIn("Minerva", result)

    def test_siblings_of_minerva(self):
        # Minerva's siblings = Victoire, Dominique, Louis
        result = self.tree.get_relationship("Minerva", "Siblings")
        self.assertIn("Victoire", result)
        self.assertIn("Dominique", result)
        self.assertIn("Louis", result)

    def test_person_not_found(self):
        result = self.tree.get_relationship("Luna", "Maternal-Aunt")
        self.assertEqual(result, "PERSON_NOT_FOUND")

    def test_sister_in_law_of_lily(self):
        # Lily has no spouse, so sister-in-law = wives of her brothers (James, Albus)
        # James and Albus have no spouses in tree, so result = NONE
        result = self.tree.get_relationship("Lily", "Sister-In-Law")
        self.assertEqual(result, "NONE")

    def test_son(self):
        result = self.tree.get_relationship("Ronald", "Son")
        self.assertIn("Malfoy", result)
        self.assertIn("Hugo", result)

    def test_daughter(self):
        result = self.tree.get_relationship("Ronald", "Daughter")
        self.assertIn("Rose", result)

    def test_paternal_uncle(self):
        # Malfoy's paternal uncle = Ronald's brothers = Bill, Charlie, Percy
        result = self.tree.get_relationship("Malfoy", "Paternal-Uncle")
        self.assertIn("Bill", result)
        self.assertIn("Charlie", result)
        self.assertIn("Percy", result)

    def test_maternal_uncle(self):
        # Malfoy's maternal uncle = Helen's brothers = NONE (Helen has no siblings in tree)
        result = self.tree.get_relationship("Malfoy", "Maternal-Uncle")
        self.assertEqual(result, "NONE")

    def test_no_relationship_returns_none(self):
        result = self.tree.get_relationship("Arthur", "Siblings")
        self.assertEqual(result, "NONE")

    def test_add_child_then_get_siblings(self):
        # Regression: adding a child and checking their siblings
        self.tree.add_child("Helen", "NewChild", "Male")
        result = self.tree.get_relationship("NewChild", "Siblings")
        self.assertIn("Malfoy", result)
        self.assertIn("Rose", result)
        self.assertIn("Hugo", result)


class TestEdgeCases(unittest.TestCase):

    def setUp(self):
        self.tree = FamilyTree()

    def test_unknown_relationship(self):
        result = self.tree.get_relationship("Ronald", "Cousin")
        self.assertEqual(result, "NONE")

    def test_duplicate_child_name(self):
        self.tree.add_child("Flora", "Victoire", "Female")
        # Should still work, just adds another Victoire
        # (or could be handled as error - our impl allows it)
        result = self.tree.find("Victoire")
        self.assertIsNotNone(result)


if __name__ == "__main__":
    unittest.main(verbosity=2)
