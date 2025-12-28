import random


num_rolls = 1_000_000
dice_sides = 6

sums = []
for _ in range(num_rolls):
    die1 = random.randint(1, dice_sides)
    die2 = random.randint(1, dice_sides)
    sums.append(die1 + die2)

count_sums = {}
for s in sums:
    if s in count_sums:
        count_sums[s] += 1
    else:
        count_sums[s] = 1

probabilities = {s: count/num_rolls for s, count in sorted(count_sums.items())}

print("Sum\tProbablity (simulation)\tProbablity (analytic)")
analytic_probs = {
    2: 1/36, 3: 2/36, 4: 3/36, 5: 4/36, 6: 5/36,
    7: 6/36, 8: 5/36, 9: 4/36, 10: 3/36, 11: 2/36, 12: 1/36
}

for s in range(2, 13):
    print(f"{s}\t{probabilities[s]*100:.2f}%\t\t\t{analytic_probs[s]*100:.2f}%")
