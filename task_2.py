"""Homework 4, task 2: read cats' data from a file into a list of dicts."""

CATS_FILES = [
    "cats_file.txt",
    "cats_empty_fields.txt",
    "cats_empty.txt",
    "cats_broken.txt",
    "cats_cp1251.txt",
    "no_such_file.txt",
]


def get_cats_info(path: str) -> list[dict[str, str]]:
    """
    Read cats' records from a text file into a list of dictionaries.

    Each line of the file has the format 'id,name,age'. Empty fields
    are allowed (e.g. 'id,,3') and kept as empty strings. Values are
    stored as strings exactly as they appear in the file.

    Parameters
    ----------
    path : str
        Path to a UTF-8 text file with cats' data.

    Returns
    -------
    list[dict[str, str]]
        One dictionary per cat with keys 'id', 'name' and 'age'.
        Empty list if the file is missing, has a wrong encoding
        or a record does not have exactly three fields.

    Examples
    --------
    For a file with the line '60b90c1c13067a15887e1ae1,Tayson,3':

    >>> get_cats_info("cats_file.txt")
    [{'id': '60b90c1c13067a15887e1ae1', 'name': 'Tayson', 'age': '3'}]
    """
    cats = []

    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                clean_line = line.strip()
                # Skip empty lines, e.g. a blank line at the end of the file
                if not clean_line:
                    continue
                # Unpacking raises ValueError if there are not 3 fields
                cat_id, name, age = clean_line.split(",")
                cats.append({"id": cat_id, "name": name, "age": age})
    except FileNotFoundError:
        print(f"Error: file '{path}' not found.")
        return []
    except UnicodeDecodeError:
        # Must go before ValueError: UnicodeDecodeError is its subclass
        print(f"Error: file '{path}' is not in UTF-8 encoding.")
        return []
    except ValueError:
        print(f"Error: file '{path}' has a record without exactly "
              "3 fields (id,name,age).")
        return []

    return cats


def main() -> None:
    """Run get_cats_info on valid and invalid files."""
    for path in CATS_FILES:
        print(f"--- {path} ---")
        cats_info = get_cats_info(path)
        print(cats_info, end="\n\n")


if __name__ == "__main__":
    main()