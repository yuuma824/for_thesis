# Littlewood's_Law_with_Monte_Carlo
# ブッキング・リミットb（早割枠の上限）を 0席〜100席 まで変化させたときの期待利益
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import poisson

rng = np.random.default_rng(seed=42)


TOTAL_SEATS = 100      
P_HIGH = 3.0            # ビジネス運賃（万円）
P_LOW = 1.0             # 早割運賃（万円）
MEAN_DEMAND_HIGH = 40   # ビジネス客の平均需要
MEAN_DEMAND_LOW = 90    # 早割客の平均需要
N_SIMULATIONS = 50000   

# 2. 早割の販売上限の期待利益シミュレーション,引数枠の早割り用の席用意
def simulate_capacity_control(booking_limit):
    
    d_low = rng.poisson(lam=MEAN_DEMAND_LOW, size=N_SIMULATIONS)
    d_high = rng.poisson(lam=MEAN_DEMAND_HIGH, size=N_SIMULATIONS)
    
    #早割客への販売
    sold_low = np.minimum(d_low, booking_limit)
    
    # 残った座席数（ビジネス客が使える席）
    remaining_seats = TOTAL_SEATS - sold_low

    # ビジネス客への販売
    sold_high = np.minimum(d_high, remaining_seats) #右が全席売れた時
    revenue = (sold_low * P_LOW) + (sold_high * P_HIGH)
    return np.mean(revenue), np.std(revenue)# 総売上（万円）


b_range = np.arange(0, TOTAL_SEATS + 1)
results = [simulate_capacity_control(b) for b in b_range]

mean_rev = np.array([r[0] for r in results])
std_rev = np.array([r[1] for r in results])

sim_best_b = b_range[np.argmax(mean_rev)]
sim_max_rev = np.max(mean_rev)

# 4. リトルウッドの法則による理論解の導出
# P(D_high >= y) > P_LOW / P_HIGH  <=>  P(D_high <= y - 1) < 1 - (P_LOW / P_HIGH)
ratio = P_LOW / P_HIGH  # 1/3 ≈ 0.333

# P(D_high >= y) > ratio を満たす最大の y 
protection_level = 0
for y in range(1, TOTAL_SEATS + 1):
    prob_at_least_y = 1.0 - poisson.cdf(y - 1, mu=MEAN_DEMAND_HIGH)
    if prob_at_least_y > ratio:  #cdf F(x)=P(D≦X)
        protection_level = y

theory_best_b = TOTAL_SEATS - protection_level

print(f"【シミュレーション解】最適早割枠 b*: {sim_best_b}席 (保護枠 y*: {TOTAL_SEATS - sim_best_b}席) / 期待売上: {sim_max_rev:.2f}万円")
print(f"【リトルウッド理論解】最適早割枠 b*: {theory_best_b}席 (保護枠 y*: {protection_level}席)")
print(f"（※制限なしで早割を売り切った場合 b=100 の期待売上: {mean_rev[-1]:.2f}万円）")


fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(b_range, mean_rev, color='darkblue', linewidth=2, label='Expected Revenue (Mean)')
plt.fill_between(b_range, mean_rev - std_rev, mean_rev + std_rev, color='lightblue', alpha=0.4, label='Risk Band (±1 SD)')
plt.axvline(sim_best_b, color='crimson', linestyle='--', linewidth=1.5, label=f'Optimal Booking Limit b*: {sim_best_b}')

ax.set_title("Capacity Control: Littlewood's Rule vs Monte Carlo Simulation")
ax.set_xlabel("Booking Limit for Low-Fare Class (b)")
ax.set_ylabel("Expected Revenue (10,000 JPY)")
ax.grid(True, linestyle=':', alpha=0.7)
ax.legend()
fig.tight_layout()

plt.show()