import fastf1
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.collections import LineCollection
from matplotlib.colors import ListedColormap, BoundaryNorm

fastf1.Cache.enable_cache('f1_cache')
ses=fastf1.get_session(2025,'Qatar','Q')
ses.load()

lap =ses.laps.pick_drivers('VER').pick_fastest()
tel=lap.get_telemetry().add_distance()

x=np.array(tel['X'].values)
y=np.array(tel['Y'].values)

pts=np.array([x,y]).T.reshape(-1,1,2)
segments=np.concatenate([pts[:-1],pts[1:]],axis=1)

grs=tel['nGear'].to_numpy().astype(float)

cmap=plt.get_cmap('Paired',8)
norm=BoundaryNorm(np.arange(0.5,9.5,1),cmap.N)

fig,ax=plt.subplots(figsize=(12,8))

lc=LineCollection(segments,cmap=cmap,norm=norm,linestyle="-",linewidth=5)
lc.set_array(grs)

line=ax.add_collection(lc)

ax.set_xlim(x.min()-100,x.max()+100)
ax.set_ylim(y.min()-100,y.max()+100)
ax.axis('off')
ax.set_title(f"{ses.event['EventName']}-Verstappen Gear Usage")

cbar=plt.colorbar(line,ax=ax,ticks=np.arange(1,9))
cbar.set_label('Gear')

plt.show()


