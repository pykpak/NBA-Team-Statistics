import numpy as np
import matplotlib.pyplot as plt

from pathlib import Path
from load_data import load_data


def number(row, column):
    return float(row[column])


def count_rows(data):
    return len(data)


def average_wins(data):
    wins = [number(row, "ADV.W") for row in data]
    return sum(wins) / len(wins)

