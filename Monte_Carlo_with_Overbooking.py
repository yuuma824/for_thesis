#Airline_Overbooking_Simulation_(Monte_Carlo)
#チケットを100枚〜120枚まで売ったときの、1万回フライトの平均利益

import numpy as np 
import matplotlib.pyplot as plt

SEATS = 100
TICKET_PRICE = 10000
COMPENSATION = 30000
SHOW_UP_PROB = 0.9
N_SIMULATIONS = 10000

def simulate_profit(n_sold):
    arrivals = np.random.binomial(n=n_sold, p=SHOW_UP_PROB, size=N_SIMULATIONS)
    revenue = n_sold * TICKET_PRICE
    bumped_passengers = np.maximum(0, arrivals - SEATS)
    penalty = bumped_passengers * COMPENSATION
    profits = revenue - penalty
    return np.mean(profits)

sell_range = np.arange(100, 121)
expected_profits = [simulate_profit(n) for n in sell_range]

best_idx = np.argmax(expected_profits)
best_n = sell_range[best_idx]
best_profit = expected_profits[best_idx]

print(f"最適な販売枚数: {best_n} 枚")
print(f"そのときの期待利益: {best_profit:,.0f} 円")

plt.figure(figsize=(8, 5))
plt.plot(sell_range, np.array(expected_profits) / 10000, marker='o', linewidth=2)
plt.axvline(best_n, color='red', linestyle='--', label=f'Optimal: {best_n} tickets')
plt.title('Airline Overbooking Simulation (Monte Carlo)')
plt.xlabel('Number of Tickets Sold')
plt.ylabel('Expected Profit (10,000 JPY)')
plt.grid(True)
plt.legend()
plt.show()
