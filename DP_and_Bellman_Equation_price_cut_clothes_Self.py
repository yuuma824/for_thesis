# 冬物コートのシーズン終盤値下げ問題
# DP_and_Bellman_Equation_price_cut_clothes_self

import numpy as np
import matplotlib.pyplot as plt

MAX_ITEMS = 15     
TOTAL_STEPS = 20

PRICES = np.array([5.0, 4.0, 3.0, 2.0]) #万円
BUY_PROBS =  np.array([0.20, 0.35, 0.55, 0.80]) #1週間あたりの販売確率

#Vは残り時間t,残り在庫xの状態から販売終了t=0またはx=0までに得られる、最大の期待収益
V = np.zeros((TOTAL_STEPS + 1, MAX_ITEMS + 1))
optimal_price = np.zeros((TOTAL_STEPS + 1, MAX_ITEMS + 1))

# 売れ残り処分ペナルティ:1着あたり 0.5 万円の倉庫処分コスト
V[0,:] = [-0.5 * i for i in range(MAX_ITEMS + 1)]
# j = np.arange(V.shape[1])  
# V[0, j] = -0.5 * j

for t in range(1, TOTAL_STEPS + 1):
    for x in range(1, MAX_ITEMS+ 1):

        expected_values =  (BUY_PROBS * (PRICES + V[t - 1, x - 1]) + (1.0 - BUY_PROBS) * V[t - 1, x])

        best_idx = np.argmax(expected_values)

        V[t,x] = expected_values[best_idx]
        optimal_price[t,x] = PRICES[best_idx]



fig, ax = plt.subplots(figsize=(9, 5))

im = ax.imshow(
    optimal_price[1:, 1:],
    origin="lower",
    aspect="auto",
    cmap="YlOrRd",
    vmin=PRICES.min(),
    vmax=PRICES.max(),
    extent=[0.5, MAX_ITEMS + 0.5, 0.5, TOTAL_STEPS + 0.5],
)

plt.colorbar(im, ticks=PRICES, label="Optimal Price (10,000 JPY)")

plt.title("The Issue of Price Cuts via Bellman Equation")
plt.xlabel("Remaining Stocks (x)")
plt.ylabel("Remaining weeks (t)")


ax.set_xticks(np.arange(1, MAX_ITEMS + 1, 1))
ax.set_yticks(np.arange(1, TOTAL_STEPS + 1, 1))

ax.set_xticks(np.arange(0.5, MAX_ITEMS + 1, 1), minor=True)
ax.set_yticks(np.arange(0.5, TOTAL_STEPS + 1, 1), minor=True)

#境目に実線、マス中央の線は消す
ax.grid(which="minor", color="gray", linestyle="-", linewidth=0.5, alpha=0.6)
ax.grid(which="major", visible=False)

#主目盛り・副目盛りのヒゲをすべて消す
ax.tick_params(which="both", length=0)

plt.tight_layout()
plt.show()






