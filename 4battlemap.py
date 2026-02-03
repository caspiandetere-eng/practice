import fastf1
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

fastf1.Cache.enable_cache('f1_cache')
ses=fastf1.get_session(2025, 'Qatar','Q')
ses.load()

vl=ses.laps.pick_drivers('LEC').pick_fastest()
nl=ses.laps.pick_drivers('HAM').pick_fastest()

vt=vl.get_telemetry().add_distance()
nt=nl.get_telemetry().add_distance()

mertel=pd.merge_asof(vt,nt,on='Distance',suffixes=('_VER','_NOR'))

colors = []
for index, row in mertel.iterrows():
    if row['Speed_VER']> row['Speed_NOR']:
        colors.append('blue')
    else:
        colors.append('red')

plt.figure(figsize=(12,8))

plt.scatter(mertel['X_VER'],mertel['Y_VER'],c=colors, s=5)

plt.title('speed comparison between max and red guy')
plt.axis('off')
plt.show()