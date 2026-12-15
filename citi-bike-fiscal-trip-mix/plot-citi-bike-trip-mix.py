"""Render the published New York City Citi Bike fiscal-year trip comparison."""

from csv import DictReader
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter


HERE = Path(__file__).resolve().parent
SOURCE = HERE / "citi-bike-fiscal-trips.csv"
with SOURCE.open(encoding="utf-8", newline="") as handle:
    data = [{key: int(value) for key, value in row.items()} for row in DictReader(handle)]
years = [entry["fiscal_year"] for entry in data]
assert years == list(range(2022, 2027))
previous, current = data[-2:]
labels = ["Pedal-assist trips", "Classic trips", "All trips"]
fields = ["pedal_assist_trips_thousands", "classic_trips_thousands", "total_trips_thousands"]
change = [(current[field] - previous[field]) / 1000 for field in fields]
shares = [100 * entry[fields[0]] / entry[fields[2]] for entry in data]

BACKGROUND = "#f6f5ef"
INK = "#162535"
MUTED = "#435565"
GRID = "#d8dedc"
TEAL = "#006569"
RUST = "#ad4726"
GRAY = "#5a6672"
FONT = "DejaVu Sans"
plt.rcParams.update({"font.family":FONT,"text.color":INK,"axes.labelcolor":MUTED,"xtick.color":MUTED,"ytick.color":MUTED})
fig = plt.figure(figsize=(12, 10), dpi=120, facecolor=BACKGROUND)
fig.text(.075,.961,"NYC CITI BIKE  /  CITY FISCAL YEARS",fontsize=12,weight="bold",color=TEAL)
fig.text(.075,.850,"Total trips barely moved.\nThe mix changed.",fontsize=35,weight="bold",linespacing=1.09)
fig.text(.075,.807,f"Reported trips went from {previous[fields[2]]/1000:.3f}M to {current[fields[2]]/1000:.3f}M.",fontsize=15,color=MUTED)

fig.text(.075,.744,"Trip changes from FY2025 to FY2026", fontsize=16,weight="bold")
bar = fig.add_axes((.245,.491,.647,.223),facecolor=BACKGROUND)
bar.set_xlim(-1.83,1.83)
bar.set_ylim(2.62,-.65)
bar.set_yticks(range(len(labels)), labels, fontsize=13,color=INK)
bar.set_xticks([-1.5,-1,-.5,0,.5,1,1.5])
bar.xaxis.set_major_formatter(FuncFormatter(lambda x,_: f"{x:g}".replace("-","−")))
bar.grid(axis="x",color=GRID,zorder=0)
bar.axvline(0,color=GRAY,linewidth=.9,zorder=1)
for y,(delta,color) in enumerate(zip(change,(TEAL,RUST,GRAY))):
    bar.barh(y,delta,height=.48,color=color,zorder=2)
    signed = f"{delta:+.3f}M".replace("-", "−")
    if y == 2:
        annotation_x, alignment, text_color = .07, "left", color
    elif delta > 0:
        annotation_x, alignment, text_color = delta - .08, "right", "white"
    else:
        annotation_x, alignment, text_color = delta + .08, "left", "white"
    bar.text(annotation_x, y, signed, ha=alignment, va="center", color=text_color, fontsize=13, weight="bold")
bar.set_xlabel("Change in millions of reported trips",fontsize=11,labelpad=8)
bar.tick_params(length=0,pad=10)
bar.spines[:].set_visible(False)

fig.text(.075,.388,"Pedal-assist share of recorded trips",fontsize=16,weight="bold")
line = fig.add_axes((.123,.13,.771,.224),facecolor=BACKGROUND)
line.set_xlim(2021.9,2026.1)
line.set_ylim(0,100)
line.set_xticks(years,[f"FY{str(year)[2:]}" for year in years])
line.set_yticks((0,25,50,75,100),[f"{y}%" for y in (0,25,50,75,100)])
line.tick_params(length=0,pad=8)
line.grid(axis="y",color=GRID,zorder=1)
line.plot(years,shares,color=TEAL,linewidth=3,marker="o",markersize=8,zorder=2)
for year,share in zip(years,shares):
    line.annotate(f"{share:.1f}%",(year,share),xytext=(0,10),textcoords="offset points",ha="center",va="bottom",fontsize=11,weight="bold",color=TEAL,zorder=3)
line.spines[:].set_visible(False)

fig.text(.075,.061,"Source  NYC Mayor’s Management Report, FY2026 · DOT, p. 349",fontsize=10,color=MUTED)
fig.text(.075,.040,"Reported counts are in thousands. An individual rider or bicycle can account for multiple trips.",fontsize=9,color=MUTED)
fig.savefig(HERE/"citi-bike-fiscal-trip-mix.png",facecolor=BACKGROUND,dpi=120)
print(f"Pedal-assist share  {shares[0]:.3f}% → {shares[-1]:.3f}%")
print(f"FY2025 → FY2026  pedal-assist {change[0]:+.3f}M, classic {change[1]:+.3f}M, all {change[2]:+.3f}M")
