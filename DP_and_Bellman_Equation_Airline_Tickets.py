#航空券のダイナミックプライシング DPによる最適価格テーブルの作成
#Dynamic_Programming_and_Bellman_Equation

import numpy as np
import matplotlib.pyplot as plt

MAX_SEATS = 10      
TOTAL_STEPS = 30    


PRICES = np.array([1.0, 2.0, 3.0])      #万円
BUY_PROBS = np.array([0.8, 0.45, 0.15]) # 高いほど買われにくい

# 2. DPテーブル（価値関数 V[t, x] と 最適価格政策 policy[t, x]）の初期化
# 行: 残り時間 t (0 ~ TOTAL_STEPS), 列: 残席数 x (0 ~ MAX_SEATS)
# 境界条件 t=0, x=0 はすでに 0.0 で初期化済

V = np.zeros((TOTAL_STEPS + 1, MAX_SEATS + 1))
optimal_price = np.zeros((TOTAL_STEPS + 1, MAX_SEATS + 1))

#後ろ向きに帰納法、300マスの情報取得
for t in range(1, TOTAL_STEPS + 1):
    for x in range(1, MAX_SEATS + 1):
        # 3つの期待総利益を一括計算
        # 売れた場合+売れなかった場合
        expected_values = (BUY_PROBS * (PRICES + V[t - 1, x - 1]) + (1.0 - BUY_PROBS) * V[t - 1, x])
        
        # 最も期待総利益が高くなる選択肢:値
        best_idx = np.argmax(expected_values)
        
        # 最大期待利益と、そのときの最適価格を記録
        V[t, x] = expected_values[best_idx]
        optimal_price[t, x] = PRICES[best_idx]

print(f"販売開始時点（残り{TOTAL_STEPS}期間・残席{MAX_SEATS}席）の最大期待総利益: {V[TOTAL_STEPS, MAX_SEATS]:.2f} 万円")



fig, ax = plt.subplots(figsize=(9, 5))

im = ax.imshow(
    optimal_price[1:, 1:],
    origin="lower",
    aspect="auto",
    cmap="YlOrRd",
    extent=[0.5, MAX_SEATS + 0.5, 0.5, TOTAL_STEPS + 0.5],
)

plt.colorbar(im, ticks=PRICES, label="Optimal Price (10,000 JPY)")

plt.title("Dynamic Pricing Policy via Bellman Equation")
plt.xlabel("Remaining Seats (x)")
plt.ylabel("Remaining Time Steps (t)")

#マスの境目に目盛り
ax.set_xticks(np.arange(0.5, MAX_SEATS + 1, 1), minor=True)
ax.set_yticks(np.arange(0.5, TOTAL_STEPS + 1, 1), minor=True)

#境目に実線、マス中央の線は消す
ax.grid(which="minor", color="gray", linestyle="-", linewidth=0.5, alpha=0.6)
ax.grid(which="major", visible=False)

#主目盛り・副目盛りのヒゲをすべて消す
ax.tick_params(which="both", length=0)

plt.tight_layout()
plt.show()

