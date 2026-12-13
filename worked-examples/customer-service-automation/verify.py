"""Recalculate illustrative results using only the standard library."""
from pathlib import Path
import csv
import math

def read(name):
    with Path(__file__).with_name(name).open(encoding="utf-8") as data:
        return list(csv.reader(data))[1:]

rates = []
for label, n, ok, repeat, other, cost, wait in read("cohorts.csv"):
    n, ok, repeat, other, cost = map(int, (n, ok, repeat, other, cost))
    assert ok + repeat + other == n
    rates.append((ok/n, n))
    print(label, f"success {ok/n:.1%}, repeat {repeat/n:.1%}, unit cost ${cost/ok:.2f}")

gain = rates[-1][0] - rates[-2][0]
margin = 1.96 * math.sqrt(sum(p*(1-p)/n for p, n in rates[-2:]))
print(f"Gain {gain:.1%}, approximate interval {gain-margin:.1%} to {gain+margin:.1%}")
expected = 500*60/200 + 500*90/800
assert expected == 206.25
print("Expected H1 repeats at H0 rates", expected)
stock = smooth = 40
totals = [0, 0]
for row in read("queue.csv"):
    block, opening, incoming, completed, closing = map(int, row)
    assert opening == stock
    stock += incoming - completed
    assert stock == closing
    smooth += incoming - (40 if block < 4 else 60)
    totals[0] += stock
    totals[1] += smooth
assert totals == [300, 330] and stock == smooth == 40
print("Closing count sums", totals)
