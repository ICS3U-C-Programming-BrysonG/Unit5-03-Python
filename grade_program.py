#!/usr/bin/env python3
# Created By: Bryson Grant
# Date: 12/08/26
# This program gets a grade level from a user
# then tells them their medium percentage


def calc_mark(level):
    # Find out their grade
    if level == "4+":
        mark = 97.5
    elif level == "4":
        mark = 90.5
    elif level == "4-":
        mark = 83
    elif level == "3+":
        mark = 78
    elif level == "3":
        mark = 74.5
    elif level == "3-":
        mark = 71
    elif level == "2+":
        mark = 68
    elif level == "2":
        mark = 64.5
    elif level == "2-":
        mark = 61
    elif level == "1+":
        mark = 58
    elif level == "1":
        mark = 54.5
    else:
        mark = 51
    return mark


def main():
    # Get grade level
    level = input("Enter your grade level (ex: 4+, 2-, 1): ")
    if (
        level == "4+"
        or level == "4"
        or level == "4-"
        or level == "3+"
        or level == "3"
        or level == "3-"
        or level == "2+"
        or level == "2"
        or level == "2-"
        or level == "1+"
        or level == "1"
        or level == "1-"
    ):
        mark = calc_mark(level)
        print("Your mark for your level grade {} is {}%".format(level, mark))
    else:
        print("Please enter a valid level grade")

if __name__ == "__main__":
    main()
