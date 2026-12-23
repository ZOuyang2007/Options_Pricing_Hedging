import numpy as np
from scipy.stats import norm

S = 1000
K = 1200
T = 30/365 
sigma = 0.25
r = 0.05

""" Important Parameters:
    S       current share price 
    K       stike price
    T       time to expiration in years
    r       annuakised risk free interest rate (compunded)
    sigma   annualised volatility (sd of log returns)
    N(d)    standard normal cumulative distribution function (CDF)
"""

def calc_d1_d2(S, K, T, r, sigma):
    d1 = (np.log(S/K) + (r + 0.5*sigma**2)*T) / (sigma * T**(1/2))
    d2 = d1 - sigma * T**(1/2)
    return d1, d2
    

# for european options only 
def euro_call_option_price(S, K, T, r, sigma):
    d1, d2 = calc_d1_d2(S, K, T, r, sigma)
    return S*norm.cdf(d1) - K * (np.exp(-r * T)) * norm.cdf(d2)

def euro_put_option_price(S, K, T, r, sigma):
    d1, d2 = calc_d1_d2(S, K, T, r, sigma)
    return K * np.exp(-r*T) * norm.cdf(-d2) - S * norm.cdf(-d1)

print(euro_call_option_price(S, K, T, r, sigma))