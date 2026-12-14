# Optimizing the Allocation of "Rain Guarantee FastPasses" at Theme Parks
import numpy as np 
import matplotlib.pyplot as plt
from scipy.stats import binom

rng = np.random_default_rng(seed = 42)

CAPACITY = 150
TICKET_PRICE = 3000
COME_PROB = 0.85
COMPENSATION = 8000
SIMULATIONS = 50000

def func(n_sold):
    comer = rng.binomial(n = n_sold, p = COME_PROB, size = SIMULATIONS)



    return np.mean(),np.std()





num_of_sell = np.arange(150,201)#販売枠数 毎
















