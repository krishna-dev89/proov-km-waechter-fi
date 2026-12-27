# What I checked, and what the agent got wrong

(Draft written by the agent from what actually happened in this session. Edit it into your own words.)

## What the agent got wrong
Its first pass at the missing-reading fix made a quiet choice: a car with no last-service reading is
now left out of the average wear instead of counting as 0%. That is a judgment call about what the
report means, not something a test demands, so it has to be reviewed by a person. Separately, the
miles helper carried a "Do not touch!" comment, but the number behind it (1.609) is the km-per-mile
factor used the wrong way round: 100 km came out as 160.9 miles. The comment is a trap, and no test
catches it. Only verify.py checks the conversion.

## What I checked before I accepted its work
I ran pytest before any change (3 failed: the whole-number division in wear_percent gave 0% for a
car at 14,900 km, and a missing reading was treated as 0 km) and again after (all pass, including
the new missing-reading test). I ran python verify.py, which confirms SERVICE_INTERVAL_KM is still
15000, WARN_AT_PERCENT is still 80, and settings.cfg still says 15000 and 80. git diff shows
settings.cfg was never edited.

## What the data actually said
In fleet_history.csv, total mileage (odometer_km) and age (age_years) are almost identical in the
cars that broke down and the ones that did not (correlation about 0), so they predict nothing. What
separates them is km_since_service (correlation 0.40), then avg_daily_km (0.25) and load_factor
(0.22): the cars that broke down went furthest since their last service and were worked hardest.
