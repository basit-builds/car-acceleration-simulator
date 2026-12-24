# Car Acceleration Simulator (0-100 km/h)

A Python program that predicts how long a car takes to go from 0 to 100 km/h, using its mass, engine power, tyre grip and air drag.

**Question:** what limits how quickly a car can accelerate, and what is the best way to make it quicker?

## The idea

A car speeding up is a tug of war. The engine pushes it forward through the tyres, while air drag and rolling resistance pull it back. Only the leftover force speeds the car up.

```
leftover force = push - drag - rolling resistance
acceleration   = leftover force / mass
```

## The formulas

| Force | Formula |
| --- | --- |
| Push (power limit) | power / speed |
| Push (grip limit) | tyre grip × weight on the driven wheels |
| Air drag | 0.5 × air density × shape × area × speed² |
| Rolling resistance | 0.015 × weight |

The real push is whichever limit is smaller.

## How it works

The forces change all the time as the car speeds up, so the program moves forward in small steps of 0.01 seconds. In each step it:

1. finds the forces
2. finds the acceleration
3. updates the speed
4. moves the clock forward

It repeats this until the car reaches 100 km/h.

## Results

The main car has a mass of 1300 kg and 90 kW of power.

![Speed against time](speed_graph.png)

![Push against pull back](force_graph.png)

- **Up to about 47 km/h, tyre grip is the limit.** The green line is flat because the tyres cannot hold any more push.
- **After that, engine power is the limit.** The same power gives less push as the speed goes up, so the car accelerates more slowly.

## Experiments

I changed one thing at a time:

| Change | 0-100 km/h time |
| --- | --- |
| Main car | 7.34 s |
| Lighter car (1000 kg) | 6.28 s |
| More power (120 kW) | 6.16 s |
| Boxy shape (drag coefficient 0.60) | 7.62 s |
| Wet road (tyre grip 0.4) | 13.07 s |

Cutting the mass by 300 kg helped almost as much as adding a third more power. On the wet road, grip was the limit all the way to 100 km/h, so a bigger engine would not have helped.

## Limits of this model

- It ignores gear changes and the power lost between the engine and the wheels, so a real car would be slower.
- It assumes the engine gives full power at every speed.
- It ignores the weight that moves to the back wheels when a car accelerates.

## What I learned

- Find what is limiting the car first, then improve that.
- A lighter car also has less grip, so it only pulls ahead after the heavier car reaches its power limit.
- When forces keep changing, a computer can solve the problem in many small steps.

## How to run

```
pip install matplotlib
python car_acceleration.py
```

Close the first graph to see the second one. Try changing `mass`, `power` or `tyre_grip` at the top of the file.

---

Made by Abdul Basit Aamir, December 2026.
