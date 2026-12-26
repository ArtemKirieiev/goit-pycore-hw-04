"""Homework 4, task 1: total and average salary from a text file."""

SALARY_FILES = [
    "salary_file.txt",
    "empty_file.txt",
    "broken_format.txt",
    "cp1251_file.txt",
    "no_such_file.txt",
]


def calculate_salary_stats(file_path: str) -> tuple[float, float]:
    """
    Calculate the total and average monthly salary of developers.

    Each line of the file has the format 'First Last,salary'
    (comma without spaces). Empty lines are skipped.

    Parameters
    ----------
    file_path : str
        Path to a UTF-8 text file with developers' salaries.

    Returns
    -------
    tuple[float, float]
        Total salary and average salary. ``(0.0, 0.0)`` if the file
        is missing, empty, has a wrong encoding or invalid data.

    Examples
    --------
    For a file with lines 'Alex Korp,3000', 'Nikita Borisenko,2000'
    and 'Sitarama Raju,1000':

    >>> calculate_salary_stats("salary_file.txt")
    (6000.0, 2000.0)
    """
    total = 0.0
    count = 0

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                # Remove '\n' and spaces around the line
                clean_line = line.strip()
                # Skip empty lines, e.g. an extra blank line at the end
                if not clean_line:
                    continue
                # 'Alex Korp,3000' -> ['Alex Korp', '3000']
                parts = clean_line.split(",")
                # float keeps the fractional part, e.g. '2500.50'
                salary = float(parts[1])
                total += salary
                count += 1
    except FileNotFoundError:
        print(f"Error: file '{file_path}' not found.")
        return 0.0, 0.0
    except UnicodeDecodeError:
        # Must go before ValueError: UnicodeDecodeError is its subclass
        print(f"Error: file '{file_path}' is not in UTF-8 encoding.")
        return 0.0, 0.0
    except (ValueError, IndexError):
        # ValueError: salary is not a number ('abc')
        # IndexError: no comma in the line, so parts[1] doesn't exist
        print(f"Error: file '{file_path}' contains invalid data.")
        return 0.0, 0.0

    # Empty file: no developers, avoid division by zero
    if count == 0:
        print(f"Warning: file '{file_path}' has no salary data.")
        return 0.0, 0.0

    average = total / count
    return total, average


def main() -> None:
    """Run calculate_salary_stats on valid and invalid files."""
    for file_path in SALARY_FILES:
        print(f"--- {file_path} ---")
        total, average = calculate_salary_stats(file_path)
        print(f"Total salary: {total}, Average salary: {average}\n")


if __name__ == "__main__":
    main()