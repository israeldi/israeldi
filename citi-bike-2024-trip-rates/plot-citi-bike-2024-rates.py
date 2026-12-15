from calendar import month_abbr, monthrange
from csv import DictReader
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

source = Path(__file__).resolve().parent
with (source / 'citi-bike-2024-trips.csv').open(newline='', encoding='utf-8') as file:
    records = list(DictReader(file))

months = [int(row['month'][5:]) for row in records]
trips = [int(row['trips']) for row in records]
days = [monthrange(2024, month)[1] for month in months]
daily = [count / length for count, length in zip(trips, days)]
assert months == list(range(1, 13))
assert sum(trips) == 44_292_951 and sum(days) == 366
assert months[trips.index(max(trips))] == 10
assert months[daily.index(max(daily))] == 9

paper = '#f6f3ed'
ink = '#222932'
muted = '#4d5764'
september = '#06746d'
october = '#794155'
colors = [september if month == 9 else october if month == 10 else '#b6bdc3' for month in months]
figure, axes = plt.subplots(2, 1, figsize=(12.8, 9.6), sharex=True, facecolor=paper)
figure.subplots_adjust(left=.095, right=.96, top=.79, bottom=.16, hspace=.33)
figure.text(.095, .938, 'Which month was busier for Citi Bike?', fontsize=31, weight='bold', color=ink)
figure.text(.095, .891, 'October led in total trips. September had the higher daily average.', fontsize=15, color=ink)
figure.text(.095, .85, 'Qualifying customer trips initiated in New York City, 2024', fontsize=11, color=muted)

for axis, values, title, limit, interval, colorscale in [
    (axes[0], [x / 1_000_000 for x in trips], 'Monthly totals', 6.25, [0, 2, 4, 6], 'M'),
    (axes[1], [x / 1_000 for x in daily], 'Trips per day, by month', 201, [0, 50, 100, 150, 200], 'k'),
]:
    axis.set_facecolor(paper)
    axis.set_title(title, loc='left', fontsize=14, fontweight='bold', color=ink, pad=12)
    axis.set_ylim(0, limit)
    axis.set_yticks(interval)
    axis.yaxis.set_major_formatter(FuncFormatter(lambda x, _, suffix=colorscale: f'{x:g}{suffix}' if x else '0'))
    axis.grid(axis='y', color='#d8d7d2', linewidth=.8)
    axis.set_axisbelow(True)
    axis.tick_params(axis='both', color='#9da3a6', labelcolor=muted, labelsize=10, length=0, pad=7)
    for spine in axis.spines.values():
        spine.set_visible(False)
    axis.bar(months, values, color=colors, width=.72)

for axis, values, digits, suffix, padding in [
    (axes[0], [x / 1_000_000 for x in trips], 2, 'M', .17),
    (axes[1], [x / 1_000 for x in daily], 1, 'k', 5.5),
]:
    for month, color in [(9, september), (10, october)]:
        value = values[month - 1]
        axis.text(month, value + padding, f'{value:.{digits}f}{suffix}', color=color,
                  fontsize=10, fontweight='bold', ha='center', va='bottom')
axes[1].set_xticks(months, [month_abbr[m] for m in months])
figure.text(.095, .075, 'Source  NYC DOT Bike Share Usage Data Report, Q1 2025. Daily rates divide monthly totals by calendar days.', fontsize=10, color=muted)
figure.savefig(source / 'citi-bike-2024-trip-rates.png', facecolor=paper, dpi=160)
print(f'Annual total {sum(trips):,} trips. September {daily[8]:,.2f} per day. October {daily[9]:,.2f} per day.')
