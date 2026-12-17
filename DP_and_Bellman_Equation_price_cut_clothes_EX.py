# 冬物コートのシーズン終盤値下げ問題
# DP_and_Bellman_Equation_price_cut_clothes_EX

import numpy as np
import matplotlib.pyplot as plt

MAX_ITEMS = 15
TOTAL_STEPS = 20

PRICES = np.array([5.0, 4.0, 3.0, 2.0])        # 万円
BUY_PROBS = np.array([0.20, 0.35, 0.55, 0.80]) # 1週間あたりの販売確率

# 処分コストを引数にしてDPを解く関数
def solve_dp(disposal_cost):
    V = np.zeros((TOTAL_STEPS + 1, MAX_ITEMS + 1))
    optimal_price = np.zeros((TOTAL_STEPS + 1, MAX_ITEMS + 1))
    
    j = np.arange(MAX_ITEMS + 1)
    V[0, j] = -disposal_cost * j
    
    for t in range(1, TOTAL_STEPS + 1):
        for x in range(1, MAX_ITEMS + 1):  
            expected_values = (BUY_PROBS * (PRICES + V[t - 1, x - 1]) + (1.0 - BUY_PROBS) * V[t - 1, x])

            best_idx = np.argmax(expected_values)
            
            V[t, x] = expected_values[best_idx]
            optimal_price[t, x] = PRICES[best_idx]
            
    return V, optimal_price

V_no_cost, policy_no_cost = solve_dp(disposal_cost=0.0)
V_with_cost, policy_with_cost = solve_dp(disposal_cost=0.5)

print(f"【処分コストなし】最大期待利益 (t=20, x=15): {V_no_cost[TOTAL_STEPS, MAX_ITEMS]:.2f} 万円")
print(f"【処分コストあり】最大期待利益 (t=20, x=15): {V_with_cost[TOTAL_STEPS, MAX_ITEMS]:.2f} 万円")

# 2つのグラフを左右（1行2列）に並べて描画
fig, axes = plt.subplots(1, 2, figsize=(15, 6), sharey=True)

titles = ["No Disposal Cost (V[0, x] = 0)", "With Disposal Cost (V[0, x] = -0.5x)"]
policies = [policy_no_cost, policy_with_cost]

for ax, title, policy in zip(axes, titles, policies):
    im = ax.imshow(
        policy[1:, 1:],
        origin="lower",
        aspect="auto",
        cmap="YlOrRd",
        vmin=PRICES.min(),
        vmax=PRICES.max(),
        extent=[0.5, MAX_ITEMS + 0.5, 0.5, TOTAL_STEPS + 0.5],
    )
    ax.set_title(title)
    ax.set_xlabel("Remaining Stocks (x)")
    
    # 目盛りとマス目の境界線（あなたが作った綺麗なスタイルをそのまま適用！）
    ax.set_xticks(np.arange(1, MAX_ITEMS + 1, 1))
    ax.set_yticks(np.arange(1, TOTAL_STEPS + 1, 1))

    ax.set_xticks(np.arange(0.5, MAX_ITEMS + 1, 1), minor=True)
    ax.set_yticks(np.arange(0.5, TOTAL_STEPS + 1, 1), minor=True)

    
    ax.grid(which="minor", color="gray", linestyle="-", linewidth=0.5, alpha=0.6)
    ax.grid(which="major", visible=False)
    ax.tick_params(which="both", length=0)

axes[0].set_ylabel("Remaining weeks (t)")

# 共通のカラーバーを右側に配置
cbar = fig.colorbar(im, ax=axes.ravel().tolist(), ticks=PRICES, pad=0.02)
cbar.set_label("Optimal Price (10,000 JPY)")

plt.show()