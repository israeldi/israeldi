# Which rows can train the model?

When predicting before day 7 closes, a row from day 5 may already have all its features. If its training target needs the day 7 close, the target is still unavailable. With that two-day label horizon, day 4 is the last eligible row. Days 5 and 6 sit in the gap.

Download [the interactive lesson](https://raw.githubusercontent.com/israeldi/israeldi/main/time-series-label-gap/index.html) and open the HTML file in a browser. Change the first test day or the target horizon to see each row move between training, label pending, and test. This is an original fictional exercise.

```python
first_test_day = 7
lookahead = 2
days = range(1, 13)
train_days = [day for day in days if day + lookahead < first_test_day]
assert train_days == [1, 2, 3, 4]
```

The cutoff is strict in this example. With irregular timestamps, use each label’s actual availability time. With equally spaced samples and a fixed horizon, the scikit-learn time-series splitter has a <code>gap</code> parameter for dropping observations immediately before a test fold.

[Return to the 2019 research archive](https://israeldi.github.io/projects/pairs-trading-machine-learning/) · [Read the scikit-learn reference](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html)
