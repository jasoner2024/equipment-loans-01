import sys
import csv
import argparse
from datetime import date
from csv import reader


ap = argparse.ArgumentParser()
ap.add_argument("today", nargs='?', default=date.today())
date_today = sys.argv[3]

new_list = []

with open(sys.argv[1], 'r') as f:
    next(f)
    data = csv.reader(f)
    for row in data:
        new_list.append({
            "today": date_today,
            "count": newlist.get()
        })

