#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""

╭──────────────────────────-·-ˋˏ-༻𖤓༺-ˎˊ·-──────────────────────────╮
                                HALLO ^^
                   Dieses ist die Abgabe zum aktuellen
 Übungsblatt06. Sie finden weiter unten mehrere Abschnitte, passend zu
                  den einzelnen Aufgaben des Übungsblatts.
                                -Julia
╰──────────────────────────-·-ˋˏ-༻𖤓༺-ˎˊ·-──────────────────────────╯

"""

# Aufgaben 1 und 2

def calculate_digit_sum(number):
    """Calculate digit sum of number
    The digit sum of a natural number is the sum of all its digits. It
    is being calculated by looping over the digits and adding them one
    by one.

    :param number: Positive integer
    :type number: int
    :return: Digit sum of number
    :rtype: int
    """
    number_as_string = str(number)
    digit_sum = 0
    try:
        if number < 0:
            return None
    except ValueError:
        return None
    for digit_as_string in number_as_string:
        digit = int(digit_as_string)
        digit_sum = digit_sum + digit
    return digit_sum

# Aufgabe 3

def multiple_digit_sum_iterative(number):
    """Repetitively calculate digit sum

    Repeat the calculation of the digit sum by using the previously
    calculated digit sum as the new number. In the end, only one digit
    is left.

    :param number: Positive integer
    :type number: int
    :return: Final digit of repetitive calculation of digit sum
    :rtype: int
    """
    digit_sum = number
    while digit_sum > 9:
        digit_sum = calculate_digit_sum(digit_sum)
    return digit_sum

def multiple_digit_sum_recursive(number):
    """Repetitively calculate digit sum bit recursive"""
    if number <= 9:
        return number
    number = calculate_digit_sum(number)
    return multiple_digit_sum_recursive(number)


# Aufgabe 4

def convert_raw_data(source, destination):
    """convert source file to destination file by calculating 
    digit sums of all entries and saving the result in destination file"""

    with open(source, "r") as s:
        text = s.read()
    with open(destination, "w") as d:
        for line in text.splitlines():
            values = line.split(",")
            digit_sums = [str(calculate_digit_sum(int(value))) for value in values]
            d.write(",".join(digit_sums) + "\n")
    return destination

# Testaufrufe

if __name__ == "__main__":
    print(calculate_digit_sum(5237))
    print(calculate_digit_sum(-5237))
    print(multiple_digit_sum_iterative(5237))
    print(multiple_digit_sum_recursive(5237))
    convert_raw_data("raw_data.csv", "digit_sums.csv")


# DER EXCURS
import matplotlib.pyplot as plt
import numpy as np

filename ="digit_sums.csv"
x, y =np.loadtxt(filename, delimiter=",", unpack=True)
plt.plot(x, y, linestyle="", marker=".")
plt.gca().set_aspect("equal")
plt.show()
