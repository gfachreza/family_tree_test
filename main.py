import sys
from family_tree import FamilyTree


def process_file(filepath: str):
    tree = FamilyTree()

    try:
        with open(filepath, "r") as f:
            lines = f.readlines()
    except FileNotFoundError:
        print(f"Error: File '{filepath}' not found.")
        sys.exit(1)

    for line in lines:
        line = line.strip()
        if not line or line.startswith("#"):
            continue

        parts = line.split()

        if parts[0] == "ADD_CHILD":
            if len(parts) != 4:
                print("Invalid ADD_CHILD format. Expected: ADD_CHILD <Mother> <Child> <Gender>")
                continue
            _, mother_name, child_name, gender = parts
            print(tree.add_child(mother_name, child_name, gender))

        elif parts[0] == "GET_RELATIONSHIP":
            if len(parts) != 3:
                print("Invalid GET_RELATIONSHIP format. Expected: GET_RELATIONSHIP <Name> <Relationship>")
                continue
            _, name, relationship = parts
            print(tree.get_relationship(name, relationship))

        else:
            print(f"Unknown command: {parts[0]}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python main.py <input_file>")
        sys.exit(1)

    process_file(sys.argv[1])
