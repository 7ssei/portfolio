---
layout: project
title: Lightweight Pedestrian Truss Bridge Design
description: A 12 m pedestrian truss bridge designed for minimum weight under strength, buckling, and deflection limits.
technologies:
  - Python
  - Truss Analysis
  - Euler Buckling
  - Unit-load Method
  - Autodesk Fusion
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
## Design Objectives and Requirements
A lightweight pedestrian bridge over a 12 m gorge in Ithaca, using the least material while carrying people safely.

**Requirements**:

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
- Through truss: the deck hangs from the bottom-chord joints, so each truss gets 15 kN as joint loads.
- Each member's weight is split equally between its two end joints.
- Ideal pins, so the effective buckling length equals the member length.
- Compression members are round tubes, and tension members are solid round rods.
- The deck, floor beams, lateral bracing, and connections are outside the scope.
- The required factor of safety (2.0) is applied to both yielding and buckling.

## Concept Selection
**Truss Type Selection**:
There are dozens of historical truss forms to choose from (the HAER catalog lists over 30). Using the project's constraints, I managed to narrow them down to four candidates. Curved-chord types (such as bowstring and lenticular trusses) were excluded because every member must be straight. Types that rely on crossed or overlapping diagonals (such as double-intersection Pratt/Warren and the Town lattice) were excluded because they are statically indeterminate and their member forces can't be found by equilibrium alone. Subdivided types meant for long spans (Baltimore, Pennsylvania, K-truss, etc.) add many members and joints that only pay off at spans far beyond our scope of 12 m. That left three classic parallel-chord layouts (being Pratt, Howe, and Warren), which differ only in how the web members split tension and compression. This allowed me to make a direct comparison of that choice, plus the Parker, which is a Pratt with a polygonal top chord. I included the Parker because its depth can follow the bending moment, which peaks at midspan, while staying within the height bounds of 2–3 m.

**Structural Behavior**:
When placed under the described pedestrian load, the bridge sags like a beam, so the top chord is always in compression and the bottom chord in tension. As such, the layouts differ in how the web members (diagonals and verticals) carry the load between them. Each candidate was redrawn at this bridge's geometry, using sketches from the HAER catalog and chapter 6 of the F. P. Beer textbook as references [1, Fig. 6.4], [2].

![Pratt, Howe, Warren, and Parker trusses with members colored by tension and compression]({{'/assets/images/truss-sketches.jpg' | relative_url}})
*Figure 1. Candidate truss layouts at this bridge's geometry (12 m span, 6 panels of 2 m). Blue = tension, Red = compression, dashed = zero-force.*

**Layout Analysis**:

| Layout | Diagonals | Verticals | Members | Fit for this design |
|---|---|---|---|---|
| **Pratt** | Tension | Mostly compression | 21 | Good |
| **Howe** | Compression | Tension | 21 | Poor |
| **Warren** | Alternate T/C | None | 23 | Fair |
| **Parker** | Tension | Mixed T/C | 21 | Best |

*In the Pratt, the end verticals are in tension and the center vertical is zero-force; in the Parker, the end and center verticals are in tension while members U2L2 and U4L4 are in compression.*

**Reasoning**:
Compression members fail by buckling, and their buckling load drops with the square of their length; tension members only need enough area to avoid yielding. Layouts that put the longest members in tension should therefore be the lightest. The Pratt and Parker do this and were carried forward, while the Howe and Warren were kept as comparisons in the design iterations.

## Design Approach
Test: $$\sigma = \frac{F}{A}$$
## Design Iterations
## Final Design
## Detailed Analysis
### Free-body Diagrams
### Support Reactions
### Member Forces
### Stress, Buckling, and Section Selection
### Deflection (Unit-Load Method)
### Total Mass
## Recommendations and Next Steps
## References
1. F. P. Beer, E. R. Johnston, Jr., J. T. DeWolf, and D. F. Mazurek, *Statics and Mechanics of Materials*, 3rd ed. New York, NY, USA: McGraw Hill, 2020.
2. T. A. Comp and D. C. Jackson, "Trusses: A study by the Historic American Engineering Record," Historic American Engineering Record, National Park Service, Washington, DC, USA, HAER TI-1, Sheet 2 of 2, 1976. [Online]. Available: https://www.nps.gov/subjects/heritagedocumentation/upload/HAER-Truss-Poster_508.pdf [Accessed: Nov. 30, 2026].

## Acknowledgements