# 12 rules the men who lost everything ignored

The math behind the article *"The greatest trader in history was wrong 49% of the time. He made $100 billion anyway."*

## What's inside

| File | What it does |
|---|---|
| `ubo_survival_kit.py` | Plain Python 3, nothing to install. Expectancy, odds of being ahead, position size, Kelly, leverage wipe-out move, loss recovery, volatility drag, martingale ruin simulation and a too-smooth check for any track record. Run it and it prints every number in the article. |
| [`PROMPTS.md`](PROMPTS.md) | 10 copy-paste prompts for Claude Opus 5.6 that check your trade, size, leverage and exposure before the market does. |
| `calculator.html` | Interactive risk calculator. Open it in any browser and type your own numbers. |

## Run it

```bash
python ubo_survival_kit.py
```

```python
from ubo_survival_kit import position_size, smoothness_report

print(position_size(20_000, 0.01, 100, 95))   # 40.0 units -> lose $200 if wrong
print(smoothness_report([0.012, 0.009, 0.011, 0.010, -0.002, 0.013])["red_flags"])
```

## The one question

**If I'm completely wrong, am I still here tomorrow?**

---

Educational only. Not investment advice. Simulations are simulations: they show how the math behaves, not what any market will do.
