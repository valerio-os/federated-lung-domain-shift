import pandas as pd
import numpy as np
import os
import random

aca_data = pd.read_csv('aca_data.csv')
scc_data = pd.read_csv('scc_data.csv')
nor_data = pd.read_csv('nor_data.csv')

unique_aca = np.unique(aca_data['patient_id'])
len_unique_aca = len(unique_aca)

unique_scc = np.unique(scc_data['patient_id'])
len_unique_scc = len(unique_scc)

unique_nor = np.unique(nor_data['patient_id'])
len_unique_nor = len(unique_nor)

# 20% of the files in each superclass. Values were manually calculated
ratio_aca = 56
ratio_scc = 30
ratio_nor = 52

# Randomly pick patients 

random.seed(2027)

for i in range(3):
    if i == 0:
        samples = 0
        while True:
            if samples > ratio_aca:
                break
            patient = random.choice(unique_aca)
            unique_aca.remove(patient)

            patient_rows = aca_data[aca_data['patient_id'] == patient]
            for row in patient_rows:
                
            
    if i == 1:

    else:
