import fastf1
from fastf1 import plotting
from matplotlib import pyplot as plt

race=fastf1.get_session(2023,'Monaco','Q')
race.load()

v=race.laps.pick_driver('VER').pick_fastest()
l=race.laps.pick_driver('LEC').pick_fastest()

vt=v.get_car_data().add_distance()
lt=l.get_car_data().add_distance()

plt.plot(vt['Distance'],vt['Speed'],label='Verstappen')
plt.plot(lt['Distance'],lt['Speed'],label='Leclerc')
plt.legend()
plt.show()