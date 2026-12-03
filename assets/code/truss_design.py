"""
Parametric design study for a 12 m pedestrian truss bridge (ENGRD 2020 Portfolio Project).
For each design candidate (layout, panel count, height profile, material), this script does the following:
1. builds the truss geometry
2. finds the reactions, then solves all member forces by the method of joints, one joint at a time
3. sizes each member group with the lightest catalog section that passes yield (and buckling) at FS >= 2
4. adds member self-weight to the joint loads and repeats until the sizes stop changing
5. checks midspan deflection with the unit-load method and upsizes groups if it exceeds 25 mm
6. reports the total mass of both trusses
"""
import numpy as np
import matplotlib.pyplot as plt

# -----Constraints & Material Properties-----

span = 12.0
load_per_truss = 15e3
fs_req = 2.0
max_deflection = 0.025
g = 9.81
inch = 0.0254

# Properties pulled from:
# Beer et al., Statics and Mechanics of Materials, 3rd ed., Appendix C (aluminum, steel)
# ENGRD 2020 diving-board activity table (fiberglass, polycarbonate)
materials = {
    'Aluminum 6061-T6':dict(E=70e9, sY=240e6, rho=2710),
    'Structural steel':dict(E=200e9, sY=250e6, rho=7860),
    'Fiberglass':dict(E=70e9, sY=210e6, rho=2600),
    'Polycarbonate':dict(E=2.4e9, sY=62e6, rho=1200)
}

# -----Cross-Sections-----
IDEAL_TUBES = [(0.75, 0.065), (1.0, .065), (1.0, .083), (1.25, .065), (1.25, .083),
               (1.5, .065), (1.5, .083), (1.5, .120), (1.75, .065), (1.75, .083),
               (1.75, .120), (2.0, .065), (2.0, .083), (2.0, .120), (2.25, .083),
               (2.25, .120), (2.5, .083), (2.5, .120), (3.0, .120), (3.0, .188)]

# 6061-T6 round tube stocked by Speedy Metals
STOCK_TUBES = [(.75, .035), (.75, .049), (.75, .065), (.75, .083), (.75, .125),
               (1, .035), (1, .049), (1, .058), (1, .065), (1, .083), (1, .125), (1, .25),
               (1.25, .065), (1.25, .083), (1.25, .12), (1.25, .25), (1.5, .065), (1.5, .125),
               (1.75, .125), (1.75, .25), (2, .065), (2, .125), (2, .25), (2.25, .125),
               (2.25, .25), (2.5, .125), (2.5, .25), (2.75, .125), (2.75, .25),
               (3, .125), (3, .25)]

RODS = [0.25, 0.3125, 0.375, 0.4375, 0.5, 0.5625, 0.625, 0.75, 0.875, 1.0]
MAX_D_OVER_T = 30 # thin-wall limit

def tube(od_in, wall_in):
    D, t = od_in * inch, wall_in * inch
    d = D - 2 * t
    return dict(label=f'{od_in:g}" OD x {wall_in:.3f}" tube',
                A = np.pi / 4 * (D**2 - d**2), I = np.pi / 64 * (D**4 - d**4))

def rod(dia_in):
    D = dia_in * inch
    return dict(label=f'{dia_in:g}" dia. rod', A = np.pi / 4 * D**2, I = np.pi / 64 * D**4)

def sort_by_area(sections):
    remaining = list(sections)
    ordered = []
    while len(remaining) > 0:
        smallest = remaining[0]
        for s in remaining:
            if s['A'] < smallest['A']:
                smallest = s
        ordered.append(smallest)
        remaining.remove(smallest)
    return ordered

def build_catalog(tube_list):
    """
    Returns (tubes, rods), each sorted from lightest (smallest cross-sectional area) to heaviest.
    """
    tubes = []
    for t in tube_list:
        if t[0] / t[1] <= MAX_D_OVER_T:
            tubes.append(tube(t[0], t[1]))
    rods = []
    for d in RODS:
        rods.append(rod(d))
    return sort_by_area(tubes), sort_by_area(rods)

#-----Geometry-----

def geometry(layout, n, heights):
    """
    returns (nodes, members, groups).
    nodes: 2D array of joint coordinates, where bottom joints L0...Ln are rows 0...n.
    members: list of (i, j) pairs, detailing the two joints each member connects.
    groups: list of group names, one per member
    For Pratt, Howe, and Parker, top joints U1...U(n - 1) sit above L1...L(n - 1) at the given heights.
    For Warren, top joints sit above the panel midpoints at heights[0].
    """
    p = span / n
    nodes = []
    for i in range(n+1):
        nodes.append((i * p, 0.0))
    members = []
    groups = []

    for i in range(n):
        members.append((i, i + 1))
        groups.append('bottom chord')

    if layout == 'Pratt' or layout == 'Howe' or layout == 'Parker':
        top = {}

        for i in range(1, n):
            top[i] = len(nodes)
            nodes.append((i * p, heights[i - 1]))
        for i in range(1, n - 1):
            members.append((top[i], top[i + 1]))
            groups.append('top chord')
        members.append((0, top[1]))
        groups.append('end post')
        members.append((n, top[n - 1]))
        groups.append('end post')
        for i in range(1, n):
            members.append((top[i], i))
            groups.append('vertical')
        mid = n // 2
        for i in range(1, n - 1):
            left = i < mid
            if layout == 'Howe':
                left = not left
            if left:
                members.append((top[i], i + 1))
            else:
                members.append((i, top[i + 1]))
            groups.append('diagonal')
    elif layout == 'Warren':
        top = {}
        for i in range(n):
            top[i] = len(nodes)
            nodes.append(((i + 0.5) * p, heights[0]))
        for i in range(n - 1):
            members.append((top[i], top[i + 1]))
            groups.append('top chord')
        for i in range(n):
            members.append((i, top[i]))
            if i == 0:
                groups.append('end post')
            else:
                groups.append('diagonal')
            members.append((top[i], i + 1))
            if i == n - 1:
                groups.append('end post')
            else:
                groups.append('diagonal')
    return np.array(nodes), members, groups

def lengths(nodes, members):
    L = np.zeros(len(members))
    for k in range(len(members)):
        i, j = members[k]
        L[k] = np.sqrt((nodes[j][0] - nodes[i][0])**2 + (nodes[j][1] - nodes[i][1])**2)
    return L

#-----Method of Joints-----
def solve_forces(nodes, members, loads):
    """
    Solves sum Fx = 0 and sum Fy = 0 at every joint.
    loads: dictionary {joint number: (Fx, Fy)} in Newtons
    Returns (forces, reactions): member forces (tension positive) and [Ax, Ay, By].
    """
    nn = len(nodes)
    nm = len(members)
    roller = 0
    for k in range(nn):
        if nodes[k][1] == 0 and nodes[k][0] > nodes[roller][0]:
            roller = k

    if 2 * nn != nm + 3:                     # m + r = 2j, with r = 3
        print('Warning: truss is not statically determinate (m + r != 2j)')

    # external load on each joint
    Px = np.zeros(nn)
    Py = np.zeros(nn)
    for joint in loads:
        Px[joint] = Px[joint] + loads[joint][0]
        Py[joint] = Py[joint] + loads[joint][1]

    # reactions from equilibrium of the whole truss (pin at L0, roller at Ln)
    moment = 0.0                             # sum of moments of the loads about L0 (CCW +)
    for k in range(nn):
        moment = moment + nodes[k][0] * Py[k] - nodes[k][1] * Px[k]
    By = -moment / nodes[roller][0]          # sum M about L0 = 0
    Ax = -np.sum(Px)                         # sum Fx = 0
    Ay = -np.sum(Py) - By                    # sum Fy = 0

    # from here on, treat the reactions as known loads on their joints
    Px[0] = Px[0] + Ax
    Py[0] = Py[0] + Ay
    Py[roller] = Py[roller] + By

    attached = []                            # attached[J] = member numbers that meet at joint J
    for J in range(nn):
        attached.append([])
    for k in range(nm):
        i, j = members[k]
        attached[i].append(k)
        attached[j].append(k)

    forces = np.zeros(nm)
    solved = [False] * nm
    remaining = nm

    # method of joints: keep sweeping the joints, and solve any joint with at most two unknowns
    while remaining > 0:
        progress = False
        for J in range(nn):
            sx = Px[J]                       # known forces on joint J so far
            sy = Py[J]
            unknown = []                     # (member number, cos, sin) for each unknown member
            for k in attached[J]:
                i, j = members[k]
                if i == J:
                    other = j
                else:
                    other = i
                dx = nodes[other][0] - nodes[J][0]
                dy = nodes[other][1] - nodes[J][1]
                Lk = np.sqrt(dx**2 + dy**2)
                ux = dx / Lk                 # tension pulls joint J toward the other end
                uy = dy / Lk
                if solved[k]:
                    sx = sx + forces[k] * ux
                    sy = sy + forces[k] * uy
                else:
                    unknown.append((k, ux, uy))

            if len(unknown) == 2:
                # F1*u1 + F2*u2 = -(sx, sy), solved by Cramer's rule
                (k1, ux1, uy1) = unknown[0]
                (k2, ux2, uy2) = unknown[1]
                det = ux1 * uy2 - ux2 * uy1
                if abs(det) > 1e-9:          # skip if the two unknowns are collinear
                    forces[k1] = (-sx * uy2 + ux2 * sy) / det
                    forces[k2] = (-ux1 * sy + sx * uy1) / det
                    solved[k1] = True
                    solved[k2] = True
                    remaining = remaining - 2
                    progress = True
            elif len(unknown) == 1:
                (k1, ux1, uy1) = unknown[0]
                if abs(ux1) > abs(uy1):      # use whichever equation the member shows up in more
                    forces[k1] = -sx / ux1
                else:
                    forces[k1] = -sy / uy1
                solved[k1] = True
                remaining = remaining - 1
                progress = True

        if not progress:                     # every joint still has 3 or more unknowns
            print('Warning: could not finish the method of joints')
            remaining = 0

    reactions = np.array([Ax, Ay, By])
    return forces, reactions

#-----Checks Used by design()-----

def passes(section, F, Lk, m, buckling):
    """
    Returns: True if the section survives force F (N) in a member of length Lk (m), else False.
    m: dictionary of material properties (E, sY, rho)
    buckling: True to also check Euler buckling for members in compression
    """
    if m['sY'] * section['A'] / max(abs(F), 1e-9) < fs_req:
        return False
    if buckling and F < 0:
        P_cr = np.pi**2 * m['E'] * section['I'] / Lk**2
        if P_cr / abs(F) < fs_req:
            return False
    return True

def lightest_passing(options, member_list, F, L, m, buckling):
    """
    Returns: the first (lightest) section in options that passes for every member in
    member_list, or None if none of them pass.
    """
    found = None
    i = 0
    while found is None and i < len(options):
        ok = True
        for k in member_list:
            if not passes(options[i], F[k], L[k], m, buckling):
                ok = False
        if ok:
            found = options[i]
        i = i + 1
    return found

def position(section, options):
    """Returns: the index of section in the list options (matched by label), or -1."""
    where = -1
    for i in range(len(options)):
        if options[i]['label'] == section['label']:
            where = i
    return where

def areas(sections, groups):
    """Returns: array of cross-sectional areas, one per member."""
    A = np.zeros(len(groups))
    for k in range(len(groups)):
        A[k] = sections[groups[k]]['A']
    return A

def analyze(sections, nodes, members, groups, L, ped, m, n):
    """
    Returns (forces, midspan deflection, member weights) for one set of sections.
    ped: pedestrian joint loads, dictionary {joint number: (Fx, Fy)}
    """
    A = areas(sections, groups)
    W = m['rho'] * g * A * L                 # member weights (N)

    loads = {}                               # pedestrian loads plus self-weight
    for k in range(len(nodes)):
        loads[k] = [0.0, 0.0]
    for k in ped:
        loads[k][1] = loads[k][1] + ped[k][1]
    for k in range(len(members)):            # half of each member's weight to each end joint
        i, j = members[k]
        loads[i][1] = loads[i][1] - W[k] / 2
        loads[j][1] = loads[j][1] - W[k] / 2
    F, R = solve_forces(nodes, members, loads)

    unit = {n // 2: (0.0, -1.0)}             # 1 N down at midspan
    f, R_unit = solve_forces(nodes, members, unit)
    delta = np.sum(F * f * L / (A * m['E']))
    return F, delta, W

#-----Sizing One Design-----

def design(layout, n, heights, material='Aluminum 6061-T6', tube_list=IDEAL_TUBES, buckling=True):
    """
    Sizes one design candidate.
    Returns: a dictionary of results, or None if no catalog size works.
    """
    m = materials[material]
    tubes, rods = build_catalog(tube_list)
    nodes, members, groups = geometry(layout, n, heights)
    L = lengths(nodes, members)
    nm = len(members)

    # pedestrian load as joint loads on the bottom chord (the end joints get half shares)
    ped = {}
    for k in range(n + 1):
        if k == 0 or k == n:
            ped[k] = (0.0, -load_per_truss / n / 2)
        else:
            ped[k] = (0.0, -load_per_truss / n)

    F0, R0 = solve_forces(nodes, members, ped)

    # Warren diagonals carry both tension and compression, so split them into two groups
    if layout == 'Warren':
        for k in range(nm):
            if groups[k] == 'diagonal':
                if F0[k] < 0:
                    groups[k] = 'diagonal (C)'
                else:
                    groups[k] = 'diagonal (T)'

    names = []                               # each group name once, in order
    for grp in groups:
        if grp not in names:
            names.append(grp)

    members_in = {}                          # members_in[name] = member numbers in that group
    for name in names:
        members_in[name] = []
        for k in range(nm):
            if groups[k] == name:
                members_in[name].append(k)

    # compression groups use tubes, tension-only groups use rods
    choices = {}
    for name in names:
        has_compression = False
        for k in members_in[name]:
            if F0[k] < -1e-6:
                has_compression = True
        if not buckling:                     # yield only: any section with enough area works
            choices[name] = sort_by_area(tubes + rods)
        elif has_compression:
            choices[name] = tubes
        else:
            choices[name] = rods

    # size every group; repeat with self-weight until the sizes stop changing
    sections = {}
    for name in names:
        sections[name] = choices[name][0]

    repeat = 0
    unchanged = False
    while repeat < 20 and not unchanged:
        F, delta, W = analyze(sections, nodes, members, groups, L, ped, m, n)
        new = {}
        for name in names:
            new[name] = lightest_passing(choices[name], members_in[name], F, L, m, buckling)
            if new[name] is None:
                return None
        unchanged = True
        for name in names:
            if new[name]['label'] != sections[name]['label']:
                unchanged = False
        if not unchanged:
            sections = new
        repeat = repeat + 1

    # too much deflection: upsize the group that removes the most deflection per kg added
    while delta > max_deflection:
        best_gain = None
        best_sections = None
        for name in names:
            i = position(sections[name], choices[name])
            if i + 1 < len(choices[name]):
                trial = {}                   # copy of sections, then swap in the next size up
                for key in sections:
                    trial[key] = sections[key]
                trial[name] = choices[name][i + 1]
                F_t, delta_t, W_t = analyze(trial, nodes, members, groups, L, ped, m, n)
                gain = (delta - delta_t) / max(np.sum(W_t) - np.sum(W), 1e-9)
                if best_gain is None or gain > best_gain:
                    best_gain = gain
                    best_sections = trial
        if best_sections is None:
            return None
        sections = best_sections
        F, delta, W = analyze(sections, nodes, members, groups, L, ped, m, n)

    # smallest factors of safety in the final design (best-so-far)
    A = areas(sections, groups)
    min_fs_yield = np.inf
    min_fs_buckling = np.inf
    for k in range(nm):
        fs_y = m['sY'] * A[k] / abs(F[k])
        if fs_y < min_fs_yield:
            min_fs_yield = fs_y
        if buckling and F[k] < 0:
            P_cr = np.pi**2 * m['E'] * sections[groups[k]]['I'] / L[k]**2
            if P_cr / abs(F[k]) < min_fs_buckling:
                min_fs_buckling = P_cr / abs(F[k])

    labels = {}
    for name in names:
        labels[name] = sections[name]['label']

    return dict(layout=layout, panels=n, heights=heights, material=material,
                mass_kg=2 * np.sum(W) / g, deflection_mm=delta * 1e3,
                min_fs_yield=min_fs_yield, min_fs_buckling=min_fs_buckling,
                sections=labels)

#-----Searching Heights-----

def profiles(layout, n):
    """Returns: list of candidate height lists, one height per top joint."""
    out = []
    if layout == 'Parker':                   # straight-line rise from end height to midspan height
        c = n / 2
        for h_end in [2.0, 2.25, 2.5]:
            h_mid = h_end + 0.25
            while h_mid <= 3.0:
                hs = []
                for i in range(1, n):
                    hs.append(h_end + (h_mid - h_end) * (1 - abs(i - c) / (c - 1)))
                out.append(hs)
                h_mid = h_mid + 0.25
    else:
        for h in [2.0, 2.25, 2.5, 2.75, 3.0]:
            out.append([h] * (n - 1))
    return out

def best(layout, n, material='Aluminum 6061-T6', tube_list=IDEAL_TUBES, buckling=True):
    """Returns: the lightest passing design over all height profiles, or None."""
    lightest = None
    for hs in profiles(layout, n):
        r = design(layout, n, hs, material, tube_list, buckling)
        if r is not None:
            if lightest is None or r['mass_kg'] < lightest['mass_kg']:
                lightest = r
    return lightest

def height_label(r):
    """Returns: the height (or height range) of design r as a string, in m."""
    h = r['heights']
    if min(h) == max(h):
        return f'{min(h):.2f}'
    return f'{min(h):.2f}-{max(h):.2f}'

#-----Design Study-----

def main():
    layouts = ['Pratt', 'Howe', 'Warren', 'Parker']
    panel_counts = [4, 6, 8, 10, 12]
    rows = []                                # rows for the CSV file

    print('Iteration 1: yield only (Pratt)')
    lightest = None
    for n in panel_counts:
        r = best('Pratt', n, buckling=False)
        if lightest is None or r['mass_kg'] < lightest['mass_kg']:
            lightest = r
    print(f"  {lightest['panels']} panels, h = {height_label(lightest)} m, {lightest['mass_kg']:.1f} kg")
    rows.append(['1 yield only', 'Pratt', lightest['panels'], height_label(lightest),
                 lightest['material'], round(lightest['mass_kg'], 2)])

    print('Iterations 2-3: layout x panel count')
    table = {}                               # table[layout] = list of best masses, one per panel count
    for lay in layouts:
        table[lay] = []
        for n in panel_counts:
            r = best(lay, n)
            table[lay].append(r['mass_kg'])
            rows.append(['2-3 layout x panels', lay, n, height_label(r), r['material'],
                         round(r['mass_kg'], 2)])
    for b in range(len(panel_counts)):
        count = str(panel_counts[b])
        if panel_counts[b] < 10:             # line up the one-digit counts with the two-digit ones
            count = ' ' + count
        line = '  ' + count + ' panels:'
        gap = ' '                            # one space after "panels:", two between layouts
        for lay in layouts:
            line = line + gap + f'{lay} {table[lay][b]:.1f}'
            gap = '  '
        print(line)

    print('Iteration 4: materials (Parker, 6 panels)')
    for mat in materials:
        r = best('Parker', 6, material=mat)
        if r is None:
            print(f'  {mat}: no size works')
        else:
            print(f"  {mat}: {r['mass_kg']:.1f} kg")
            rows.append(['4 material', 'Parker', 6, height_label(r), mat, round(r['mass_kg'], 2)])

    print('Iteration 5: stock sizes')
    final = design('Parker', 6, [2.0, 2.25, 2.5, 2.25, 2.0], tube_list=STOCK_TUBES)
    print(f"  {final['mass_kg']:.2f} kg, {final['deflection_mm']:.2f} mm, "
          f"FS yield {final['min_fs_yield']:.2f}, FS buckling {final['min_fs_buckling']:.2f}")
    for name in final['sections']:
        print(f"    {name}: {final['sections'][name]}")
    rows.append(['5 stock sizes', 'Parker', 6, height_label(final), final['material'],
                 round(final['mass_kg'], 2)])

    # results/ folder must already exist next to this script
    with open('results/iterations.csv', 'w') as file:
        file.write('iteration,layout,panels,height_m,material,mass_kg\n')
        for row in rows:
            line = str(row[0])
            for item in row[1:]:
                line = line + ',' + str(item)
            file.write(line + '\n')

    plt.figure(figsize=(7, 4.2))
    markers = ['o', 's', 'd', '^']
    for a in range(len(layouts)):
        plt.plot(panel_counts, table[layouts[a]], marker=markers[a], linewidth=2, label=layouts[a])
    plt.xlabel('Number of panels')
    plt.ylabel('Mass of both trusses (kg)')
    plt.xticks(panel_counts)
    plt.grid(alpha=0.3)
    plt.legend(frameon=False)
    plt.tight_layout()
    plt.savefig('results/mass_vs_panels.png', dpi=200)
    print('Saved results/iterations.csv and results/mass_vs_panels.png')

if __name__ == '__main__':
    main()