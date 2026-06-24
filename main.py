import random
import math

# my assigned data set (s32913)
# each item has a value and a weight, knapsack capacity is 150
# goal: maximize total value without exceeding the capacity
values = [5, 15, 12, 14, 2, 7, 1, 9, 7, 20, 20, 7, 1, 11, 13, 16, 11, 1, 13, 13, 12, 18, 18, 19, 9, 19]
weights = [2, 12, 8, 5, 15, 14, 9, 19, 18, 20, 17, 13, 14, 3, 20, 3, 1, 4, 3, 19, 12, 19, 5, 9, 14, 12]
capacity = 150
n = len(values)


# objective function: sum of values of selected items
# a solution is a binary list, 1 = item taken, 0 = not taken
def total_value(solution):
    total = 0
    for i in range(n):
        if solution[i] == 1:
            total += values[i]
    return total


# helper: total weight of selected items, used to check feasibility
def total_weight(solution):
    total = 0
    for i in range(n):
        if solution[i] == 1:
            total += weights[i]
    return total


# starting solution: random binary list
# keep generating until it fits the capacity, so we always start feasible
def random_solution():
    while True:
        solution = []
        for i in range(n):
            solution.append(random.randint(0, 1))
        if total_weight(solution) <= capacity:
            return solution


# neighborhood relation: flip one random bit
# neighbor differs from current solution by exactly one item
def get_neighbor(solution):
    neighbor = solution[:]
    i = random.randint(0, n - 1)
    neighbor[i] = 1 - neighbor[i]
    return neighbor


def simulated_annealing(temperature, alpha, K):
    current = random_solution()
    best = current[:]
    no_improvement = 0
    iterations = 0

    # stop condition: no improvement of the best solution for K iterations
    while no_improvement < K:
        iterations += 1
        candidate = get_neighbor(current)

        # infeasible neighbors (over capacity) are rejected immediately
        if total_weight(candidate) > capacity:
            no_improvement += 1
            continue

        f_curr = total_value(current)
        f_cand = total_value(candidate)

        if f_cand > f_curr:
            # better candidate is always accepted
            current = candidate
        else:
            # this helps the algorithm escape local optima
            p = math.e ** (-abs(f_curr - f_cand) / temperature)
            if random.random() < p:
                current = candidate

        # keep track of the best solution found so far
        if total_value(current) > total_value(best):
            best = current[:]
            no_improvement = 0
        else:
            no_improvement += 1

        # cooling: temp decreases each iteration
        # high temp = more exploration, low temp = behaves like hill climbing
        temperature = temperature * alpha
        if temperature < 0.0001:
            temperature = 0.0001

    return best, iterations


best, iterations = simulated_annealing(temperature=100, alpha=0.99, K=1000)

selected = []
for i in range(n):
    if best[i] == 1:
        selected.append(i)

print("Selected items:", selected)
print("Total value:", total_value(best))
print("Total weight:", total_weight(best))
print("Iterations:", iterations)


