#Live_Merch_Inventory_Optimization_self
#ライブにおけるグッズの最適な仕入れ枚数

import numpy as np 
import matplotlib.pyplot as plt#最適な仕入れ枚数

ATTENDEES = 200 #ファン200人
BUY_PROB = 0.6 #6割買う
SELL_PRICE = 4000 #4000円
UNIT_COST = 1500 #仕入れ値
DISPOSAL_COST = 500 #処分コスト
N_SIMULATIONS = 10000 #シミュ回数

def simulate_profit(n_stock):
    num_buyers = np.random.binomial(ATTENDEES, p = BUY_PROB, size = N_SIMULATIONS)
    num_sold = np.minimum(n_stock, num_buyers)
    profit = SELL_PRICE * num_sold
    loss = DISPOSAL_COST * np.maximum(0, n_stock - num_sold)
    Unit_real_cost = UNIT_COST * n_stock
    real_profit  = profit - loss -  Unit_real_cost
    return np.mean(real_profit)

num_unit = np.arange(100,141)#仕入れ枚数
expected_profit = [simulate_profit(n) for n in num_unit]#見込める利益

best_num_unit_num = np.argmax(expected_profit) #最大expected_profitの番号
best_expected_profit = expected_profit[best_num_unit_num]#その時のexpected_profit(y)
best_num_unit = num_unit[best_num_unit_num]#その時のx

print(f"最適な仕入れ枚数:{best_num_unit}枚")
print(f"そのときの期待利益:{best_expected_profit:,.0f}円")

plt.figure(figsize = (8,5))
plt.plot(num_unit, np.array(expected_profit)/10000, marker = 'o', linewidth = 2)
plt.axvline(x = best_num_unit, color = 'red', linestyle = '--', linewidth = 1.5, label = f'Optimal:{best_num_unit}')
plt.xlabel("Number of Units Purchased")
plt.ylabel("Expected Benefits(10000JPY)")
plt.title("Optimal Purchasing Simulation")
plt.grid()
plt.legend()
plt.show()

