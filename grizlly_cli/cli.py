#!/usr/bin/env python3
"""Command-line interface for grizzly cli."""

import sys

from grizlly_cli.program_run import execute_program


def main():
    try:
        execute_program()
    except PermissionError:
        print("You are not allowed with your current permissions to run the program")
        sys.exit(1)
    except Exception as error:
        print("Error occured during program execution: ",error)
        sys.exit(1)
        
if __name__ == "__main__":
    main()