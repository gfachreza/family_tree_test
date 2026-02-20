from person import Person, Gender


def seed(tree):

    # Root couple
    arthur, margaret = tree.create_couple("Arthur", "Margaret")

    # Children of Arthur & Margaret
    bill    = tree.add_child_to_couple(margaret, Person("Bill", Gender.MALE))
    charlie = tree.add_child_to_couple(margaret, Person("Charlie", Gender.MALE))
    percy   = tree.add_child_to_couple(margaret, Person("Percy", Gender.MALE))
    ronald  = tree.add_child_to_couple(margaret, Person("Ronald", Gender.MALE))
    ginerva = tree.add_child_to_couple(margaret, Person("Ginerva", Gender.FEMALE))

    # Bill & Flora
    flora = tree.add_spouse(bill, "Flora", Gender.FEMALE)
    victoire  = tree.add_child_to_couple(flora, Person("Victoire", Gender.FEMALE))
    dominique = tree.add_child_to_couple(flora, Person("Dominique", Gender.FEMALE))
    louis     = tree.add_child_to_couple(flora, Person("Louis", Gender.MALE))

    # Victoire & Ted
    ted = tree.add_spouse(victoire, "Ted", Gender.MALE)
    tree.add_child_to_couple(victoire, Person("Remus", Gender.MALE))

    # Percy & Audrey
    audrey = tree.add_spouse(percy, "Audrey", Gender.FEMALE)
    tree.add_child_to_couple(audrey, Person("Molly", Gender.FEMALE))
    tree.add_child_to_couple(audrey, Person("Lucy", Gender.FEMALE))

    # Ronald & Helen
    helen  = tree.add_spouse(ronald, "Helen", Gender.FEMALE)
    malfoy = tree.add_child_to_couple(helen, Person("Malfoy", Gender.MALE))
    rose   = tree.add_child_to_couple(helen, Person("Rose", Gender.FEMALE))
    hugo   = tree.add_child_to_couple(helen, Person("Hugo", Gender.MALE))

    # Malfoy & spouse (unnamed in diagram)
    malfoy_spouse = tree.add_spouse(malfoy, "MalfoySpouse", Gender.FEMALE)
    tree.add_child_to_couple(malfoy_spouse, Person("Draco", Gender.MALE))
    tree.add_child_to_couple(malfoy_spouse, Person("Aster", Gender.FEMALE))

    # Ginerva & Harry
    harry   = tree.add_spouse(ginerva, "Harry", Gender.MALE)
    darcy   = tree.add_child_to_couple(ginerva, Person("Darcy", Gender.FEMALE))
    james   = tree.add_child_to_couple(ginerva, Person("James", Gender.MALE))
    alice   = tree.add_child_to_couple(ginerva, Person("Alice", Gender.FEMALE))
    albus   = tree.add_child_to_couple(ginerva, Person("Albus", Gender.MALE))
    lily    = tree.add_child_to_couple(ginerva, Person("Lily", Gender.FEMALE))

    # Alice & spouse (unnamed in diagram)
    alice_spouse = tree.add_spouse(alice, "AliceSpouse", Gender.MALE)
    tree.add_child_to_couple(alice, Person("William", Gender.MALE))
    tree.add_child_to_couple(alice, Person("Ron", Gender.MALE))
    tree.add_child_to_couple(alice, Person("Ginny", Gender.FEMALE))