import numpy as np
import matplotlib.pyplot as plt


n,p,size,key,default= 0
sell_range = np.arange(100, 120)
simulate_profit=0

D = {}#辞書
A = []#配列

np.random.binomial(n,p,size)
#(確率 p で成功する実験を n 回やったとき、何回成功するか)をランダムに決めて返す関数,size指定で配列


np.mean()#平均
A.append(3)#3を配列に追加


my_list = [100, 101, 100, 102, 101]
step1 = set(my_list)   # 集合に変換 → 重複が消える: {100, 101, 102}
step2 = list(step1)    # リストに戻す → [100, 101, 102]


#辞書
profit_map = {100: 500000, 101: 504000, 102: 507000}
profit_map.get(100)#で値得る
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