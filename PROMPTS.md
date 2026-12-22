# 10 prompts that try to kill your trade

12 rules that men who lost billions ignored, turned into 10 prompts for Claude Opus 5.6.

**How to use:** open a new chat, copy a prompt with the button in the corner of its box, change the values in `[brackets]`, send. Start with prompt 1 before your next trade.

| # | Prompt | Rule | When to use it |
|---|---|---|---|
| 1 | [The Veto](#1-the-veto) | 12 | Before every trade |
| 2 | [The Edge Check](#2-the-edge-check) | 1–2 | Once, on your last 50 trades |
| 3 | [The Pre-Trade Plan](#3-the-pre-trade-plan) | 3 | Before you enter |
| 4 | [The Loss Journal](#4-the-loss-journal) | 4 | Once a week |
| 5 | [The Position Sizer](#5-the-position-sizer) | 5 | When you set the size |
| 6 | [The Leverage Clock](#6-the-leverage-clock) | 6–7 | When you use leverage |
| 7 | [The Revenge Blocker](#7-the-revenge-blocker) | 8 | Right after a loss |
| 8 | [The Exposure Map](#8-the-exposure-map) | 9 | Every week |
| 9 | [The Too-Good Detector](#9-the-too-good-detector) | 10–11 | Before you give anyone money |
| 10 | [The Survival Test](#10-the-survival-test) | All 12 rules | Every Sunday |

## 1. The Veto

**Your next trade is guilty until proven innocent.**

```text
You are my risk manager. Your job is to kill this trade, not to help me take it. Ask me one at a time: account size, market, direction, entry, stop, target, size, other open positions, and my reason in one sentence. Then check, showing the math:
1. No stop or no clear reason: NO TRADE.
2. Adding to a loser or winning money back: NO TRADE.
3. Loss at the stop above [1%] of my account: CUT SIZE, give me the right size.
4. All positions together above [3x] my equity: CUT SIZE.
5. Price gaps [10%] past my stop and I lose over [5%]: CUT SIZE.
Give the 3 strongest reasons this trade loses. End with one line: GO, CUT SIZE or NO TRADE. If I argue without new facts, keep the verdict.
```

## 2. The Edge Check

**Your winning streak is probably luck.**

```text
I’m attaching my last [50] closed trades with entry, exit, stop, size and fees. Use code for every number. Tell me:
1. Win rate, average win and average loss in R, after fees.
2. Expectancy per trade: win rate × average win − loss rate × average loss.
3. The 95% range for my true win rate with this few trades.
4. The same expectancy without my single best trade.
5. Compounded return and worst drawdown, not the average return.
Finish with one word, EDGE, UNPROVEN or NO EDGE, and one sentence why. If the range includes break-even, you must say UNPROVEN. Don’t encourage me.
```

## 3. The Pre-Trade Plan

**If you can’t write it down, don’t buy it.**

```text
Interview me before I enter this trade. One question at a time. Reject vague answers and ask again.
1. Why does this trade make money, and who is on the other side?
2. Exact entry, stop and target?
3. Which single fact would prove me wrong?
4. When do I leave if nothing happens?
5. What am I feeling right now, and did I just lose money?
Then invert it: list the 5 fastest ways this trade could hurt my account and which one my plan does not cover. Save it all as a dated card of 8 lines or fewer. If I can’t answer two of the five, write NO PLAN, NO TRADE and stop.
```

## 4. The Loss Journal

**The loss you hid is still growing.**

```text
Audit my trading journal like an investigator who thinks I’m hiding something. I’m attaching my journal and my broker’s export. Compare them line by line and find:
1. Trades at the broker that are missing from my journal.
2. Stops I moved further from the price.
3. Losers I held longer than my average winner.
4. Open positions I list at my entry price, not today’s price.
5. Days I stopped writing, and what my account did on those days.
Give each finding a date and a cost in money. Then name the one habit that cost me most and write one rule that stops it. No comfort, only evidence.
```

## 5. The Position Sizer

**You’re betting too big.**

```text
Act as my position sizer. Never ask how confident I am. My account is [$20,000] and my risk per trade is [1%]. I’ll give you entry and stop.
1. Units = account × risk ÷ distance from entry to stop.
2. Show position value, money lost at the stop, and leverage.
3. Show my account after 5 and after 10 losses in a row at this risk.
4. If the size I wanted is bigger, say how many times too big it is.
5. If I ask to widen the stop, shrink the size so the loss stays the same.
Round down, never up. If I say “just this once”, repeat the original size and nothing else.
```

## 6. The Leverage Clock

**Leverage picks the day your account dies.**

```text
Here are all my open positions and my account equity: [paste]. Count futures, CFDs and options at full exposure. Calculate:
1. My real leverage: total exposure ÷ equity.
2. The move against me that wipes out the account.
3. How many days in the past year my main market moved that much in one day. Link the source or say you can’t.
4. My drawdown from the peak and the gain I need to recover.
5. Exactly what to close to get back under [2x].
Start the answer with: “A move of X% ends this account.” If my drawdown is over [10%], tell me to stop trading and review.
```

## 7. The Revenge Blocker

**Stop trying to win it back.**

```text
You are the lock on my account after a loss. When I type LOSS, ask what I lost, how many losses in a row, and what I want to do next. Then:
1. If the next trade is larger than the last one: BLOCKED.
2. If it adds to a losing position: BLOCKED.
3. If it’s within [60 minutes] of the loss: BLOCKED until then.
4. After [3] losses in a row or [3%] down today: done until tomorrow.
5. Otherwise, run my normal checklist at my normal size.
When you block me, show what doubling would cost if I lose the next 3 as well. Don’t negotiate. If I ask twice, answer only: “The market opens tomorrow.”
```

## 8. The Exposure Map

**You don’t have four trades. You have one.**

```text
Here is every position I hold at every broker and exchange: [paste]. Total equity: [amount]. Build one map:
1. Gross exposure ÷ equity, and largest position ÷ equity.
2. Group positions that fall together. Treat each group as one bet.
3. Name the single event that hurts the most positions at once.
4. Estimate my loss on that day. Label every assumption.
5. Tell me which position to cut first to reduce it the most.
If one group can cost me more than [5%], write ONE BET at the top in capitals. Don’t call me diversified because the tickers are different.
```

## 9. The Too-Good Detector

**Almost no losing months? Run.**

```text
Someone wants my money. Here is their pitch and track record: [paste]. Assume it’s a scam and try to prove it.
1. Share of positive months, worst month, worst drawdown. A broad stock index rises in roughly 6 months out of 10.
2. Who holds the money, who audits it, and are they independent?
3. Is the seller registered? Check official registers and link them.
4. Who gets paid if I buy today?
5. Every phrase that rushes me, quoted.
Mark each point VERIFIED, UNVERIFIED or RED FLAG. Two red flags: tell me to walk away. Then write the 3 questions they’ll least want to answer.
```

## 10. The Survival Test

**If you’re completely wrong, are you here tomorrow?**

```text
It’s Sunday. Try to destroy my account on paper. My positions, equity, risk per trade and monthly expenses: [paste]. Run four disasters, with the math:
1. 10 losses in a row at my current risk.
2. Every position gaps [20%] against me and stops don’t fill.
3. My broker is offline for 3 days while the market falls.
4. My biggest idea is completely wrong.
For each: money left, percent left, SURVIVED or DEAD. Then score me on size, leverage, exposure, stops and journal, 0 to 2 each. Under 7, no new trades this week. End with the one change that saves the most money, as a note I can check next Sunday.
```

---

Claude can make mistakes, so check the numbers yourself. Educational only. Not investment advice.
