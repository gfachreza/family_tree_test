# Glynac Family Tree - Coding Challenge

## Overview

A solution to model and query the Arthur family tree from the planet Lengaburu.
Built in **Python** using OOP principles, clean architecture, and extensible design.

## Language Choice

Python was chosen as it best reflects the quality of code I can produce and defend in a review session. The solution demonstrates strong OOP design, SOLID principles, and extensible architecture which are language-agnostic fundamentals.

## Project Structure

```
family_tree_test/
├── person.py           		# Data model - Person class
├── family_tree.py      		# Core logic - FamilyTree class (AddChild, GetRelationship)
├── main.py             		# Entry point - reads input file, prints output
├── test_family_tree.py 		# Unit tests
└── data/
    └── seed_data.py    		# Family tree based on the test case
└── input/
    ├── sample1.txt     		# Sample from brief
    └── testnewchildrelationship.txt    # Test new child relationships
```

## Design Decisions

### Data Model (`person.py`)

- `Gender` enum for type safety
- `Person` class stores: name, gender, mother, father, spouse, children
- Children stored as ordered list (preserving insertion order per requirements)

### Family Tree (`family_tree.py`)

- `FamilyTree` manages all members via a name-indexed dictionary for O(1) lookup
- `add_child()` validates mother exists and is female before adding
- `get_relationship()` uses a **relationship map** — a dictionary mapping relationship names to handler functions
- This makes adding new relationships trivial (just add one line to the map)

### Extensibility

Adding a new relationship is as simple as:

```python
relationship_map = {
    ...
    "grandmother": lambda p: self._grandmothers(p),  # add here
}

def _grandmothers(self, person):  # add handler
    result = []
    if person.mother and person.mother.mother:
        result.append(person.mother.mother)
    ...
    return result
```

## How to Run

### Run with input file

```bash
python3 main.py input/sample1.txt
```

### Run tests

```bash
python3 -m unittest test_family_tree -v
```

## Sample Output

**Input (sample1.txt):**

```
ADD_CHILD Flora Minerva Female
GET_RELATIONSHIP Remus Maternal-Aunt
GET_RELATIONSHIP Minerva Siblings
```

**Output:**

```
CHILD_ADDED
Dominique Minerva
Victoire Dominique Louis
```

## Supported Relationships

| Relationship   | Definition                               |
| -------------- | ---------------------------------------- |
| Son            | Male children                            |
| Daughter       | Female children                          |
| Siblings       | All brothers and sisters                 |
| Paternal-Uncle | Father's brothers                        |
| Maternal-Uncle | Mother's brothers                        |
| Paternal-Aunt  | Father's sisters                         |
| Maternal-Aunt  | Mother's sisters                         |
| Sister-In-Law  | Spouse's sisters + wives of siblings     |
| Brother-In-Law | Spouse's brothers + husbands of siblings |

## Error Handling

| Output                    | Meaning                            |
| ------------------------- | ---------------------------------- |
| `CHILD_ADDED`           | Success                            |
| `CHILD_ADDITION_FAILED` | Mother is male, or invalid gender  |
| `PERSON_NOT_FOUND`      | Name not in family tree            |
| `NONE`                  | Relationship exists but no results |

## Assumptions

- Children are added only through the mother (as specified)
- Names are unique in the family tree
- The initial tree is seeded based on the diagram provided
- Some spouses in the tree are unnamed — they are added with placeholder names internally
- Order of results follows insertion order into the family tree
