import fastf1
import matplotlib.pyplot as plt
fastf1.Cache.enable_cache('f1_cache')
session = fastf1.get_session(2025,'Qatar','Q')
session.load()
verlap=session.laps.pick_drivers('VER').pick_fastest()
norlap=session.laps.pick_drivers('NOR').pick_fastest()
vertel=verlap.get_telemetry().add_distance()
nortel=norlap.get_telemetry().add_distance()
fig, ax=plt.subplots(3,1,figsize=(12,10),sharex=True)

ax[0].plot(vertel['Distance'],vertel['Speed'],color='blue',label='VER')
ax[0].plot(nortel['Distance'],nortel['Speed'],color='orange',label='NOR')
ax[0].set_ylabel('Speed (km/h)')
ax[0].legend(loc="lower right")
ax[0].set_title('telemetry comparison b.w norris and verstappen')

ax[1].plot(vertel['Distance'],vertel['Throttle'],color='blue',label='VER')
ax[1].plot(nortel['Distance'],nortel['Throttle'],color='orange',label='NOR')
ax[1].set_ylabel('Throttle (%)')

# public data usually shows the activations, not the pressure

ax[2].plot(vertel['Distance'],vertel['Brake'],color='blue',label='VER')
ax[2].plot(nortel['Distance'],nortel['Brake'],color='orange',label='NOR')
ax[2].set_ylabel('Brake (On/Off)')
ax[2].set_xlabel('Distance (m)')

plt.show()
