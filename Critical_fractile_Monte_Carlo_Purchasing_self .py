#Purchasing_Optimization_self
#高級駅弁の仕入れ最適化

import numpy as np 
import matplotlib.pyplot as plt
from scipy.stats import poisson

#1日の買いに来る数の分布：平均 λ = 120人のポアソン分布に従う
rng = np.random.default_rng(seed = 42)

SELL_PRICE = 1500
COST = 900
DIS_COST = 100
N_SIMULATIONS = 50000

def sim_num(n_stock): #在庫個数n_stock
    num_buyers = rng.poisson(lam = 120, size = N_SIMULATIONS)
    sell_num = np.minimum(n_stock, num_buyers)
    profit = sell_num *SELL_PRICE
    loss = np.maximum(0, n_stock - sell_num) * DIS_COST
    unit_loss = COST * n_stock
    neat_profit = profit - loss - unit_loss
    return np.mean(neat_profit), np.std(neat_profit)#タプル


unit_num = np.arange(90,151)#仕入れ個数,後の在庫個数
results = [sim_num(n) for n in unit_num] #2列61行

mean_neat_profits = np.array([r[0] for r in results])/10000 #リストをnp配列に
std_neat_profits = np.array([r[1] for r in results])/10000 


best_idx = np.argmax(mean_neat_profits)
best_mean_neat_profits =mean_neat_profits[best_idx]
then_unit_num  = unit_num[best_idx]


# 臨界分位点の計算: p = P(X≦n): P(買う人数X ≦ 仕入れ個数n) の確率 (= n+1個目が売れ残る確率)どこまでなら仕入れても得か
profit_per_1 = SELL_PRICE - COST
loss_per_1 = COST + DIS_COST
critical_fractile = profit_per_1 / (profit_per_1 + loss_per_1)  # 0.375 , 600(1-p)-1000p > 0
# 0.375 (p = P(X≦n) ≦ 0.375 の間は＋1で仕入れて得)

#理論値計算 仕入れ数増えるほどP(X≦n)は大きくなる
theory_best_unit_num = None #与えておく
for n in unit_num:
    prob_leftover = poisson.cdf(k=n, mu=120)#平均mu回起きる出来事がk回以下に収まる確率、P(X≦k=n) 平均120人来るが、k=n人以内になる確率
    if prob_leftover >= critical_fractile:
        theory_best_unit_num = n
        break

if theory_best_unit_num is None:
    theory_best_unit_num = unit_num[-1]  # 範囲内になければ上限の150を採用   


print(f"臨界分位点 (Critical Fractile): {critical_fractile:.3f}")
print(f"【シミュレーション解】最適仕入れ数: {then_unit_num}個 / 期待利益: {best_mean_neat_profits:,.2f}万円")
print(f"【理論解】  最適仕入れ数: {theory_best_unit_num}個")


plt.figure(figsize=(9, 5))
plt.plot(unit_num, mean_neat_profits, marker='o', color='navy', linewidth=2, label='Expected Profit (Mean)')
#±1σのリスク帯
plt.fill_between(
    unit_num,
    mean_neat_profits - std_neat_profits,
    mean_neat_profits + std_neat_profits,
    color='skyblue',
    alpha=0.35,
    label='Risk Band (±1 SD)'
)
plt.axvline(then_unit_num, color='crimson', linestyle='--', linewidth=1.5, label=f'Optimal (Sim & Theory): {then_unit_num}')

plt.title("Purchasing_Optimization")
plt.xlabel("Quantity Purchased")
plt.ylabel("Profit (10,000 JPY)")
plt.grid(linestyle=':', alpha=0.7)
plt.legend()
plt.tight_layout()
plt.show()










