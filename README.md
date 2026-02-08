**Solar Panel Degradation Modeling for LEO Satellites**.

The aim is to show way to model how solar panel power degrades over time in Low Earth Orbit.

---

## Problem

* Solar panels in LEO slowly lose power because of the space environment.
* This power loss affects the satellite lifetime and the available power
at end of life.

---

## Model Used

A simple first-order empirical degradation model is used.

The idea is:
- start with the initial solar panel power
- apply degradation once per year
- propagate the remaining power over the mission lifetime

The yearly degradation consists of:
- a constant term representing general aging effects
- an altitude-dependent term representing radiation effects

Higher altitude means stronger radiation and therefore faster degradation.

---

## Assumptions

The following assumptions are made:

- Baseline degradation is constant over time
- Radiation-related degradation increases with altitude
- The model is intended for relative comparison, not exact prediction

---

## Results

The plot below shows the relative solar panel power over time
for two LEO altitudes (400 km and 700 km).

The higher altitude - faster degradation (due to increased radiation exposure)

![Solar Panel Degradation in LEO](results/power_vs_time.png)

---
