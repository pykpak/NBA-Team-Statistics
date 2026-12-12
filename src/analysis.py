import numpy as np
import matplotlib.pyplot as plt

from pathlib import Path
from load_data import load_data


def number(row, column):
    return float(row[column])

def count_rows(data):
    return len(data)