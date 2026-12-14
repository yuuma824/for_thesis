#Airline_Overbooking_Simulation_(Monte_Carlo)_self
#チケットを100枚〜120枚まで売ったときの、1万回フライトの平均利益

import numpy as np 
import matplotlib.pyplot as plt

SEATS = 100
TICKET_PRICE = 10000
COMPENSATION = 30000
SHOW_UP_PROB = 0.9
N_SIMULATIONS = 10000

def simulate_profit(n_sold):
    Num_of_visitor = np.random.binomial(n_sold, p = SHOW_UP_PROB, size = N_SIMULATIONS)
    Surplus = np.maximum(0, Num_of_visitor - SEATS)
    profit = n_sold * TICKET_PRICE 
    loss = Surplus * COMPENSATION 
    True_profit = profit - loss
    return(np.mean(True_profit ))

Num_of_Tickets_Sold = np.arange(100,121) #x軸
Expected_Profit = [simulate_profit(n) for n in Num_of_Tickets_Sold] #y軸

N_in_max_ex_profit = np.argmax(Expected_Profit)#ex.2
max_ex_profit = Expected_Profit[N_in_max_ex_profit]#2番目の値
Then_Num_of_Tickets_Sold = Num_of_Tickets_Sold[N_in_max_ex_profit]#その時の100~120

print(f"最適な販売枚数:{Then_Num_of_Tickets_Sold}枚")
print(f"そのときの期待利益:{max_ex_profit:,.0f}円")

plt.figure(figsize = (8,5))
plt.plot(Num_of_Tickets_Sold, np.array(Expected_Profit)/10000, marker = 'o', linewidth = 2)
plt.axvline(x = Then_Num_of_Tickets_Sold, color = 'red', linestyle = '--', linewidth = 1.5, label = f'Optimal:{Then_Num_of_Tickets_Sold}')
plt.title("Airline Overbooking Simulation (Monte Carlo)")
plt.xlabel("Number of Tickets Sold")
plt.ylabel("Expected Profit (10,000 JPY)")
plt.legend()
plt.grid()
plt.show()




