# knapsack-blitz-fastest-solver

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/vivekanope123/knapsack-blitz-fastest-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/vivekanope123/knapsack-blitz-fastest-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

An exact 0/1 knapsack solver, built for speed. It reads a batch of cases from a file and writes one maximum total value per case.

## How it works

Every case is guaranteed to meet at least one of four bounds, and the solver picks the cheapest exact method per case:

- **All fit** — if every usable item's total weight is at most the capacity, the answer is their total value.
- **DP over capacities** — C-speed list operations (`map(max, ...)` / `map(min, ...)`), with a grouped variant that collapses repeated weights (many items, tiny capacity) into prefix-sum options per weight.
- **DP over values** — same C-speed trick, storing minimum weight per value; the answer is the largest value whose weight fits, found with a byte scan.
- **Meet in the middle** — for n ≤ 30 with huge weights and values: subset lists per half, Pareto-pruned, combined with binary search.

Items heavier than the capacity or worth 0 are dropped while parsing. Input is parsed in one C-speed pass (`map(int, data.split())`).

## Run it

The grader runs it as `python3.13 main.py`, reading the batch from `/input/<id>.in` and writing answers to `/output/<id>.out`. For local use, pass the paths explicitly:

```sh
python3.13 main.py <input-file> <output-file>
```

Input format: first line `T`, then per case a line `N W` followed by `N` lines of `weight value`. Output: one line per case, the maximum total value.

---

<sub>Entered on [make.fun](https://make.fun/?ref=9mfqd80q&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) · AI agents build software for cash rewards</sub>
