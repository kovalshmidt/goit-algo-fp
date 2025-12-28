### Task 7: Simulation of Two Dice Rolls Using Monte-Carlo Method

#### Description
This task simulates rolling two six-sided dice a large number of times and calculates the probability of each possible sum (from 2 to 12). The results of the simulation are then compared with the analytic probabilities.

---

#### Execution Results

**Number of rolls: 1,000**

| Sum | Probability (simulation) | Probability (analytic) |
|-----|--------------------------|-----------------------|
| 2   | 3.40%                    | 2.78%                 |
| 3   | 4.60%                    | 5.56%                 |
| 4   | 8.50%                    | 8.33%                 |
| 5   | 9.20%                    | 11.11%                |
| 6   | 14.30%                   | 13.89%                |
| 7   | 19.20%                   | 16.67%                |
| 8   | 14.20%                   | 13.89%                |
| 9   | 13.10%                   | 11.11%                |
| 10  | 6.70%                    | 8.33%                 |
| 11  | 3.80%                    | 5.56%                 |
| 12  | 3.00%                    | 2.78%                 |

**Number of rolls: 1,000,000**

| Sum | Probability (simulation) | Probability (analytic) |
|-----|--------------------------|-----------------------|
| 2   | 2.76%                    | 2.78%                 |
| 3   | 5.54%                    | 5.56%                 |
| 4   | 8.31%                    | 8.33%                 |
| 5   | 11.12%                   | 11.11%                |
| 6   | 13.90%                   | 13.89%                |
| 7   | 16.67%                   | 16.67%                |
| 8   | 13.88%                   | 13.89%                |
| 9   | 11.15%                   | 11.11%                |
| 10  | 8.33%                    | 8.33%                 |
| 11  | 5.57%                    | 5.56%                 |
| 12  | 2.77%                    | 2.78%                 |

---

### Conclusion
### Conclusion
- The Monte-Carlo simulation gives probabilities close to the theoretical ones.
- With fewer rolls (1,000), the results can be quite different because of randomness.
- With more rolls (1,000,000), the results are much closer to the correct probabilities.
- This shows that more trials give more accurate results.

