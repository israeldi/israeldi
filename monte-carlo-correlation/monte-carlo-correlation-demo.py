from math import sqrt
from random import Random
from statistics import stdev


DAILY_ASSET_SD = 0.02
DRAW_COUNT = 10_000
SEED = 2026


def percentile(values, fraction):
    index = (len(values) - 1) * fraction
    lower = int(index)
    upper = min(lower + 1, len(values) - 1)
    return values[lower] + (index - lower) * (values[upper] - values[lower])


def simulate(shocks, correlation):
    independent_weight = sqrt(1 - correlation * correlation)
    return sorted(
        DAILY_ASSET_SD * (first + correlation * first + independent_weight * second) / 2
        for first, second in shocks
    )


def main():
    random = Random(SEED)
    shocks = [(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(DRAW_COUNT)]

    print('Synthetic one-day outcomes, equal weights and 2% standard deviation per asset')
    print('Correlation  Simulated SD  Theoretical SD      P10       P90')
    for correlation in (0.0, 0.8):
        returns = simulate(shocks, correlation)
        theoretical = DAILY_ASSET_SD * sqrt((1 + correlation) / 2)
        print(f'{correlation:>11.1f}  {stdev(returns):>12.2%}  {theoretical:>14.2%}'
              f'  {percentile(returns, 0.10):>8.2%}  {percentile(returns, 0.90):>8.2%}')


if __name__ == '__main__':
    main()
