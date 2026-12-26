"""Homework 4, task 3: show a directory tree with colored output."""

import sys
from pathlib import Path

from colorama import Fore, Style, init

# Tree drawing symbols, as in the task example
BRANCH = "┣ "       # item that has more items after it
LAST_BRANCH = "┗ "  # last item in a directory
PIPE = "┃ "         # vertical line continuing a parent branch
SPACE = "  "        # no line: the parent branch has already ended

ROOT_ICON = "📦"
DIR_ICON = "📂"
FILE_ICON = "📜"

DIR_COLOR = Fore.BLUE + Style.BRIGHT
FILE_COLOR = Fore.GREEN
ERROR_COLOR = Fore.RED


def print_tree(directory: Path, prefix: str = "") -> None:
    """
    Recursively print the contents of a directory as a colored tree.

    Subdirectories are shown first, then files, both sorted by name
    case-insensitively. Directories and files have different colors.

    Parameters
    ----------
    directory : Path
        Directory whose contents should be printed.
    prefix : str, optional
        Lines and spaces printed before each item to show nesting.
        Built up automatically by recursive calls; leave it empty.

    Returns
    -------
    None
    """
    try:
        # Directories first (is_file() is False), then files;
        # names compared case-insensitively
        items = sorted(
            directory.iterdir(),
            key=lambda path: (path.is_file(), path.name.lower()),
        )
    except PermissionError:
        print(f"{prefix}{LAST_BRANCH}{ERROR_COLOR}[access denied]")
        return

    for index, item in enumerate(items):
        is_last = index == len(items) - 1
        connector = LAST_BRANCH if is_last else BRANCH

        if item.is_dir():
            print(f"{prefix}{connector}{DIR_COLOR}{DIR_ICON}{item.name}/")
            # Children of the last item get empty space instead of a line
            child_prefix = prefix + (SPACE if is_last else PIPE)
            # Recursion: do the same for the subdirectory, one level deeper
            print_tree(item, child_prefix)
        else:
            print(f"{prefix}{connector}{FILE_COLOR}{FILE_ICON}{item.name}")


def main() -> None:
    """Read the directory path from the command line and print its tree."""
    # autoreset=True resets the color after every print();
    # init() also enables colors in the old Windows console
    init(autoreset=True)

    # sys.argv[0] is the script name, sys.argv[1] must be the path
    if len(sys.argv) != 2:
        script_name = Path(sys.argv[0]).name
        print(f"{ERROR_COLOR}Usage: python {script_name} <directory_path>")
        sys.exit(1)

    path = Path(sys.argv[1])

    if not path.exists():
        print(f"{ERROR_COLOR}Error: path '{path}' does not exist.")
        sys.exit(1)

    if not path.is_dir():
        print(f"{ERROR_COLOR}Error: '{path}' is not a directory.")
        sys.exit(1)

    # resolve() turns a relative path like '.' into an absolute one,
    # so the root always has a real name to show
    root = path.resolve()
    print(f"{DIR_COLOR}{ROOT_ICON}{root.name}/")
    print_tree(root)


if __name__ == "__main__":
    main()