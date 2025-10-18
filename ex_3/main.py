from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import List, Optional
from colorama import Fore

def _get_dir_structure(path_str: str) -> Path:
    p = Path(path_str)
    if not p.is_dir():
        raise argparse.ArgumentTypeError(f"'{path_str}' is not an directory")
    return p.resolve()


def parse_args(argv: Optional[List[str]] = None) -> argparse.Namespace:
    """
    Parse CLI arguments.

    """
    description = "List directory tool"
    epilog = (
        "Examples:\n"
        "  python main.py .\n"
        "  python main.py path/to/dir\n"
    )

    parser = argparse.ArgumentParser(
        prog="ex_3",
        description=description,
        epilog=epilog,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )

    # Positional arguments
    parser.add_argument(
        "input",
        type=_get_dir_structure,
        help="Path to directory.",
    )

    return parser.parse_args(argv)

    
def run(args: argparse.Namespace) -> int:
    """
    Main program logic separated from parsing for testability.
    Returns exit code (0 = success).
    """

    try:
        if args.input:
            print(f"{Fore.RED}{args.input.name}/")
            list_dir(args.input)
        return 0
    except Exception as exc:
        print(f"ERROR: error heppens...\n{exc}")
        return 1


#function to list dir, main logic here
def list_dir(path, indent=3):

    spaces  = " " * indent

    for i in path.iterdir():
        if i.is_dir():
            print(f"{Fore.RED}{spaces}{i.name}/")
            list_dir(i, indent + 3)
        else:
            print(f"{Fore.GREEN}{spaces}{i.name}")


def main(argv: Optional[List[str]] = None) -> int:
    args = parse_args(argv)

    return run(args)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
