# Closures in Bangladesh's fish and shrimp value chains during Covid-19

A chart of one finding from

> Kabir, R.I., M.N. Bin Khaled, S. Narayanan, and S. Rashid. 2023. "Shocks and the determinants
> of resilience: Fish and shrimp value chains in Bangladesh after Covid-19." *Applied Economic
> Perspectives and Policy* 45(4): 1835–1862. <https://doi.org/10.1002/aepp.13356>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/closures_by_segment_dark.png">
  <img src="figures/closures_by_segment_light.png" alt="Dumbbell chart: in every segment of the fish and shrimp value chains, the share of surveyed actors that had closed was higher in Round 2 (June–July 2021) than in Round 1 (March–April 2021); shrimp exporters rose from 33% to 47% and processors from 29% to 42%." width="760">
</picture>

## What it shows

The study surveyed 1,751 fish and shrimp value chain actors by phone, twice: in March–April 2021
and again in June–July 2021, a year after Covid-19 reached Bangladesh. Between the two rounds,
the share of respondents who had closed rose in **every one of the nine segments**. The steepest
increases were in the parts of the chains tied to imported inputs and export markets:
- shrimp exporters, from 33% to 47%;
- shrimp processors, from 29% to 42%;
- shrimp hatcheries, from 14% to 33%;
- fish hatcheries, from 7% to 24%.

Farmers and traders were hit less. The paper also finds that 13% of all respondents were open in
Round 1 but closed by Round 2, and about half of those who closed between the rounds named Covid-19
as a reason.

## Data

[`data/table1_outcomes.csv`](data/table1_outcomes.csv) holds all of Table 1 of the article (p. 9),
for both survey rounds and all nine segments. It was transcribed from the published table and
checked value by value. The chart uses only the closure column. The table's columns are:

| Column | Meaning |
|---|---|
| `n` | respondents in the segment in that round |
| `closure_pct` | closed at the time of the survey |
| `no_reopening_planned_pct` | closed and not planning to reopen |
| `profits_decreased_pct` | profits fell: 2020 vs 2019 (Round 1); first half of 2021 vs first half of 2020 (Round 2) |
| `lower_household_income_pct` | household income fell, same comparisons as profits |
| `food_insecurity_pct` | moderate to severe food insecurity (FIES): last 12 months (Round 1), last 30 days (Round 2) |

**Points to keep in mind**
- **Smaller Round 2:** fewer people could be reached in Round 2, and those who dropped out
  differed from those who stayed (Tables 3–4 of the article).
- **Small groups:** some groups are small. For example, Round 2 has 14 shrimp traders and
  12 processors, so one respondent moves those shares by several points. The chart marks groups
  under 30.
- **Not nationally representative:** the surveys sampled each segment separately rather than
  following whole value chains.
- **Food insecurity:** firm respondents were usually salaried employees, so the food insecurity
  figures mainly describe farming and trading households.

## Reproduce

Requires [uv](https://docs.astral.sh/uv/).

```bash
uv sync --frozen
uv run python make_figure.py     # writes figures/closures_by_segment_{light,dark}.png
```

The chart uses the [Public Sans](https://github.com/uswds/public-sans) font (bundled in `fonts/`)
and the colours of [razinkabir.com](https://razinkabir.com) in its light and dark themes.

## License

- **Code:** [MIT](LICENSE).
- **Font:** Public Sans is under the [SIL Open Font License](fonts/OFL.txt).
- **Numbers:** they come from the published article. Please cite it when you use them.
- **The chart itself:** it's a new chart drawn from those published values, not a copy of a
  figure from the article.
