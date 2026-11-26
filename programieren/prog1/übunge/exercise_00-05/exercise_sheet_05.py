#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""

╭──────────────────────────-·-ˋˏ-༻𖤓༺-ˎˊ·-──────────────────────────╮
                                HALLO ^^
                   Dieses ist die Abgabe zum aktuellen
 Übungsblatt05. Sie finden weiter unten mehrere Abschnitte, passend zu
                  den einzelnen Aufgaben des Übungsblatts.
                                -Julia
╰──────────────────────────-·-ˋˏ-༻𖤓༺-ˎˊ·-──────────────────────────╯

"""


# Aufgabe 1
def add_snake(snake, skill, template):
    """Fügt ein neues Snake-Tuple in die Liste ein und gibt eine neue Liste zurück"""
    new_snakes = template.copy()
    new_snakes.append((snake, skill))
    return new_snakes

# Aufgabe 2
def is_perfect_number(number):
    """Prüft, ob eine Zahl eine perfekte Zahl ist."""
    if number <= 0:
        return False

    divisor_sum = 0
    for divisor in range(1, number):
        if number % divisor == 0:
            divisor_sum += divisor

    return divisor_sum == number

# Aufgabe 3
def append_square(number, numbers=None):
    """Fügt das Quadrat einer Zahl einer Liste hinzu und gibt die Liste zurück."""
    if numbers is None:
        numbers = []
    number = number ** 2
    numbers.append(number)
    return numbers

# Aufgabe 4
def factorial(number):
    """Berechnet die Fakultät einer Zahl."""
    if number == 0:
        return 1
    return number * factorial(number - 1)


# Aufgabe 5
def euros_to_dollars(customers):
    """Konvertiert Euro-Beträge in Dollar."""
    new_customers = {name: values.copy() for name, values in customers.items()}
    for name, euros in new_customers.items():
        for index, euro in enumerate(euros):
            euros[index] = euro * 1.5
    return new_customers


# Aufgabe 6
def print_random_chess_position():
    """Druckt eine zufällige Schachposition.""" 
    import random
    horizontal = list("ABCDEFGH")
    vertical = list("12345678")
    random_horizontal = random.choice(horizontal)
    print("Horizontal: {}".format(random_horizontal))
    random_vertical = random.choice(vertical)
    print("Vertikal: {}".format(random_vertical))


# Testaufrufe
if __name__ == "__main__":

    SNAKES = [("Cobra", "Venom"), ("Boa", "Constriction")]
    MY_SNAKES = add_snake("Rattlesnake", "Venom", SNAKES)
    print(MY_SNAKES)
    print(SNAKES)  # Unverändert

    print("27 ist eine perfekte Zahl:", is_perfect_number(27))
    print("28 ist eine perfekte Zahl:", is_perfect_number(28))

    print(append_square(7, numbers=[9, 4]))
    print(append_square(1, numbers=[]))
    print(append_square(2))
    print(append_square(3))
    NUMBERS = []
    print(append_square(4, NUMBERS))
    print(append_square(5, NUMBERS))

    #print("Fakultät von 3 ist:", factorial(3))
    #print("Fakultät von 5 ist:", factorial(5))

    CUSTOMER_EUROS = {"Charles": [27, 12], "Jacques": [31, 38]}
    CUSTOMER_DOLLARS = euros_to_dollars(CUSTOMER_EUROS)
    print("Rechnung in Währung Euro:")
    print(CUSTOMER_EUROS)
    print("Rechnung in Währung Dollar:")
    print(CUSTOMER_DOLLARS)

    #print_random_chess_position()
