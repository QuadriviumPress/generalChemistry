"""Redrawn versions of source figures that contained errors."""
from lib import arrow, curve_arrow, line, path, svg, text, INK

FIGS = {}


def fig(fid, name):
    def deco(fn):
        FIGS[fid] = (name, fn)
        return fn
    return deco


def eq_arrow_left(x1, x2, y):
    """Equilibrium half-arrows with the longer arrow pointing left (reactants favored)."""
    mid = (x1 + x2) / 2
    return (path(f'M{mid - 17:g},{y - 4} H{mid + 17:g} l-8,-5', sw=1.8) +
            path(f'M{x2},{y + 4} H{x1} l8,5', sw=1.8))


def equilibrium(left, right, title, desc):
    b = text(330, 46, left, 24, anchor='end') + eq_arrow_left(346, 414, 38)
    b += text(430, 46, right, 24, anchor='start')
    return svg(760, 76, title, desc, b)


@fig('FR068', 'fig-16-06-sulfate-water.svg')
def sulfate_water():
    return equilibrium('SO_4^{2−}(aq)  +  H_2O(l)', 'HSO_4^−(aq)  +  OH^−(aq)',
                       'Reaction of sulfate ion with water',
                       'Chemical equilibrium: SO₄²⁻(aq) + H₂O(l) ⇌ HSO₄⁻(aq) + OH⁻(aq). The longer arrow points '
                       'left, toward the reactants.')


@fig('FR069', 'fig-16-07-hydrogen-sulfate-water.svg')
def hydrogen_sulfate_water():
    return equilibrium('HSO_4^−(aq)  +  H_2O(l)', 'H_2SO_4(aq)  +  OH^−(aq)',
                       'Reaction of hydrogen sulfate ion with water',
                       'Chemical equilibrium: HSO₄⁻(aq) + H₂O(l) ⇌ H₂SO₄(aq) + OH⁻(aq). The longer arrow points '
                       'left, toward the reactants.')


@fig('FR070', 'fig-19-04-cell-diagram.svg')
def cell_diagram():
    y = 126
    b = text(140, y, 'Zn(s)', 24, anchor='end') + text(247, y, 'Zn^{2+}(aq, 1 M)', 24)
    b += text(457, y, 'Cu^{2+}(aq, 1 M)', 24) + text(564, y, 'Cu(s)', 24, anchor='start')
    for x in (152, 348, 356, 552):
        b += line(x, y - 22, x, y + 8, INK, 2)
    b += text(100, 34, 'phase boundary', 16) + curve_arrow(142, 44, 154, 64, 152, 96, width=1.5)
    b += text(352, 22, 'two phase boundaries', 16) + arrow(352, 34, 352, 96, width=1.5)
    b += text(604, 34, 'phase boundary', 16) + curve_arrow(562, 44, 550, 64, 552, 96, width=1.5)
    b += text(110, 166, 'anode', 16, weight='bold') + text(352, 166, 'salt bridge', 16, weight='bold')
    b += text(594, 166, 'cathode', 16, weight='bold')
    return svg(704, 184, 'Cell diagram for the Zn/Cu cell',
               'Cell diagram: Zn(s) | Zn²⁺(aq, 1 M) || Cu²⁺(aq, 1 M) | Cu(s). Zinc is the anode and copper the '
               'cathode. Each single line marks a phase boundary, and the double line marks the salt bridge with '
               'its two phase boundaries.', b)
