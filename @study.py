import numpy as np
import matplotlib.pyplot as plt


n,p,size,key,default= 0
sell_range = np.arange(100, 120) #100~120
TOTAL_STEPS,MAX_SEATS,optimal_price,simulate_profit,tickets_range,mean_profits,std_profits=0
def simulate_profit(x):
    return x**2
fig, ax = plt.subplots(figsize=(9, 5))




D = {}#辞書
A = []#配列

np.random.binomial(n,p,size)
#(確率 p で成功する実験を n 回やったとき、何回成功するか)をランダムに決めて返す関数,size指定で配列


np.mean()#平均
A.append(3)#3を配列に追加


#辞書
profit_map = {100: 500000, 101: 504000, 102: 507000}
profit_map.get(100)#で値得る 500000
101 in profit_map #True

profit_map = {
    100: 500000,
    101: 504000,
    102: 507000,
}
print(profit_map[101])  # 504000 が取り出せる



expected_profits = []
for n in sell_range:
    expected_profits.append(simulate_profit(n))
#上下等しい
expected_profits = [simulate_profit(n) for n in sell_range]


labels = []
for n in sell_range:
    if n > 100:
        labels.append("過剰")
    else:
        labels.append("適正")
#上下等しい
labels = ["過剰" if n > 100 else "適正" for n in sell_range]


profit_map = {}
for n in sell_range:
    profit_map[n] = simulate_profit(n)
#上下等しい
profit_map = {n: simulate_profit(n) for n in sell_range}


my_list = [100, 101, 100, 102, 101]
step1 = set(my_list)   # 集合に変換 → 重複が消える: {100, 101, 102}
step2 = list(step1)    # リストに戻す → [100, 101, 102]
#　. del profit_map[100] で、キー 100 のペアだけ取り除けます。
step2 = list(set(my_list))# → [100, 101, 102]


#辞書について
D.get(key, default) #は、キーが存在すればその値を、存在しなければ第2引数で指定したデフォルト値（今回は 0）を返します。


#argmax
expected_profits = [500, 520, 545, 530, 510]
best_idx = np.argmax(expected_profits)  # 2（最大値 545 は 0, 1, 2 の2番目）
best_n = sell_range[best_idx]   



x = np.linspace(0, 10, 100)
y = np.sin(x)
plt.plot(x, y, label='sin(x)')

# 1. 垂直線（x = 5 の位置に赤い破線）
plt.axvline(x=5, color='red', linestyle='--', linewidth=1.5, label='x = 5')
# 2. 水平線（y = 0 の位置に黒い実線）
plt.axhline(y=0, color='black', linewidth=1)

# 3. 垂直の帯（x = 2 〜 4 の範囲を薄い緑で塗りつぶし）
plt.axvspan(xmin=2, xmax=4, color='green', alpha=0.2, label='注目区間')
# 4. 水平の帯（y = 0.5 〜 1.0 の範囲を薄いオレンジで塗りつぶし）
plt.axhspan(ymin=0.5, ymax=1.0, color='orange', alpha=0.2)
plt.legend()
plt.show()


"""
書き方	出力結果
{max_ex_profit}	1045230.75
{max_ex_profit:,.0f}	1,045,231
{max_ex_profit:,.2f}	1,045,230.75

• :. ここから後ろが「見た目のルール（書式指定）」だという合図。
• ,. 3桁ごとにカンマ（,）を入れる指定。
• .0. 小数点以下の桁数を 0 桁にする指定（四捨五入されて整数っぽく見える）。
• f. 小数（浮動小数点数、float）として整形する指定。"""


#ここまで12.12
#タプル
mean_val, std_val = (900000.0, 29800.0)
print(mean_val)  # 900000.0
print(std_val)   # 29800.0


# 二項分布：試行回数 n=10、成功確率 p=0.5 で 1000個サンプル生成
b_samples = np.random.binomial(n=10, p=0.5, size=1000)
# ポアソン分布：平均発生回数 lam=3.0 で 1000個サンプル生成
p_samples = np.random.poisson(lam=3.0, size=1000)


# ±1σ のリスク帯を塗りつぶし
plt.fill_between(
    tickets_range,
    mean_profits - std_profits,
    mean_profits + std_profits,
    color='skyblue',
    alpha=0.35,
    label='Risk Band (±1 SD)'
)

#ここまで12.13

im = ax.imshow(
    optimal_price[1:, 1:],
    origin="lower",
    aspect="auto",
    cmap="YlOrRd",
    extent=[0.5, MAX_SEATS + 0.5, 0.5, TOTAL_STEPS + 0.5],
) #(左端, 右端, 下端, 上端）

"""
 origin="lower"（上下の向きを反転）
• imshow はもともと「写真や画像」を表示する関数なので、デフォルト（"upper"）だと配列の最初の行（t=1）が一番上に描かれてしまいます。
• "lower" を指定することで、普通の数学のグラフと同じように左下をスタート（t=1, x=1）にして、上に行くほど残り時間 t が増える配置に直しています。
"""


#枠からはみ出る「ヒゲ（目盛り線）」を消す
ax.tick_params(which="both", length=0)

#マスの境目に目盛り
ax.set_xticks(np.arange(0.5, MAX_SEATS + 1, 1), minor=True)
ax.set_yticks(np.arange(0.5, TOTAL_STEPS + 1, 1), minor=True)

#境目に実線、マス中央の線は消す
ax.grid(which="minor", color="gray", linestyle="-", linewidth=0.5, alpha=0.6)
ax.grid(which="major", visible=False)

"""• which="minor": ステップ1で仕込んだ 0.5, 1.5... の位置（＝マスの境界線）にだけ、薄いグレーの実線を引きます。
• which="major", visible=False: デフォルトの主目盛り（1, 2, 3... ＝マスのど真ん中）に引かれようとする線をオフにします。これがないとマスが十字に真っ二つに割れてしまいます。"""