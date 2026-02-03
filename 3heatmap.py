import fastf1
import matplotlib.pyplot as plt
import numpy as np

fastf1.Cache.enable_cache('f1_cache')

ses=fastf1.get_session(2025,'Bahrain','Q')
ses.load()

lap=ses.laps.pick_fastest()
tel=lap.get_telemetry()

x=tel['X']
y=tel['Y']
speed=tel['Speed']

plt.figure(figsize=(12,8))

pts=plt.scatter(x,y,c=speed,cmap='coolwarm',s=5,linewidth=0)

plt.axis('off')
plt.title(f"{ses.event['EventName']} 2025 - fastest lap speed map")

cbar=plt.colorbar(pts)
cbar.set_label('Speed (km/h)')

plt.show()