---
layout: project
title: Automobile A/C Refrigerant Conversion (R-134a → R-1234yf)
description: "MAE 2210 Thermodynamics project: redesigning a vapor-compression A/C cycle for a low-GWP refrigerant at the same cooling capacity"
technologies: [Thermodynamics, Excel]
featured: true
image: /assets/images/ac-cycle-hero.jpg
imagealt: Schematic of a four-component vapor-compression cycle (compressor, condenser, expansion valve, evaporator) with states 1-4 labeled
---

## Overview

Automotive air conditioning is transitioning from R-134a to R-1234yf in order to reduce global-warming risk. In this project I redesigned a car A/C system for R-1234yf while keeping the required cooling service the same: **6.50 kW of evaporator capacity at a 5 °C evaporator and a 50 °C condenser**. I then compared it with the R-134a baseline to see what has to change in the hardware in order to account for the change in fluid.

![Cycle schematic]({{ '/assets/images/ac-cycle-schematic.jpg' | relative_url }})

## Model and assumptions

The system is a vapor-compression cycle, 1 → 2 → 3 → 4 → 1:

- **1 → 2** Compressor (isentropic efficiency η<sub>c</sub> = 0.75)
- **2 → 3** Condenser, saturated liquid out at 50 °C (no subcooling)
- **3 → 4** Expansion valve, isenthalpic (h<sub>4</sub> = h<sub>3</sub>)
- **4 → 1** Evaporator, saturated vapor out at 5 °C (no superheat)

The model assumes steady state, no pressure losses in the heat exchangers or lines, and negligible kinetic and potential energy changes. Both saturation temperatures are held fixed for the conversion, which isolates the effect of the refrigerant itself.

| Quantity | Relation |
|---|---|
| Refrigeration effect | q<sub>e</sub> = h<sub>1</sub> − h<sub>4</sub> |
| Mass flow rate | ṁ = Q̇<sub>e</sub> / q<sub>e</sub> |
| Isentropic discharge | s<sub>2s</sub> = s<sub>1</sub> at P<sub>2</sub> |
| Actual discharge | h<sub>2</sub> = h<sub>1</sub> + (h<sub>2s</sub> − h<sub>1</sub>)/η<sub>c</sub> |
| Compressor power | Ẇ<sub>c</sub> = ṁ(h<sub>2</sub> − h<sub>1</sub>) |
| Cooling COP | COP<sub>R</sub> = Q̇<sub>e</sub> / Ẇ<sub>c</sub> |
| Condenser rejection | Q̇<sub>c</sub> = Q̇<sub>e</sub> + Ẇ<sub>c</sub> |
| Inlet volume flow | V̇<sub>1</sub> = ṁ v<sub>1</sub> |
| Pressure ratio | r<sub>p</sub> = P<sub>2</sub> / P<sub>1</sub> |

## R-1234yf operating pressures

Both pressures come from the R-1234yf saturated-temperature table. Both temperatures are table rows, so no interpolation is necessary.

- P<sub>1</sub> = P<sub>4</sub> = P<sub>sat</sub>(5 °C) = **3.731 bar abs**
- P<sub>2</sub> = P<sub>3</sub> = P<sub>sat</sub>(50 °C) = **13.023 bar abs**
- r<sub>p</sub> = 13.023 / 3.731 = **3.49**, about 4% lower than R-134a (3.64)

## R-1234yf state table
 
| State | Description | P (bar abs) | T (°C) / phase | h (kJ/kg) | s (kJ/kg·K) | v (m³/kg) |
|---|---|---|---|---|---|---|
| 1 | Saturated vapor, compressor inlet | 3.731 | 5, sat. vapor | 366.52 | 1.5987 | 0.048235 |
| 2s | Isentropic compressor outlet | 13.023 | 50, two-phase (x<sub>2s</sub> = 0.972) | 388.59 | = s<sub>1</sub> | – |
| 2 | Actual compressor outlet | 13.023 | 53.1, superheated | 395.95 | – | – |
| 3 | Saturated liquid, condenser outlet | 13.023 | 50, sat. liquid | 269.85 | – | – |
| 4 | Expansion-valve outlet | 3.731 | 5, two-phase (x<sub>4</sub> = 0.396) | 269.85 | – | – |
 
**State 4:** x<sub>4</sub> = (h<sub>4</sub> − h<sub>f</sub>)/h<sub>fg</sub> at 5 °C = (269.85 − 206.51)/160.01 = 0.396

**State 2s lies inside the dome.** At 50 °C, s<sub>g</sub> = 1.6092 kJ/kg·K, which is greater than s<sub>1</sub> = 1.5987. Every entry in the 13 bar superheated table has s greater than s<sub>1</sub>, so h<sub>2s</sub> can't be interpolated from it. For R-1234yf, s<sub>g</sub> increases with temperature over this range, so isentropic compression from saturated vapor ends slightly wet. Using saturation properties at 50 °C:
 
x<sub>2s</sub> = (s<sub>1</sub> − s<sub>f</sub>)/s<sub>fg</sub> = (1.5987 − 1.2312)/0.3780 = 0.972
 
h<sub>2s</sub> = h<sub>f</sub> + x<sub>2s</sub>h<sub>fg</sub> = 269.85 + 0.972(122.13) = **388.59 kJ/kg**
 
**State 2:** h<sub>2</sub> = h<sub>1</sub> + (h<sub>2s</sub> − h<sub>1</sub>)/η<sub>c</sub> = 366.52 + (388.59 − 366.52)/0.75 = **395.95 kJ/kg**. This is above h<sub>g</sub>(50 °C) = 391.98, so the actual discharge is superheated. Interpolating in the 13 bar superheated table between 50 °C (h = 392.0) and 55 °C (h = 398.3):
 
T<sub>2</sub> = 50 + 5(395.95 − 392.0)/(398.3 − 392.0) = **53.1 °C**
 
The 0.02 bar difference between 13.023 bar and the tabulated 13 bar is negligible.

![T–s diagram of the R-1234yf cycle showing state 2s inside the saturation dome]({{ '/assets/images/ac-ts-diagram.jpg' | relative_url }})

## R-1234yf performance

- q<sub>e</sub> = h<sub>1</sub> − h<sub>4</sub> = 366.52 − 269.85 = **96.67 kJ/kg**
- ṁ = Q̇<sub>e</sub>/q<sub>e</sub> = 6.50/96.67 = **0.06724 kg/s**
- Ẇ<sub>c</sub> = ṁ(h<sub>2</sub> − h<sub>1</sub>) = 0.06724(395.95 − 366.52) = **1.98 kW**
- COP<sub>R</sub> = Q̇<sub>e</sub>/Ẇ<sub>c</sub> = 6.50/1.978 = **3.29**
- Q̇<sub>c</sub> = Q̇<sub>e</sub> + Ẇ<sub>c</sub> = 6.50 + 1.98 = **8.48 kW**
- V̇<sub>1</sub> = ṁv<sub>1</sub> = 0.06724(0.048235) = 0.003243 m³/s = **11.68 m³/h**

## Results: R-134a vs. R-1234yf

I built the comparison in a spreadsheet: one block of inputs for each refrigerant and a shared set of formulas, so both cycles are evaluated in the same way.

| Quantity | R-134a | R-1234yf | Change |
|---|---|---|---|
| Evaporator pressure (bar abs) | 3.626 | 3.731 | +2.9% |
| Condenser pressure (bar abs) | 13.189 | 13.023 | −1.3% |
| Pressure ratio | 3.64 | 3.49 | −4.0% |
| Refrigeration effect (kJ/kg) | 129.20 | 96.67 | −25.2% |
| Mass flow rate (kg/s) | 0.05031 | 0.06724 | +33.7% |
| Discharge enthalpy h<sub>2</sub> (kJ/kg) | 286.22 | 395.95 | – |
| Compressor power (kW) | 1.79 | 1.98 | +10.6% |
| Cooling COP | 3.63 | 3.29 | −9.6% |
| Condenser heat rejection (kW) | 8.29 | 8.48 | +2.3% |
| Compressor inlet volume flow (m³/h) | 10.19 | 11.68 | +14.6% |

[Download the comparison spreadsheet (.xlsx)]({{ '/assets/r1234yf-thermo-analysis.xlsx' | relative_url }})

Discharge enthalpies aren't compared as a percentage because each refrigerant's enthalpy table uses a different reference state.

With compressor speed and volumetric efficiency constant, we can determine the required displacement ratio using V̇<sub>1</sub> = η<sub>v</sub>V<sub>d</sub>N:

V<sub>d,yf</sub>/V<sub>d,134a</sub> = V̇<sub>1,yf</sub>/V̇<sub>1,134a</sub> = 11.68/10.19 = **1.146**
 
The compressor therefore needs about 15% more displacement.

## Engineering discussion

**Mass flow:** Swapping refrigerants at the same 5 °C / 50 °C conditions cuts the refrigeration effect by 25%, from 129.2 to 96.7 kJ/kg. R-1234yf has a smaller latent heat at 5 °C than R-134a (160 vs. about 193 kJ/kg), and more of the liquid flashes to vapor in the expansion valve (x<sub>4</sub> = 0.396 vs. 0.330), which leaves less liquid to evaporate. To keep the same 6.50 kW of cooling, the system must circulate **34% more refrigerant** (0.0672 vs. 0.0503 kg/s).

**Volume flow and displacement:** The compressor inlet volume flow rises by only **15%** (11.68 vs. 10.19 m<sup>3</sup>/h), because saturated R-1234yf vapor at 5 °C has a 14% smaller specific volume than R-134a vapor (v<sub>1</sub> = 0.0482 vs. 0.0563 m<sup>3</sup>/kg), which partly offsets the higher mass flow. At the same speed and volumetric efficiency, the compressor needs about **15% more displacement** (V<sub>d,yf</sub>/V<sub>d,134a</sub> = 1.146). The alternative is to run the existing compressor about 15% faster.

**Power, COP, and condenser load:** Each kilogram of R-1234yf needs less compressor work (29.4 vs 35.6 kJ/kg), but the 34% higher mass flow dominates that saving. The compressor's power requirement rises **11%** (1.98 vs. 1.79 kW), so the cooling COP drops **10%**, from 3.63 to 3.29. The condenser must reject the evaporator load plus the compressor work, so its duty rises **2.3%** (8.48 vs 8.29 kW). That increase represents the extra work required by the compressor.

**Pressures:** The operating pressures barely change. The evaporator pressure rises 2.9% (3.731 vs. 3.626 bar), the condenser pressure falls 1.3% (13.023 vs. 13.189 bar), and the pressure ratio falls by 4% (3.49 vs. 3.64). These changes do not exceed the pressure ratings of the existing lines, hoses, and heat exchangers, so R-1234yf doesn't require any extra replacements as far as pressure is concerned.

**Why the hardware still has to change:** Matching the pressures does not simplify the conversion to a fluid replacement. The compressor's size is determined by the volume of vapor it moves each revolution, and R-1234yf needs about 15% more, so the original compressor would deliver roughly 13% less cooling at the same speed. The expansion valve meters liquid across a nearly equal pressure drop (9.29 vs. 9.56 bar) but has to pass 34% more mass, and a thermostatic valve's superheat setting can only be calibrated to one refrigerant's saturation curve. As such, both components need to be resized or recalibrated to account for the differences between R-134a and R-1234yf. Lastly, isentropic compression from saturated vapor ends inside the dome for R-1234yf (state 2s, x = 0.972), and even the actual discharge carries only about 3 K of superheat. In a real system that margin would warrant suction superheat to ensure that no liquid reaches the compressor.

## Limitations
 
This is a highly simplified thermodynamic comparison. A real system would also have pressure drops, nonzero superheat and subcooling, a condenser temperature that depends on ambient conditions and airflow, variable compressor speed, and refrigerant-specific heat-exchanger design.