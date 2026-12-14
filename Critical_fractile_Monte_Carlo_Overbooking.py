#Airline Overbooking Simulation Risk Visualization
#航空機オーバーブッキングの(シミュレーション vs 理論解) ,リスク可視化

import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import binom

rng = np.random.default_rng(seed=42)

SEATS = 100
TICKET_PRICE = 10000
COMPENSATION = 30000
SHOW_UP_PROB = 0.9
N_SIMULATIONS = 50000  


def simulate_flight(n_sold):
    arrivals = rng.binomial(n=n_sold, p=SHOW_UP_PROB, size=N_SIMULATIONS)
    surplus = np.maximum(0, arrivals - SEATS)
    profits = (n_sold * TICKET_PRICE) - (surplus * COMPENSATION)
    return np.mean(profits), np.std(profits)


tickets_range = np.arange(100, 121)
results = [simulate_flight(n) for n in tickets_range]

#平均の配列と標準偏差の配列に分離
mean_profits = np.array([r[0] for r in results]) / 10000
std_profits = np.array([r[1] for r in results]) / 10000


best_idx = np.argmax(mean_profits)
sim_best_n = tickets_range[best_idx]
sim_max_profit = mean_profits[best_idx]

#臨界分位点
cu = TICKET_PRICE
co = COMPENSATION - TICKET_PRICE
critical_fractile = co / (cu + co)  #c>2/3の間では+!しても利益出る

# n_sold を増やしていき、P(到着数 <= 99) が critical_fractile を下回る直前を探す
#そりゃX増やせばP(X<99)は小さくなる
theory_best_n = 100
for n in tickets_range:
    prob_no_bump = binom.cdf(SEATS - 1, n=n, p=SHOW_UP_PROB)
    if prob_no_bump >= critical_fractile:
        theory_best_n = n


print(f"【シミュレーション解】最適販売枚数: {sim_best_n}枚 / 期待利益: {sim_max_profit:.2f}万円")
print(f"【理論解（解析解）】  最適販売枚数: {theory_best_n}枚")


plt.figure(figsize=(9, 5))

# 平均利益の折れ線
plt.plot(tickets_range, mean_profits, marker='o', color='navy', linewidth=2, label='Expected Profit (Mean)')

# ±1σ のリスク帯を塗りつぶし
plt.fill_between(
    tickets_range,
    mean_profits - std_profits,
    mean_profits + std_profits,
    color='skyblue',
    alpha=0.35,
    label='Risk Band (±1 SD)'
)

# 最適解の縦線
plt.axvline(sim_best_n, color='crimson', linestyle='--', linewidth=1.5, label=f'Optimal (Sim & Theory): {sim_best_n}')

plt.title("Airline Overbooking: Monte Carlo vs Theoretical Optimum & Risk")
plt.xlabel("Number of Tickets Sold")
plt.ylabel("Profit (10,000 JPY)")
plt.grid(True, linestyle=':', alpha=0.7)
plt.legend()
plt.tight_layout()
plt.show()