
food_items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350}
}


def greedy_algorithm(items, budget):
    sorted_items = sorted(
        items.items(),
        key=lambda x: x[1]['calories'] / x[1]['cost'],
        reverse=True
    )

    chosen = []
    total_cost = 0
    total_calories = 0

    for name, info in sorted_items:
        if total_cost + info['cost'] <= budget:
            chosen.append(name)
            total_cost += info['cost']
            total_calories += info['calories']

    return chosen, total_cost, total_calories


def dynamic_programming(items, budget):
    """
    Використовує DP для знаходження оптимального набору страв,
    що максимізує калорійність при заданому бюджеті.
    """
    names = list(items.keys())
    n = len(names)

    dp = [[0]*(budget+1) for _ in range(n+1)]

    for i in range(1, n+1):
        cost = items[names[i-1]]['cost']
        calories = items[names[i-1]]['calories']
        for w in range(budget+1):
            if cost <= w:
                dp[i][w] = max(dp[i-1][w], dp[i-1][w-cost] + calories)
            else:
                dp[i][w] = dp[i-1][w]

    w = budget
    chosen = []
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i-1][w]:
            chosen.append(names[i-1])
            w -= items[names[i-1]]['cost']

    total_calories = dp[n][budget]
    total_cost = sum(items[name]['cost'] for name in chosen)

    return chosen[::-1], total_cost, total_calories


# Test
budget = 100

greedy_items, greedy_cost, greedy_calories = greedy_algorithm(food_items, budget)
print("Greedy Algorithm:")
print("Chosen items:", greedy_items)
print("Total cost:", greedy_cost)
print("Total calories:", greedy_calories)
print()

dp_items, dp_cost, dp_calories = dynamic_programming(food_items, budget)
print("Dynamic Programming:")
print("Chosen items:", dp_items)
print("Total cost:", dp_cost)
print("Total calories:", dp_calories)
