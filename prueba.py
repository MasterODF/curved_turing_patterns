import numpy as np
import matplotlib.pyplot as plt

N = 3
SEED = 23
T_MAX = 1000.0
DELTA_T = 5
LENGTH = 10
G = 1.0
rng = np.random.default_rng(seed = SEED)

num_iters = int(T_MAX/DELTA_T)

# Init
angulos = np.pi/2 + 2*np.pi*np.arange(3)/3   # vertices of an equilateral triangle centred at the origin, at distance LENGTH from it
pos = LENGTH*np.column_stack((np.cos(angulos), np.sin(angulos)))
# Lagrange: the pull of the other two points to the centre, G/(sqrt(3) LENGTH^2), is the centripetal force v^2/LENGTH (masses 1)
v = np.sqrt(G/(np.sqrt(3)*LENGTH))
vels = v*np.column_stack((-np.sin(angulos), np.cos(angulos)))   # perpendicular to the radius: the triangle rotates counterclockwise

# Plot that is updated at every step
plt.ion()
fig, ax = plt.subplots()
puntos = ax.scatter(pos[:,0], pos[:,1])
ax.set(xlim=(-2*LENGTH, 2*LENGTH), ylim=(-2*LENGTH, 2*LENGTH), aspect='equal')

for i in range(num_iters):
    pos_new = np.zeros_like(pos)
    vels_new = np.zeros_like(vels)

    for idx_particula in range(N):
        suma = 0
        for idx_particula_vecina in range(N):
            if idx_particula_vecina != idx_particula:
                dif = pos[idx_particula] - pos[idx_particula_vecina]
                suma += (dif)/( np.sqrt( dif[0]**2 + dif[1]**2)  )**3
        suma *= -G

        vels_new[idx_particula] = vels[idx_particula] + DELTA_T * suma
        pos_new[idx_particula] = pos[idx_particula] + DELTA_T*vels[idx_particula]

    pos, vels = pos_new, vels_new

    puntos.set_offsets(pos)
    ax.set_title(f't = {(i + 1)*DELTA_T:.1f}')
    plt.pause(0.01)

plt.ioff()
plt.show()


