"""Generate test files with developers' salaries for homework 4, task 1."""

from faker import Faker

MIN_SALARY = 500
MAX_SALARY = 5000
DEFAULT_COUNT = 10

# One generator for the whole script, with Ukrainian names
fake = Faker("uk_UA")


def generate_salary_file(file_path: str, count: int) -> None:
    """
    Write a file with random developers' names and monthly salaries.

    Each line has the format 'First Last,salary' (comma without spaces),
    the file is saved in UTF-8.

    Parameters
    ----------
    file_path : str
        Path to the file to create. An existing file is overwritten.
    count : int
        Number of developers (lines) to generate.

    Returns
    -------
    None
    """
    with open(file_path, "w", encoding="utf-8") as file:
        for _ in range(count):
            first_name = fake.first_name()
            last_name = fake.last_name()
            salary = fake.random_int(MIN_SALARY, MAX_SALARY)
            file.write(f"{first_name} {last_name},{salary}\n")


def generate_edge_case_files() -> None:
    """
    Create small files for testing error handling in task 1.

    Creates three files next to the script:

    - ``empty_file.txt``: no content at all (division by zero case);
    - ``broken_format.txt``: one salary is not a number;
    - ``cp1251_file.txt``: valid data, but saved in cp1251 instead
      of UTF-8 (decoding error case).

    Returns
    -------
    None
    """
    # Opening in "w" mode and writing nothing creates an empty file
    with open("empty_file.txt", "w", encoding="utf-8"):
        pass

    with open("broken_format.txt", "w", encoding="utf-8") as file:
        file.write("Олена Коваленко,3000\n")
        file.write("Іван Петренко,abc\n")

    # Cyrillic letters in cp1251 are invalid bytes for UTF-8
    with open("cp1251_file.txt", "w", encoding="cp1251") as file:
        file.write("Олена Коваленко,3000\n")


def main() -> None:
    """Generate the sample salary file and the edge-case files."""
    generate_salary_file("salary_file.txt", DEFAULT_COUNT)
    print(f"salary_file.txt created: {DEFAULT_COUNT} developers.")

    generate_edge_case_files()
    print("Edge-case files created: empty_file.txt, broken_format.txt, "
          "cp1251_file.txt.")


if __name__ == "__main__":
    main()