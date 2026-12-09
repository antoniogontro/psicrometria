import pandas as pd

CPA = 1.005
HW = 2501.3
R = 0.286
K = 273
Pa = 101.325
prop = pd.read_table('Prop_agua.txt', sep = r'\s+', header=None)
prop = prop.astype(float, errors='raise')
