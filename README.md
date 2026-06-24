# Simulated Annealing — 0/1 Knapsack

A simple Python implementation of the Simulated Annealing algorithm for the 0/1 Knapsack problem.

## Problem

Given a set of items, each with a value and a weight, select items to maximize total value without exceeding the knapsack capacity (150). Each item is either taken (1) or not taken (0).

Data set: `s32913` 26 items, capacity 150.

## How it works

- **Solution: a binary list where `1` = item taken, `0` = not taken.
- **Objective: sum of the values of selected items.
- **Start: a random feasible solution (total weight within capacity).
- **Neighbor: flip one random bit.
- **Acceptance: better neighbors are always accepted; worse ones are accepted with probability `e^(-Δ / T)`, which helps escape local optima.
- **Cooling: temperature decreases each iteration (`T = T * alpha`).
- **Stop: when the best solution does not improve for `K` iterations.

## Parameters

| Parameter   | Value |
|-------------|-------|
| temperature | 100   |
| alpha       | 0.99  |
| K           | 1000  |

## Run

```
python main.py
```

Output: the selected item indices, total value, total weight, and number of iterations.
