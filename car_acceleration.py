import matplotlib.pyplot as plt    # draws the graphs
# ---------- INPUTS ----------
mass = 1300            # mass of the car (kg)
power = 90000          # engine power (watts), same as 90 kW
time_step = 0.01       # each small jump in time (seconds)

air_density = 1.2      # how heavy the air is (kg per cubic metre)
shape = 0.30           # how easily air slides around the car (lower = smoother)
area = 2.2             # size of the car's front (square metres)

tyre_grip = 0.9        # how sticky the tyres are (higher = stickier)
driven_share = 0.6     # part of the weight on the wheels that push the car

# ---------- FORCES THAT STAY THE SAME ----------
weight = mass * 9.81                              # weight in newtons
rolling = 0.015 * weight                          # the tyres waste a little push
grip_limit = tyre_grip * driven_share * weight    # most push before the wheels spin

# ---------- START ----------
speed = 0                   # the car starts from rest (m/s)
time = 0
target_speed = 100 / 3.6    # 100 km/h changed into m/s

# ---------- EMPTY LISTS (our notebook) ----------
times = []
speeds = []
pushes = []
pull_backs = []
# ---------- KEEP GOING UNTIL 100 km/h ----------
while speed < target_speed:
    power_limit = power / max(speed, 0.1)                   # 0.1 avoids dividing by zero
    push = min(power_limit, grip_limit)                     # the smaller limit wins
    drag = 0.5 * air_density * shape * area * speed ** 2    # air pushing back
    leftover = push - drag - rolling                        # who wins the tug of war
    acceleration = leftover / mass                          # Newton: a = F / m
    speed = speed + acceleration * time_step                # speed grows a little
    time = time + time_step                                 # the clock moves on
    times.append(time)                  # write this page in the notebook
    speeds.append(speed * 3.6)          # m/s changed into km/h
    pushes.append(push)
    pull_backs.append(drag + rolling)
print("Grip limit:", round(grip_limit), "N")
print("Push at the end:", round(push), "N")
print("0-100 km/h time:", round(time, 2), "seconds")

# ---------- GRAPH 1: SPEED ----------
plt.plot(times, speeds, color="blue")
plt.xlabel("Time (seconds)")
plt.ylabel("Speed (km/h)")
plt.title("0-100 km/h")
plt.grid(True)
plt.savefig("speed_graph.png")     # saves the picture for GitHub
plt.show()

# ---------- GRAPH 2: THE TUG OF WAR ----------
plt.figure()                       # start a new, empty graph
plt.plot(speeds, pushes, color="green", label="Push")
plt.plot(speeds, pull_backs, color="red", label="Drag + rolling")
plt.xlabel("Speed (km/h)")
plt.ylabel("Force (N)")
plt.title("Push against pull back")
plt.legend()
plt.grid(True)
plt.savefig("force_graph.png")
plt.show()