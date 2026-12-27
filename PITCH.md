# Wrench Before Wreck

**The 80% rule tells you which cars are due. This tells you which to fix first.**

## Who it is for
Fleet and maintenance managers at rental, car-sharing, delivery and leasing companies who already
have a "service every X km" rule and more flagged cars than garage slots in a week.

## What it is worth to them
- **A fix-first order instead of a flat list.** In the demo fleet the rule flags 32 of 120 cars.
  Of the 10 the risk score ranks highest, 8 really broke down. Of the 10 it ranks lowest, 2 did.
  With limited garage capacity, that is the difference between the right cars and random ones.
- **A short watch list below the line.** 5 cars the rule has not flagged yet but whose risk is 70
  or more; 2 of them broke down. A small extra effort, a measurable extra catch.
- **Less breakdown cost per garage hour.** Unplanned downtime is the expensive event. Ordering
  the work by risk puts the scarce hours where breakdowns actually happen.

## What makes it credible
- It uses the real KM-Wächter rule (15,000 km interval, 80% threshold, untouched) and the real
  analysis code. Nothing on the page is typed in; every number is computed on load.
- It follows the data, not the assumption: total mileage and age do not separate cars that broke
  down from those that did not (correlation about 0). Distance since service (0.40), daily
  distance (0.25) and load factor (0.22) do.
- The "Reveal what really happened" button shows the outcome only after the ranking, so the
  audience can judge the ranking before knowing the answer.

## Honest limits
- The fleet is fictional and has 120 cars. The risk score is fitted and evaluated on the same
  data, so the numbers above are optimistic. A real rollout needs a held-out test on new cars.
- The rule alone catches 17 of 26 breakdowns; at equal alert counts the score is not better at
  catching them. Its value is **ordering**, not replacing the rule.
- The 80% rule stays the safety net. The score is a priority queue on top of it.

## Run it
```
python wrench_server.py      # then open http://localhost:8000
```
Needs Python with pandas. No other dependencies.
