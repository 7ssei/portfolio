---
layout: project
title: Lightweight Pedestrian Truss Bridge Design
description: A 12 m pedestrian truss bridge designed for minimum weight under strength, buckling, and deflection limits.
technologies:
  - Python
  - Truss Analysis
  - Euler Buckling
  - Unit-Load Method
  - Autodesk Fusion
  - Google Sheets
  - Goodnotes
featured: true
image: /assets/images/truss-final.png
imagealt: Side view of the final Parker truss bridge, with a top chord rising from 2.0 m at the ends to 2.5 m at midspan and members color-coded by tension and compression.
---

<script>
MathJax = {
  tex: {
    inlineMath: {'[+]': [['$', '$']]}
  },
  svg: {
    fontCache: 'global'
  }
};
</script>
<script defer src="https://cdn.jsdelivr.net/npm/mathjax@4/tex-svg.js"></script>

## Executive Summary

I designed a 12 m pedestrian truss bridge to carry a 30 kN crowd load with minimum weight. After comparing four truss layouts, five panel counts, a range of heights, and four materials with a parametric Python script, I selected a 6-panel Parker truss made with aluminum 6061-T6, built entirely from stock tube and rod sizes. Each truss rises from 2.0 m at the ends to 2.5 m at midspan, following the bending moment. They are deepest where the moment is largest, reducing the chord forces, and shallow at the ends, keeping the end members short.

| Result | Value |
|---|---|
| Mass of both trusses | 51.6 kg |
| Midspan deflection (with self-weight) | 17.6 mm (limit 25 mm) |
| Minimum factor of safety, buckling | 2.49 (top chord) |
| Minimum factor of safety, yield | 2.003 (diagonals) |
| Load-to-weight ratio | about 59 : 1 |

Every result from the script was verified independently by hand in a spreadsheet, and the mass was confirmed a third time with a 3D model in Autodesk Fusion.

## Design Objectives and Requirements

A lightweight pedestrian bridge over a 12 m gorge in Ithaca, using the least material while carrying people safely.

**Requirements:**

| Requirement | Specification |
|---|---|
| Span | 12 m |
| Truss height | 2.0–3.0 m |
| Bridge width | 2.0 m (two longitudinal trusses) |
| Pedestrian load | 30 kN total, uniformly distributed, shared equally by both trusses |
| Factor of safety | ≥ 2.0 against yield and buckling |
| Maximum vertical deflection | 25 mm |
| Supports | Pin at one end, roller at the other |
| Structure | Planar, rigid, pin-jointed, straight members, symmetric about midspan |
| Self-weight | Included for all truss members |

**Design assumptions** (my choices where the brief was open):
- Through truss: the deck hangs from the bottom-chord joints, so each truss gets 15 kN as joint loads, divided by tributary length (2.5 kN at interior joints, 1.25 kN at the end joints).
- Each member's weight is split equally between its two end joints.
- Ideal pins, so the effective buckling length equals the member length.
- Compression members are round tubes, and tension members are solid round rods.
- The deck, floor beams, lateral bracing, and connections are outside the scope.
- The required factor of safety (2.0) is applied to both yielding and buckling.

## Concept Selection

**Truss Type Selection:**
There are dozens of historical truss forms to choose from (the HAER catalog lists over 30). Using the project's constraints, I managed to narrow them down to four candidates. Curved-chord types (such as bowstring and lenticular trusses) were excluded because every member must be straight. Types that rely on crossed or overlapping diagonals (such as double-intersection Pratt/Warren and the Town lattice) were excluded because they are statically indeterminate and their member forces can't be found by equilibrium alone. Subdivided types meant for long spans (Baltimore, Pennsylvania, K-truss, etc.) add many members and joints that only pay off at spans far beyond our scope of 12 m. That left three classic parallel-chord layouts (being Pratt, Howe, and Warren), which differ only in how the web members split tension and compression. This allowed me to make a direct comparison of that choice, plus the Parker, which is a Pratt with a polygonal top chord. I included the Parker because its depth can follow the bending moment, which peaks at midspan, while staying within the height bounds of 2–3 m.

**Structural Behavior:**
When placed under the described pedestrian load, the bridge sags like a beam, so the top chord is always in compression and the bottom chord in tension. As such, the layouts differ in how the web members (diagonals and verticals) carry the load between them. Each candidate was redrawn at this bridge's geometry, using sketches from the HAER catalog and chapter 6 of the F. P. Beer textbook as references [1, Fig. 6.4], [2].

![Pratt, Howe, Warren, and Parker trusses with members colored by tension and compression]({{'/assets/images/truss-sketches.jpg' | relative_url}})
*Figure 1. Candidate truss layouts at this bridge's geometry (12 m span, 6 panels of 2 m, the optimum found in Design Iterations). Blue = tension, Red = compression, dashed = zero-force.*

**Layout Analysis:**

| Layout | Diagonals | Verticals | Members | Fit for this design |
|---|---|---|---|---|
| **Pratt** | Tension | Mostly compression | 21 | Good |
| **Howe** | Compression | Tension | 21 | Poor |
| **Warren** | Alternate T/C | None | 23 | Fair |
| **Parker** | Tension | Mixed T/C | 21 | Best |

*In the Pratt, the end verticals are in tension and the center vertical is zero-force; in the Parker, the end and center verticals are in tension while members U2L2 and U4L4 are in compression.*

**Reasoning:**
Compression members fail by buckling, and their buckling load drops with the square of their length; tension members only need enough area to avoid yielding. Layouts that put the longest members in tension should therefore be the lightest. The Pratt and Parker do this and were carried forward, while the Howe and Warren were kept as comparisons in the design iterations.

## Design Approach

I treated the bridge as an optimization problem, finding the lightest pair of trusses that satisfied every requirement laid out by the brief.

**Objective:** minimize the total mass of both trusses.

**Constraints:**
- Factor of safety at least 2.0 against yielding in every member, and against buckling in every compression member
- Midspan deflection of no more than 25 mm
- Truss height between 2.0 and 3.0 m
- A rigid, statically determinate, symmetric truss of straight, pin-jointed members
- Self-weight included in the final check

**Design variables:**
- Truss layout (Pratt, Howe, Warren, or Parker)
- Number of panels (4–12, even)
- Truss height, or for the Parker, the height profile from the ends to the midspan
- Material
- Cross-section of each member group

For any combination of these variables, the analysis follows the same procedure. First, find member forces via the method of joints. Then size each member group with the lightest section that passes both the yield and buckling checks. Add the self-weight of each member to the joint loads, recomputing the forces until the chosen sizes stop changing. Finally, find the midspan deflection with the unit-load method; if it exceeds 25 mm, upsize the group whose enlargement reduces deflection most per kilogram, and repeat the check.

Because this sequence had to be repeated for nearly two hundred combinations, I ran the comparisons with a parametric Python script ([truss_design.py]({{ '/assets/code/truss_design.py' | relative_url }})), then verified the final design independently by hand in a spreadsheet, which is presented in [Detailed Analysis](#detailed-analysis).


## Design Iterations

It took me five iterations to reach the final design. Each one considered a new requirement or real-world constraint left out by the previous, and each was run with the parametric script described in [Design Approach](#design-approach).

### Iteration 1: Strength Only

As a baseline, I sized a Pratt truss for just yielding, ignoring buckling. The lightest result was a 4-panel truss at the full 3.0 m height, weighing only 16.9 kg. It was unusable, though it appeared to be efficient. With only enough area to avoid yielding, its compression members were far too slender; the top chord would buckle at about a tenth of its design load, and the end posts, which came out as thin solid rods, would buckle almost immediately. Every later iteration checks buckling in every compression member.
 
### Iterations 2–3: Layout and Panel Count
 
With buckling, self-weight, and the deflection limit all included, I sized each of the four candidate layouts at 4, 6, 8, 10, and 12 panels, searching the allowed heights for the lightest passing design in each case. For this comparison, members were chosen from a catalog of common tube and rod sizes in aluminum 6061-T6.
 
| Panels | Pratt (kg) | Howe (kg) | Warren (kg) | Parker (kg) |
|---|---|---|---|---|
| 4 | 59.6 | 70.3 | 60.2 | 54.5 |
| 6 | 51.4 | 68.0 | 53.7 | **47.4** |
| 8 | 58.7 | 73.1 | 63.1 | 55.3 |
| 10 | 57.9 | 75.0 | 68.0 | 55.1 |
| 12 | 73.4 | 81.9 | 79.9 | 62.4 |
 
![Mass of both trusses versus number of panels for the Pratt, Howe, Warren, and Parker layouts]({{ '/assets/images/mass_vs_panels.png' | relative_url }})
*Figure 2. Mass of the lightest passing design for each layout and panel count.*
 
A few results from this process stand out. First, the ranking from [Concept Selection](#concept-selection) holds at every panel count, where the Parker is always the lightest and the Howe, which puts its long diagonals in compression, is always the heaviest. Second, six panels is the lightest choice for every layout. With fewer panels, the compression members become long, and since buckling strength falls with the square of length, they need much heavier tubes. With more panels, the members are shorter, but the added members and joints outweigh the savings.
 
Finally, the search favored shallow trusses, primarily as a result of a tradeoff in choosing the height. On one hand, a deeper truss carries smaller chord forces, since the force in each chord roughly scales with the inverse of the depth. On the other, a deeper truss has longer verticals and diagonals, and since buckling strength decreases with the square of the length, those members need more mass to remain stable. For the parallel-chord layouts, the second effect dominated, and at 6 or more panels, the lightest designs sat at the 2.0 m minimum height. The Parker balances this tradeoff by staying 2.0 m deep at the ends, where the bending moment is small, and rising to 2.5 m at midspan, where it is largest.
 
### Iteration 4: Material
 
Keeping the 6-panel Parker, I compared four materials:
 
| Material | Mass (kg) | Result |
|---|---|---|
| Aluminum 6061-T6 | 47.4 | Passes |
| Structural steel | 95.7 | Passes, twice as heavy |
| Fiberglass | 46.5 | Passes, 2% lighter |
| Polycarbonate | — | No size passes |
 
Steel is about three times as stiff as aluminum, but also about three times as dense, so it gains nothing on buckling per kilogram, and because its yield strength is barely higher than aluminum's, its tension members end up nearly three times heavier. Polycarbonate is so flexible (E = 2.4 GPa) that no tube in the catalog could keep the compression members from buckling. Fiberglass came out slightly lighter than aluminum, but I kept aluminum for two main reasons. It's stocked off the shelf as both tube and rod, and it yields before it breaks, giving visible warning of overload, whereas fiberglass fails suddenly. Overall, I concluded that aluminum's superior availability and inherent safety justified a 2% increase in weight.
 
### Iteration 5: Stock Sizes
 
The catalog used so far included several tube sizes that are not actually sold in 6061-T6. For the final design, I re-sized every group from a supplier's stock list [3], again choosing the lightest size that passed every check:
 
| Group | Catalog size (Iterations 2–4) | Stock size (final) |
|---|---|---|
| Top chord | 2.25" × 0.083" tube | 2.00" × 0.125" tube |
| End posts | 2.50" × 0.120" tube | 2.50" × 0.125" tube |
| Verticals | 0.75" × 0.065" tube | 1.00" × 0.035" tube |
| Bottom chord | 0.4375" rod | 0.4375" rod |
| Diagonals | 0.25" rod | 0.25" rod |
 
The mass rose from 47.4 kg to 51.6 kg, about 9%, which is the cost of building from sizes that can actually be ordered. The final truss deflects 17.6 mm under load including self-weight, with minimum factors of safety of 2.49 against buckling and 2.003 against yielding. This design is verified by hand in the [Detailed Analysis](#detailed-analysis) section.

## Final Design

![Side view of the final Parker truss, with compression members in red and tension members in blue]({{ '/assets/images/truss-final.png' | relative_url }})
*Figure 3. The final design, modeled in Autodesk Fusion. Red = compression, blue = tension. Tube and rod diameters are drawn to scale.*

The final bridge consists of two identical Parker trusses spaced 2.0 m apart. Each spans 12 m in six 2 m panels, with the top chord rising from 2.0 m at the end joints U1 and U5, to 2.25 m at U2 and U4, and 2.5 m at midspan (U3). The 15 kN pedestrian load on each truss reaches it through the bottom-chord joints, divided by the tributary length (the length of deck each joint supports: half a panel on either side), resulting in 2.5 kN at each interior joint and 1.25 kN at each end joint. The truss rests on a pin at L0 and a roller at L6.

**Member schedule (one truss):**

| Mark | Members | Section | Qty | Length c–c (m) | Mass (kg) |
|---|---|---|---|---|---|
| TC | U1U2–U4U5 | 2.00" OD × 0.125" tube | 4 | 2.016 | 10.38 |
| EP | L0U1, U5L6 | 2.50" OD × 0.125" tube | 2 | 2.828 | 9.22 |
| V | U1L1–U5L5 | 1.00" OD × 0.035" tube | 5 | 2.000 / 2.250 / 2.500 | 2.04 |
| BC | L0L1–L5L6 | 0.4375" diameter rod | 6 | 2.000 | 3.15 |
| D | U1L2, U2L3, U4L3, U5L4 | 0.25" diameter rod | 4 | 2.828 / 3.010 | 1.00 |
| **Total** | | | **21** | | **25.80** |

*All sections are aluminum 6061-T6, extruded to ASTM B221 and stocked by [3].*

**Performance against the requirements:**

| Requirement | Limit | Final design | Status |
|---|---|---|---|
| Factor of safety, yield | ≥ 2.0 | 2.003 (diagonals) | Met |
| Factor of safety, buckling | ≥ 2.0 | 2.49 (top chord) | Met |
| Midspan deflection | ≤ 25 mm | 17.6 mm | Met, 30% margin (with self-weight) |
| Truss height | 2.0–3.0 m | 2.0–2.5 m | Met |
| Self-weight | Included | 0.253 kN per truss | Included |

As a final check, the Fusion model reports a mass of 25.71 kg per truss. Its material library uses a density of 2700 kg/m³ rather than the 2710 kg/m³ from [1, Appendix C], and correcting for that difference gives 25.80 kg, matching the results shown by the spreadsheet linked in [Detailed Analysis](#detailed-analysis).

## Detailed Analysis
All calculations are linked in the spreadsheet: [Truss-Bridge-Static-Analysis.xlsx]({{ '/assets/Truss-Bridge-Static-Analysis.xlsx' | relative_url }}).

### Free-Body Diagrams

![Free-body diagram of the full truss]({{ '/assets/images/fbd-truss.jpg' | relative_url }})
*Figure 4. Free-body diagram of one truss, with supports replaced by reactions.*

![Free-body diagrams of joints L0, L1, and U1]({{ '/assets/images/fbd-joints.jpg' | relative_url }})
*Figure 5. Joint free-body diagrams, with all member forces assumed tensile.*

### Support Reactions

From the free-body diagram in Figure 4, the 15 kN pedestrian load on each truss is applied as joint loads: 2.5 kN at L1–L5 and 1.25 kN at the end joints L0 and L6:

$$\sum F_x = 0: \quad A_x = 0$$

$$\sum M_{L0} = 0: \quad B_y(12) - 1.25(12) - 2.5(2+4+6+8+10) = 0 \;\Rightarrow\; B_y = 7.5\ \text{kN}$$

$$\sum F_y = 0: \quad A_y + B_y - 15 = 0 \;\Rightarrow\; A_y = 7.5\ \text{kN}$$

As expected for a symmetric truss under symmetric loading, the two vertical reactions are equal, each carrying half the load.

### Member Forces

With the reactions known, I worked through the truss joint by joint using the free-body diagrams in Figure 5. I assumed every member was in tension, such that a negative result indicates compression. The direction of each force follows from the joint coordinates; the top-chord member U1U2, for example, rises 0.25 m over its 2 m length.

**Joint L0:** Starting at the support, where only two unknown member forces meet:

$$\sum F_y = 0: \quad 7.5 - 1.25 + 0.7071\,F_{L0U1} = 0 \;\Rightarrow\; F_{L0U1} = -8.839\ \text{kN (C)}$$

$$\sum F_x = 0: \quad F_{L0L1} + 0.7071\,F_{L0U1} = 0 \;\Rightarrow\; F_{L0L1} = 6.250\ \text{kN (T)}$$

The end post is in compression, carrying the support reaction up into the truss, while the bottom chord is in tension, as expected for a structure that bends like a simply supported beam.

**Joint L1:** The vertical U1L1 acts as a hanger, carrying the deck load at L1 up into the truss:

$$\sum F_y = 0: \quad F_{U1L1} - 2.5 = 0 \;\Rightarrow\; F_{U1L1} = 2.500\ \text{kN (T)}$$

$$\sum F_x = 0: \quad F_{L1L2} - F_{L0L1} = 0 \;\Rightarrow\; F_{L1L2} = 6.250\ \text{kN (T)}$$

**Joint U1:** Both unknowns here have horizontal and vertical components, so the two equilibrium equations must be solved together:

$$\sum F_x = 0: \quad -0.7071\,F_{L0U1} + 0.9923\,F_{U1U2} + 0.7071\,F_{U1L2} = 0$$

$$\sum F_y = 0: \quad -0.7071\,F_{L0U1} - F_{U1L1} + 0.1240\,F_{U1U2} - 0.7071\,F_{U1L2} = 0$$

$$\Rightarrow\; F_{U1U2} = -8.958\ \text{kN (C)}, \qquad F_{U1L2} = 3.732\ \text{kN (T)}$$

**Method of sections at midspan:** I cut the truss through members U2U3, U2L3, and L2L3, just left of midspan, and analyzed the left portion as a single body. Taking moments about L3 eliminates two of the three unknowns, since both pass through that point, leaving $F_{U2U3} = -9.070$ kN (C). Moments about U2 give the bottom chord, $F_{L2L3} = 8.889$ kN (T), and vertical equilibrium gives the diagonal, $F_{U2L3} = 0.167$ kN (T).

**Check against beam theory:** At a large scale, a truss behaves like a beam where the top and bottom chords act as its flanges, and the force in each should equal the bending moment divided by the depth of the truss at that point. At x = 4 m, $M/h = 20.0 / 2.25 = 8.889$ kN, matching the bottom-chord force. At x = 6 m, $M/h = 22.5 / 2.5 = 9.000$ kN, matching the horizontal component of the top-chord force. The two methods agree.

**Tension in the center vertical:** Joint U3 carries no external load, yet the vertical below it is in tension (2.250 kN). This comes from the Parker's sloped top chord. The two compressed top-chord members meet at U3 at a slight angle, so their combined force has a small upward component, and U3L3 must pull the joint downward to keep it in equilibrium. In a Pratt truss with a flat top chord, the same member carries no force.

The remaining member forces follow from joints L2 and U3, and from the symmetry of the bridge. As a final check, the unused equilibrium equations at L2, U2, and L3 each sum to zero.

| Member | Group | Length (m) | Force (kN) | T/C |
|---|---|---|---|---|
| L0L1, L5L6 | Bottom chord | 2.000 | 6.250 | T |
| L1L2, L4L5 | Bottom chord | 2.000 | 6.250 | T |
| L2L3, L3L4 | Bottom chord | 2.000 | 8.889 | T |
| U1U2, U4U5 | Top chord | 2.016 | −8.958 | C |
| U2U3, U3U4 | Top chord | 2.016 | −9.070 | C |
| L0U1, U5L6 | End post | 2.828 | −8.839 | C |
| U1L1, U5L5 | Vertical | 2.000 | 2.500 | T |
| U2L2, U4L4 | Vertical | 2.250 | −0.139 | C |
| U3L3 | Vertical | 2.500 | 2.250 | T |
| U1L2, U5L4 | Diagonal | 2.828 | 3.732 | T |
| U2L3, U4L3 | Diagonal | 3.010 | 0.167 | T |

### Stress, Buckling, and Section Selection

**Material:** I chose aluminum alloy 6061-T6 (E = 70 GPa, σ<sub>Y</sub> = 240 MPa, ρ = 2710 kg/m³) [1, Appendix C]. It is light, resists corrosion in an outdoor setting, and is widely stocked as both round tube and solid rod, so every member could be sized from standard 6061-T6 stock (extruded tube to ASTM B221) that can be ordered off the shelf [3].

**Failure checks:** Each member has to survive two possible failure modes with a factor of safety of at least 2.0. Every member must avoid yielding, and members in compression must also avoid buckling. Because every joint is pinned, each member's effective buckling length is simply its own length:

$$FS_Y = \frac{\sigma_Y A}{|F|} \geq 2 \qquad\qquad P_{cr} = \frac{\pi^2 E I}{L^2}, \quad FS_b = \frac{P_{cr}}{|F|} \geq 2$$

**Cross-section shape:** The two failure modes call for different shapes. Yielding depends only on cross-sectional area, so tension members, which cannot buckle, are solid round rods: the simplest section that provides a given area. Buckling instead depends on the second moment of area I, which grows with how far material sits from the member's center. A hollow tube places nearly all of its material at the outer edge, giving far more resistance to buckling per kilogram than a solid rod, so every compression member is a round tube. I limited tube walls to an outer-diameter-to-thickness ratio of D/t ≤ 30, since very thin walls can crumple locally, a failure mode outside the scope of this analysis.

**Sizing:** To keep the bridge practical to build, I grouped the members into five families, each made from a single standard size. For each group, I chose the lightest stock size that satisfied both checks for every member in it:

| Group | Section | A (mm²) | Max \|F\| (kN) | FS<sub>Y</sub> | FS<sub>b</sub> |
|---|---|---|---|---|---|
| Top chord | 2.00" OD × 0.125" tube | 475.0 | 9.070 (C) | 12.57 | **2.54** |
| End posts | 2.50" OD × 0.125" tube | 601.7 | 8.839 (C) | 16.34 | **2.68** |
| Verticals | 1.00" OD × 0.035" tube | 68.5 | 2.500 (T) | 6.57 | 5.06 |
| Bottom chord | 0.4375" diameter rod | 97.0 | 8.889 (T) | **2.62** | — |
| Diagonals | 0.25" diameter rod | 31.7 | 3.732 (T) | **2.04** | — |

*OD = outer diameter. Bold values mark the check that governs each group.*

The next lighter stock size fails in every group: a 1.75" × 0.125" top chord buckles at FS<sub>b</sub> = 1.65, 2.25" × 0.125" end posts at FS<sub>b</sub> = 1.92, a 3/8" bottom chord yields at FS<sub>Y</sub> = 1.92, and 3/16" diagonals at FS<sub>Y</sub> = 1.15. For the verticals, a 0.75" × 0.035" tube passes under the pedestrian load alone, but once the weight of the top chord is included, U2L2 buckles at FS<sub>b</sub> = 1.70. The table also shows the central tradeoff of the design: the compression members are stressed far below their yield strength, yet they are the heaviest members in the bridge, because buckling, not strength, determines their size.

### Deflection (Unit-Load Method)

To find how far the bridge sags at midspan, I used the unit-load method. A 1 N downward load is applied at L3, and the member forces it produces, $f_i$, are found with the same joint and section analysis used above. The midspan deflection is then

$$\Delta = \sum_i \frac{F_i\, f_i\, L_i}{A_i\, E}$$

where $F_i$ are the member forces under the real pedestrian load. Each term is the stretch or shortening of one member, $F_i L_i / (A_i E)$, weighted by $f_i$, which measures how strongly that member's change in length moves the midspan joint.

$$\Delta = 17.33\ \text{mm} \;<\; 25\ \text{mm}$$

The bridge meets the deflection limit with about 31% to spare. Most of the deflection comes from the bottom chord and the end diagonals, which are slender rods carrying substantial tension; the stiff compression tubes contribute comparatively little.

### Total Mass

| Group | Members per truss | Mass per truss (kg) |
|---|---|---|
| Bottom chord | 6 | 3.15 |
| Top chord | 4 | 10.38 |
| End posts | 2 | 9.22 |
| Verticals | 5 | 2.04 |
| Diagonals | 4 | 1.00 |
| **One truss** | 21 | **25.80** |
| **Both trusses** | 42 | **51.60** |

The compression tubes (top chord and end posts) make up about 76% of the total mass, even though they carry forces similar to the tension rods. This is the cost of resisting buckling, and it is why the design effort focused on keeping compression members short.

**Self-weight:** The brief requires the trusses' own weight to be included in the final check. Each truss weighs 0.253 kN, about 1.7% of the pedestrian load it carries. Because every result in this analysis scales linearly with load, I added the self-weight to the applied load and scaled the forces, stresses, and deflection accordingly. Every requirement is still met: the midspan deflection rises to 17.62 mm, the minimum buckling factor of safety becomes 2.49, and the diagonals become the governing members at FS<sub>Y</sub> = 2.003. Treating the self-weight as evenly distributed is slightly conservative for most members, since the heaviest members, the end posts, sit near the supports, where their weight has the least effect. The exception is the middle verticals, which carry the top chord's weight and so see slightly more compression than this estimate; they still have FS<sub>b</sub> above 4.

## Recommendations and Next Steps

This design considers many factors in sizing the trusses, but several steps remain before the bridge could actually be built.

1. **Add margin to the diagonals.** The diagonals finish at a factor of safety of 2.003, just barely above the minimum. Upsizing them from 1/4" to 5/16" rods raises their factor of safety to about 3.1 for roughly 1.1 kg more across both trusses. My design opted for the smaller option to satisfy the goal of minimizing weight, but I would recommend the latter if this bridge were to be made in practice.
2. **Design the connections.** The analysis assumes ideal pins, which greatly reduced the amount of analysis necessary for my design. In reality, the joints would use plates and bolts or pins, which need their own checks for bolt shear, bearing, and the stress concentration around each hole, where the net section is the weakest.
3. **Brace the top chord out of plane.** The buckling checks assume each compression member buckles within the plane of its truss. Without lateral bracing between the two trusses, the top chord could buckle sideways over a much longer length. Cross-bracing or rigid floor-beam connections would be necessary to hold it in place.
4. **Design the deck and floor beams.** The deck, which carries the pedestrian load to the bottom-chord joints, was outside the scope of this project and would add significant weight that the trusses must also carry.
5. **Check vibration.** Light bridges can be sensitive to the rhythm of walking. As such, I would recommend a check of the bridge's natural frequency against typical frequencies generated by foot traffic.

## References
1. F. P. Beer, E. R. Johnston, Jr., J. T. DeWolf, and D. F. Mazurek, *Statics and Mechanics of Materials*, 3rd ed. New York, NY, USA: McGraw Hill, 2020.
2. T. A. Comp and D. C. Jackson, "Trusses: A study by the Historic American Engineering Record," Historic American Engineering Record, National Park Service, Washington, DC, USA, HAER TI-1, Sheet 2 of 2, 1976. [Online]. Available: https://www.nps.gov/subjects/heritagedocumentation/upload/HAER-Truss-Poster_508.pdf [Accessed: Nov. 30, 2026].
3. Speedy Metals, "6061-T6 aluminum round tube," product catalog. [Online]. Available: https://speedymetals.com/information/material81.html [Accessed: Dec. 3, 2026].
4. "Using MathJax on a Github Page?," Stack Overflow, Dec. 2015. [Online]. Available: https://stackoverflow.com/questions/34347818/using-mathjax-on-a-github-page [Accessed: Nov. 29, 2026].
5. GitHub, Inc., "Basic writing and formatting syntax," *GitHub Docs*, 2026. [Online]. Available: https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax [Accessed: Nov. 29, 2026].
6. youandvern, "TrussAnalysis: Add semi-parallel roof truss geometry," GitHub repository, commit faa67f2, Jan. 14, 2025. [Online]. Available: https://github.com/youandvern/TrussAnalysis/commit/faa67f2e9c75e36e4560403ae8cca1ec4c30b8df
7. A. Bhargava, "ADS Python Tutorial-6: Parameter Sweep and Multi-Dimensional Data Plots," YouTube, [Jul. 2, 2025]. [Online Video]. Available: https://www.youtube.com/watch?v=1h2cSYfbs1c
8. tamaschque, "Writing a Numeric Solver in Python," YouTube, [Feb. 23, 2026]. [Online Video]. Available: https://www.youtube.com/watch?v=M_OOwhA2fY8 
9. The Industry Portal, "Python Day 168: Writing Data to CSV Files in Python," YouTube, [Aug. 24, 2026]. [Online Video]. Available: https://youtu.be/f7tc4nFPd_8
10. CodeAltus, "Matplotlib Tutorial 1: Line graphs in Python," YouTube, [Jan. 3, 2022]. [Online Video]. Available: https://youtu.be/9Nkgx06tgac

## Acknowledgements

Thank you to the ENGRD 2020 course staff for the project framework and the analysis methods it builds on. My use of GitHub's Markdown formatting (including MathJax for equation writing) was made possible by several online guides [4], [5]. I verified every result used in the final design by hand using Google Sheets. The spreadsheet is linked in [Detailed Analysis](#detailed-analysis). Additionally, I used Goodnotes for the hand-drawn diagrams in figures 1, 4, and 5, which allowed for much cleaner drawings.

A majority of my time spent on this project was in developing the parametric Python script, for which I used my knowledge of computing developed through courses I have taken at Cornell (CS 1112, PHYS 1110, and CEE 3102). I also followed several online sources as supplements for where my coding knowledge was lacking. For general approach to writing the script, including the parameter sweep, solver, and truss analysis, I used the cited references in [6], [7], and [8] as guidelines. For outputting CSV files and using matplotlib to create line graphs, I followed informations provided by the links cited in references [8] and [9].