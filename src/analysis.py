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

def best_team(data):
    team_wins = {}

    for row in data:
        team = row["ADV.Tm"]
        wins = number(row, "ADV.W")

        if team not in team_wins:
            team_wins[team] = []

        team_wins[team].append(wins)

    averages = {}

    for team in team_wins:
        averages[team] = sum(team_wins[team]) / len(team_wins[team])

    best = max(averages, key=averages.get)

    return best, averages[best]


def season_statistics(data):
    seasons = {}

    for row in data:
        season = row["ADV.Season"]
        win_rate = number(row, "ADV.W.L.")

        if season not in seasons:
            seasons[season] = []

        seasons[season].append(win_rate)

    season_averages = {}

    for season in seasons:
        season_averages[season] = (
            sum(seasons[season]) / len(seasons[season])
        )

    return season_averages

