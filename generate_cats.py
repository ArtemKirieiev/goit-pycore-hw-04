"""Generate test files with cats' data for homework 4, task 2."""

from faker import Faker

CAT_NAMES_FILE = "cat_names.txt"
DEFAULT_COUNT = 10
MIN_AGE = 1
MAX_AGE = 20
# Length of a MongoDB-like id, e.g. '60b90c1c13067a15887e1ae1'
ID_LENGTH = 24

fake = Faker()


def load_cat_names(file_path: str) -> list[str]:
    """
    Read cat names from a text file, one name per line.

    Parameters
    ----------
    file_path : str
        Path to a UTF-8 text file with cat names. Empty lines are skipped.

    Returns
    -------
    list[str]
        Cat names. Empty list if the file is not found.
    """
    names = []

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                clean_line = line.strip()
                # Skip empty lines, e.g. a blank line at the end of the file
                if not clean_line:
                    continue
                names.append(clean_line)
    except FileNotFoundError:
        print(f"Error: file '{file_path}' not found.")
        return []

    return names


def generate_cat_id() -> str:
    """
    Generate a random 24-character hexadecimal cat id.

    Returns
    -------
    str
        Id like '60b90c1c13067a15887e1ae1'.
    """
    # hexify replaces every '^' with a random hex digit (0-9, a-f)
    return fake.hexify(text="^" * ID_LENGTH)


def generate_cats_file(file_path: str, count: int, names: list[str]) -> None:
    """
    Write a file with random cats: one 'id,name,age' record per line.

    Parameters
    ----------
    file_path : str
        Path to the file to create. An existing file is overwritten.
    count : int
        Number of cats (lines) to generate.
    names : list[str]
        Cat names to choose from. Must not be empty.

    Returns
    -------
    None
    """
    with open(file_path, "w", encoding="utf-8") as file:
        for _ in range(count):
            cat_id = generate_cat_id()
            name = fake.random_element(names)
            age = fake.random_int(MIN_AGE, MAX_AGE)
            file.write(f"{cat_id},{name},{age}\n")


def generate_cats_edge_case_files() -> None:
    """
    Create small files for testing error handling in task 2.

    Creates four files next to the script:

    - ``cats_empty_fields.txt``: valid records with empty name or age;
    - ``cats_broken.txt``: one record has only two fields;
    - ``cats_empty.txt``: no content at all;
    - ``cats_cp1251.txt``: Cyrillic names saved in cp1251, not UTF-8.

    Returns
    -------
    None
    """
    # Empty fields are NOT an error: these records must be in the result
    with open("cats_empty_fields.txt", "w", encoding="utf-8") as file:
        file.write(f"{generate_cat_id()},Tayson,3\n")
        file.write(f"{generate_cat_id()},,1\n")
        file.write(f"{generate_cat_id()},Barsik,\n")

    # A record without the age field is a format error
    with open("cats_broken.txt", "w", encoding="utf-8") as file:
        file.write(f"{generate_cat_id()},Tayson,3\n")
        file.write(f"{generate_cat_id()},Vika\n")

    # Opening in "w" mode and writing nothing creates an empty file
    with open("cats_empty.txt", "w", encoding="utf-8"):
        pass

    # Cyrillic letters in cp1251 are invalid bytes for UTF-8
    with open("cats_cp1251.txt", "w", encoding="cp1251") as file:
        file.write(f"{generate_cat_id()},Мурка,4\n")


def main() -> None:
    """Generate the sample cats file and the edge-case files."""
    names = load_cat_names(CAT_NAMES_FILE)
    # Without names there is nothing to choose from: stop here
    if not names:
        print("No cat names loaded, cats_file.txt was not created.")
        return

    generate_cats_file("cats_file.txt", DEFAULT_COUNT, names)
    print(f"cats_file.txt created: {DEFAULT_COUNT} cats "
          f"({len(names)} names available).")

    generate_cats_edge_case_files()
    print("Edge-case files created: cats_empty_fields.txt, "
          "cats_broken.txt, cats_empty.txt, cats_cp1251.txt.")


if __name__ == "__main__":
    main()