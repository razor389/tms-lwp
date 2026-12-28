"""Offline checks for the lower regularity investigation. No proof certification."""

from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import isqrt, sqrt
from pathlib import Path
from xml.etree.ElementTree import fromstring
import re
import tomllib

ROOT = Path(__file__).resolve().parents[1]
SHARED = ROOT.parent


def require(ok, detail):
    if not ok:
        raise SystemExit(f"FAIL  {detail}")


def read(path):
    require(path.is_file(), f"missing {path}")
    return path.read_text(encoding="utf-8")


def markdown_targets(source):
    # Paired display delimiters on their own lines enclose formulas such
    # as W[b](x) in B2-05. Keep prose links on either side of each display.
    prose = re.sub(r"(?ms)^[ \t]*\$\$[ \t]*\n.*?^[ \t]*\$\$[ \t]*$", "", source)
    # Reports also use TeX display delimiters. An evaluated bracket in
    # such a display can look like a Markdown link to a scaled variable.
    prose = re.sub(r"(?ms)^[ \t]*\\\[[ \t]*\n.*?^[ \t]*\\\][ \t]*$", "", prose)
    # A paired inline expression may contain S[G](T,e_0). Keep adjacent
    # links, links with math in the title and unpaired skill names.
    prose = re.sub(r"(?<![\\$])\$(?![\s$])(?:\\[^\n]|[^\\$\n])+(?<!\s)\$(?![\w$])",
                   "", prose)
    return re.findall(r"\]\(([^)\s]+)\)", prose)


def documents():
    sample = "[left](a.md)\n  $$\n  W[b](x)\n  $$\n[right](b.md#test)"
    require(markdown_targets(sample) == ["a.md", "b.md#test"], "display math in Markdown")
    sample = "[left](a.md)\n\\[\n  \\big[G\\big](z/\\eta)\n\\]\n[right](b.md#test)"
    require(markdown_targets(sample) == ["a.md", "b.md#test"], "TeX display in Markdown")
    sample = "\\[\n[visible](c.md)"
    require(markdown_targets(sample) == ["c.md"], "unpaired TeX display in Markdown")
    sample = r"$tms-session [a](a.md) $\int S[G](T,e_0)\,dx$ [the $TT^*$ test](b.md)"
    require(markdown_targets(sample) == ["a.md", "b.md"], "inline math in Markdown")
    state = read(ROOT / "STATE.md")
    active = re.search(r"\*\*Active card\*\*[^\n]*\]\((work/[\w.-]+\.md)\)", state)
    require(active, "STATE.md needs a linked active card in work/")
    require(read(ROOT / active[1]).strip(), "empty active card")
    for name in ("AGENTS.md", "README.md", "notes/notation.md",
                 "notes/dependencies.md", "notes/regularity.md", "work/L0.md"):
        require(read(ROOT / name).strip(), f"empty {name}")
    for name in ("STATE.md", "notes/dependencies.md"):
        page = ROOT / name
        targets = {(page.parent / link).resolve() for link in markdown_targets(read(page))
                   if re.fullmatch(r"(?:\.\./)?work/M0\.(?:B[12]|D)\.md", link)}
        for card in ("M0.B1.md", "M0.B2.md", "M0.D.md"):
            require(ROOT / "work" / card in targets, f"{name} missing endpoint card {card}")
    links = 0
    for path in ROOT.rglob("*.md"):
        for target in markdown_targets(read(path)):
            name = target.partition("#")[0]
            if name and not name.startswith(("https://", "http://", "mailto:")):
                require((path.parent / name).is_file(), f"{path.name} -> {name}")
                links += 1
    print(f"PASS  {active[1]} and {links} local links")


def workflows():
    names = set(re.findall(r"\$((?:tms|krs)-[a-z-]+)", read(ROOT / "AGENTS.md")))
    require("tms-session" in names, "missing session workflow")
    for name in names:
        skill = read(SHARED / ".agents" / "skills" / name / "SKILL.md")
        require(f"name: {name}\n" in skill, f"skill binding for {name}")
    roles = ("geometer", "energy", "referee", "analyst", "optician", "librarian")
    for name in roles:
        role = tomllib.loads(read(SHARED / ".codex" / "agents" / f"{name}.toml"))
        require(role["name"] == name, f"role binding for {name}")
        used = re.findall(r"\.agents/skills/([\w-]+)/SKILL\.md", role["developer_instructions"])
        require(used and set(used) <= names, f"missing workflow for {name}")
    print(f"PASS  {len(roles)} parent roles and {len(names)} shared workflows")


def locators():
    labels = {
        "frame": ("projectstep", "gramframe"),
        "reconstruction": ("reconnorm",),
        "source": ("srcslots", "srcapprox"),
        "translations": ("trbounds",),
    }
    card = read(ROOT / "work" / "L0.md")
    for chapter, keys in labels.items():
        tex = read(SHARED / "tms-2d" / "tex" / f"{chapter}.tex")
        for key in keys:
            label = "eq:" + key
            require(label in card and tex.count(r"\label{" + label + "}") == 1, label)
    print("PASS  L0 equation locators in the two-dimensional draft")


def powers():
    # Compare the Hessian minor on a rescaled slice with the recorded power.
    for s in (F(8, 3), F(27, 10), F(11, 4)):
        gamma = s - 2
        exponent = 2 * (F(3, 2) - s + 2) - F(3, 2)
        require(exponent == F(3, 2) - 2 * gamma, "curvature scale")
        require((exponent > 0) == (s < F(11, 4)), "slice threshold")
    # Old interval count only. No choice of optical weight is imposed on L0.
    for sigma in (F(1, 2), F(3, 5), F(11, 18)):
        beta = 1 / (1 + sigma)
        alpha = (1 - sigma) * beta
        require(alpha == 1 - 2 * sigma * beta == 2 * beta - 1, "interval scales")
    sigma = (sqrt(73) - 1) / 12
    alpha = (1 - sigma) / (1 + sigma)
    slope = sigma + alpha / 2
    form = 2 / 3 + alpha / 3
    require(abs(slope - form) < 1e-12, "old absolute sum balance")
    require(abs(2 + slope - (25 - sqrt(73)) / 6) < 1e-12, "old height order")
    print("PASS  slice scaling and conditional interval count")


def l0_powers():
    # Logarithms base two. Inputs n <= m can both exceed the output k.
    for gamma in (F(3, 5), F(2, 3), F(7, 10), F(3, 4)):
        delta = gamma - F(1, 2)
        for k, n, m in ((0, 1, 1), (0, 6, 19), (4, 2, 21), (5, 5, 5)):
            cost = F(3 * k, 2) + F(n, 2) - gamma * m
            require(cost == F(3 * k, 2) - delta * m - F(m - n, 2), "L0-04 (4)")
            require(cost <= (2 - gamma) * k, "L0-02 (E6)")
        # theta = 2**(-h). At separation h both branches cost theta**gamma.
        for h in (0, F(3, 2), 17):
            for v in (-8, 0, h, h + 1, h + 12):
                cost = min(-h + (1 - gamma) * v, -gamma * v)
                tail = (1 - gamma) * (v - h) if v <= h else -gamma * (v - h)
                require(cost == -gamma * h + tail and tail <= 0, "L0-04 (8)")
        # E14 after division by lambda. The test has d=eta/lambda,
        # M=lambda**a, so the mean term divided by lambda scales as M^2/lambda^3.
        a = F(5, 2) / (1 + gamma)
        excess = (3 - 2 * gamma) / (1 + gamma) - 1
        require(2 * a - 3 == excess, "L0 zero time tilt test")
        require((excess <= 0) == (gamma >= F(2, 3)), "L0 auxiliary threshold")
    print("PASS  L0 low output, translation weights and zero time tilt powers")


def l1_current():
    # L1-01 (C8)-(C9) on p=(1,3/4,0,0) with q=(a,b,c,d)/80.
    # A and z are 1200 times the affine part and the volume density.
    roots = 0
    for a, b, c, d in product(range(-3, 4), repeat=4):
        A = 1200 - 16 * a + 9 * b
        spatial = b*b + c*c + d*d
        z2 = A*A + 400 * (spatial - a*a)
        P = 1600 + 12 * (a + b)  # 1600 times the physical time slope
        physical = 1600**2 - P*P + (1200 + 25*b)**2 + 400 * (c*c + d*d)
        require(z2 == physical and z2 > 0, "L1 tilted determinant")
        z = isqrt(z2)
        if z*z == z2:
            roots += 1
            direct = ((z - 1200 - 9*b) * z + 12*a*P) * (z + A)
            expanded = 400 * ((z - 16*a) * spatial + (1200 + 9*b) * a*a)
            require(direct == expanded, "L1 conserved density")
            require((direct > 0) == (spatial + a*a > 0), "L1 density sign")
    require(roots == 85, "L1 rational sample count")
    print("PASS  L1 tilted determinant (2401 samples) and density (85 rational roots)")


def l1_powers():
    for gamma in (F(2, 3), F(7, 10), F(3, 4)):
        delta = gamma - F(1, 2)
        for j, k in ((0, 4), (5, 12), (4, 0), (19, 6)):
            weight = (gamma + delta) * j - gamma * k
            raw = F(3, 2) * min(j, k) - (1 + gamma) * max(j, k)
            decay = F(3, 2) - gamma if k < j else 1 + 2 * gamma
            require(weight + raw == -decay * abs(j-k), "L1 separated commutator")
        # Actual reconstruction and divergence commutator tests, respectively.
        require(2 * delta + F(1, 2) == gamma + delta, "L1-02 (B14)")
        require(gamma + F(1, 2) - 2 * delta == 1 - delta, "L1-04 (9)")
        require(gamma + 1 - delta - 1 == F(1, 2), "L1-04 (10) long tail")
    print("PASS  L1 separated blocks, concentration and interval powers")


def l2_chord():
    # Compare the moving projection (A4) with (A12) on a tilted null jet.
    # p=(u,3v/4,0,0), Q_p=9/16, xi=(-1,1/3,2/3,2/3).
    xi = (-1, F(1, 3), F(2, 3), F(2, 3))
    sharp = (1, *xi[1:])
    height = F(7, 141)
    step = (F(1, 23), F(2, 11), F(3, 17), F(-1, 5))
    length = sum(a * b for a, b in zip(xi, step))
    a2 = F(16, 9)
    for u, v in product((-1, 1), repeat=2):
        ell_up = (-u * F(16, 15), v * F(3, 5), 0, 0)
        c = sum(a * b for a, b in zip(xi, ell_up))
        for p, s, q, slope in ((F(1, 19), F(-2, 21), F(1, 12), F(2, 7)),
                               (F(5, 32), F(3, 40), F(-2, 37), F(-5, 9))):
            # p and q are endpoint wave amplitudes, s is the cutoff at P.
            dp, ds, dq = (1 + c * x for x in (p, s, q))
            x, y, z = p / dp, s / ds, q / dq
            # Project e_b(R)-e_b(P) and the vertical part of the chord.
            delta = (q - s) / dq - (p - s) / dp
            raw = [-(z - x) * l - a2 * (z * z - x * x) * k / 2
                   + delta * (l / ds + a2 * s * k / ds**2)
                   for l, k in zip(ell_up, sharp)]
            # A=I+(s ell^sharp+a_*^2 s^2 xi^sharp/(2 ds)) tensor xi.
            trace = sum(a * b for a, b in zip(xi, raw))
            moving = a2 * slope * (height - s * length) / (dp * ds**3)
            square = -a2 * ((z - y)**2 - (x - y)**2) / 2
            for value, l, k in zip(raw, ell_up, sharp):
                projected = value + trace * (s * l + a2 * s * s * k / (2 * ds))
                require(projected == square * k, "L2 projected tails")
                # Differentiate the chord in (A12) before simplifying.
                dsigma = slope / (dp * ds**2)
                derivative = a2 * dsigma * (height - y * (length + c * height))
                require(projected + derivative * k == (square + moving) * k,
                        "L2 moving normal")
    print("PASS  L2 simultaneous chord derivative on eight tilted null jets")


def l2_powers():
    # Relative distortion 1/64, support in |theta| <= sqrt(17)/16.
    require(F(17, 256) < (F(63, 64) / 3)**2, "L2 chord support")
    require(F(1, 32) - F(1, 192) > F(1, 64), "L2 near time face")
    require(F(1, 16) + F(1, 192) < F(1, 8), "L2 far time face")
    for gamma in (F(2, 3), F(7, 10), F(3, 4)):
        for plus, minus in ((0, 0), (F(1, 8), F(5, 8)),
                            (1 - gamma, 0), (0, gamma)):
            gap = min(1 - gamma - plus, gamma - minus)
            require(max(plus, minus) + gap <= F(3, 2) - gamma,
                    "L2 weights in L1 multiplication")
            for d in (-19, -1, 0, 2, 17):  # output minus input
                weight = gamma * d + plus * max(d, 0) + minus * max(-d, 0)
                kernel = weight - max(d, 0)
                require(kernel <= -gap * abs(d), "L2 translation sum")
                require(weight - 2 * abs(d) <= kernel, "L2 flat trace tails")
    print("PASS  L2 input supports, frequency weights and both trace tails")


def l3_projection():
    # The physical slope is (u,3w/4,0,0). Use pure time perturbations
    # on the coarse graph and nonparallel slopes on the exact graph.
    def flat(a, b):
        return -a[0] * b[0] + sum(x * y for x, y in zip(a[1:], b[1:]))

    def dot(a, b):
        return sum(x * y for x, y in zip(a, b))

    samples = 0
    for u, w, sign in product((-1, 1), repeat=3):
        def physical(a):
            return (F(3, 5) * (a[0] + u * w * a[1]), F(5, 4) * a[1], *a[2:])

        p = (u, w * F(3, 4), 0, 0)
        ell = (u * F(16, 15), w * F(3, 5), 0, 0)
        require(physical(ell) == p, "L3 plane chart")
        f = -u * F(10, 123)
        n = 1 - u * f
        shift = f * ell[1]
        require(n**2 == 1 - 2 * ell[0] * f - F(16, 25) * f**2, "L3 coarse lapse")
        omega = tuple(sign * F(a, 3) for a in (1, 2, 2))
        Y = (-n + shift * omega[0], *omega)
        V = (1 / n, omega[0] - shift / n, *omega[1:])
        c = dot(ell, V) + f * V[0]
        require(dot(Y, V) == 0 and V[0] > 0, "L3 future root with shift")
        for raw in ((0, 0, 0, 0), (1, -3, 2, -1), (-1, 2, -2, 5)):
            dh = tuple(F(a, 80) for a in raw)
            q = (f + dh[0], *dh[1:])
            slope = tuple(x + y for x, y in zip(p, physical(q)))
            Q = 1 + flat(slope, slope)
            require(Q >= F(9, 32), "L3 timelike margin")

            def inverse(a, b):
                x, y = physical(a), physical(b)
                return flat(x, y) - flat(slope, x) * flat(slope, y) / Q

            projected = tuple(a + c * b for a, b in zip(Y, dh))
            defect = -dot(V, dh)**2 / Q
            require(inverse(projected, projected) == defect, "L3 normal sign")
            hdc = tuple(F(a, 300) for a in (-1, 3, 2, 4))
            corrected = tuple(a + b for a, b in zip(projected, hdc))
            require(inverse(corrected, corrected)
                    == defect + 2 * inverse(projected, hdc) + inverse(hdc, hdc),
                    "L3 vertical correction")
            samples += 1
    print(f"PASS  L3 shifted rays and projection signs ({samples} rational samples)")


def l3_powers():
    for gamma in (F(2, 3), F(7, 10), F(3, 4)):
        delta = gamma - F(1, 2)
        power = 1 / (1 - 2 * delta)
        # The L^6 kernel acts on the product L^2 times L^3 in (J9).
        high = F(5, 2) - gamma - delta
        require(high == 2 - 2 * delta, "L3 high product")
        require(high - 2 == -2 * delta, "L3 height times third derivative")
        require(F(1, 4) <= power * delta <= F(1, 2), "L3 optimized exponent")
        for k, loss in ((0, 7), (3, 11), (18, 4)):
            # Base two logs of M, 1/(|ell_0| E) and threshold carrier.
            carrier = (F(k, 2) + loss) / (1 - gamma)
            pure = (k - carrier) / 2
            tilt = -loss - delta * carrier
            require(pure == tilt == -power * (loss + delta * k), "L3 sharp balance")
            require(-loss - F(k, 2) + (1 - gamma) * carrier == 0, "L3 lower test")
    print("PASS  L3 high inputs, height factor and sharp tilt exponents")


def l4_fixed():
    # L4-04 (4) and (7). Compare the two Schur costs after reserving
    # one power of tau. The test concerns the majorants only.
    radius = F(1, 10)
    cost = (1 + radius) / (1 - radius)**2 - 1
    require(cost == F(29, 81) < F(1, 2), "L4 weighted absorption")
    for gamma in (F(2, 3), F(7, 10), F(3, 4)):
        delta = gamma - F(1, 2)
        require(3 - 18 * delta <= 0, "L4 order 19")
        require(2 - 12 * delta <= 0, "L4 radial order 13")
        require(2 - 17 * delta <= -F(5, 6), "L4 radial order 18")
        if gamma == F(2, 3):
            require(3 - 17 * delta == F(1, 6), "L4 absolute order 18 gap")
    for k, j, d in ((0, 40, 1), (9, 25, F(1, 4)), (12, 13, F(1, 4096))):
        M, wave = 2**k, 2**j
        P = 1 + M*d
        scale = F(wave, P)
        require(M <= scale and P <= 2*M, "L4 frequency scales")
        require(wave**3 / scale**3 == P**3 and wave**2 / scale**2 == P**2,
                "L4 Schur costs")
    print("PASS  L4 positive weight, two remainder bounds and endpoint powers")


def l4_trace():
    # Strip the common imaginary unit from each spatial row in (8).
    for r in (F(1, 4), F(1), F(7, 3)):
        zeta = tuple(r * F(a, 3) for a in (1, -2, 2))
        norm2 = sum(a*a for a in zeta)
        rows = [(1, sign*r, *zeta) for sign in (-1, 1)]
        gram = [[sum(v[k]*v[l] for v in rows) for l in range(2)]
                for k in range(5)]
        require(gram == [[2, 0], [0, 2*norm2], *[[2*a, 0] for a in zeta]],
                "L4 signed five-row trace")
        require(min(1, r)**2 == min(gram[0][0], gram[1][1])/2,
                "L4 lower bound on the band")
    # Sharp input test at the lower radius, including horizontal tilt.
    for slope in (0, F(3, 5)):
        alpha = F(1, 64)
        v = alpha / 2
        stretch = 1 + 8*alpha*(slope + v)/(1 + 2*slope*v + v*v)
        output = (stretch + 1)/2
        require(output/stretch < 1 < output < 2, "L4 inner band edge")
    print("PASS  L4 signed Gram matrix, trace floor and inner band edge")


def m0_slope():
    # M0-03 (3). The sine integral decreases beyond 1.
    def profile(z):
        return 2*z / (1+z*z)**2

    for step in (2, 4, 8, 16):
        for num in range(1, 17):
            distance = F(num*step, 32)
            kernel = profile(distance+step) + profile(distance-step)
            require(kernel <= 0, "M0 real kernel in the interior")
    # M0-03 (5). Exact moments with two partial end pieces.
    widths = (F(1, 4), F(1), F(1), F(3, 4))
    u = [sum(a*l for a, l in zip(row, widths))
         for row in product((-1, 1), repeat=len(widths))]
    moment2 = sum(x**2 for x in u) / len(u)
    moment4 = sum(x**4 for x in u) / len(u)
    require(sum(widths)/2 <= moment2 == sum(l*l for l in widths) <= sum(widths),
            "M0 transverse increment")
    require(moment4 == 3*moment2**2 - 2*sum(l**4 for l in widths),
            "M0 fourth moment")
    # Powers of lambda in M0-01 (B2), (B6) and the L4 mass test.
    data, length, coarse = -F(5, 3), -F(1, 3), F(2, 3)
    observation = F(3, 2) + data
    mass = coarse + 2 + 2*data
    require(observation == -F(1, 6) and 2*observation == length, "M0 slope cost")
    require(mass == -F(2, 3) and coarse+length+mass == 1-coarse+mass == length,
            "M0 finer comparison budgets")
    require(1+1+data == F(1, 3) and 1+2*(1+data) == length,
            "M0 linear and quadratic coefficient rates")
    print("PASS  M0.B real kernel, walk moments and slope powers")


def l5_observation():
    # Flat sublevels in z = cos(theta), counting area in units of 2*pi.
    for lag, radius, width in product((0, 1, 7), (0, 1, 2, 7, 19),
                                      (F(1, 64), F(1, 4), F(1), F(32))):
        if lag + radius == 0:
            continue
        if radius:
            length = max(0, min(1, (lag+width)/radius) -
                         max(-1, (lag-width)/radius))
        else:
            length = 2 if lag <= width else 0
        require(length <= 4*min(1, width/(lag+radius)), "L5 plane strip")
        if lag == radius:
            require(length == min(2, width/radius), "L5 tangency")
    # Base-two logarithms of frequency, aperture and observation length.
    for j, angle, duration in product((1, 10, 30), (0, -3, -11), (0, -4, -27)):
        packet = min(angle, -F(j+duration, 2))
        onset = j + 2*angle + duration
        mass = min(duration, -j-2*angle)
        for p in (F(12, 5), F(3), F(4), F(6)):
            inv_space = F(1, 2) - 1/p
            volume = -3*j - 2*packet
            beam = -F(volume, 2) + volume*inv_space + duration/p
            require(beam == (3*j+2*angle+mass)/p == (2*j+min(0, onset))/p,
                    "L5 observation and cap powers")
    # L5-03 (R4)-(R5), powers of M, omitting logarithms.
    carrier = F(6, 5)
    require(carrier * F(5, 3) - 2 == 0, "L5 two-scale slope")
    require(carrier - 2 == -F(4, 5), "L5 integrated energy rate")
    require(1 - F(1, 2) - F(2, 5) == F(1, 10), "L5 excessive scalar term")
    print("PASS  L5 plane sublevels, restricted observations and two-scale powers")


def l6_recovery():
    # A null-line test of the relative density in L6-04 (3).
    # The tilted cases use the plane family in l2_chord().
    xi = (-1, F(1, 3), F(2, 3), F(2, 3))
    sharp = (1, *xi[1:])

    def dot(a, b):
        return sum(x*y for x, y in zip(a, b))

    for u, v in ((0, 0), *product((-1, 1), repeat=2)):
        ell = (-u * F(16, 15), v * F(3, 5), 0, 0)
        inv_qp = F(16, 9) if u else F(1)
        c = dot(ell, xi)

        def density(k):
            slope = tuple(k*x for x in xi)
            dual = tuple(k*x for x in sharp)
            linear = 1 + dot(ell, slope)
            square = linear**2 + inv_qp*dot(dual, slope)
            rho = F(isqrt(square.numerator), isqrt(square.denominator))
            require(rho > 0 and rho**2 == square, "L6 rational graph volume")
            return rho, tuple((linear*x + inv_qp*y)/rho for x, y in zip(ell, dual))

        for k, a in ((F(1, 5), F(7, 100)), (F(-1, 8), F(1, 6)), (F(1, 8), F(1, 8))):
            rho, grad = density(k)
            base, tangent = density(a)
            z = tuple((k-a)*x for x in xi)
            remainder = rho - base - dot(tangent, z)
            current = tuple((remainder if i == 0 else 0) - z[0]*(x-y)
                            for i, (x, y) in enumerate(zip(grad, tangent)))
            factor = inv_qp*(k-a)**2/((1+c*k)*(1+c*a))
            require(remainder == 0 and current == tuple(factor*x for x in sharp),
                    "L6 relative energy and flux on a tilted null line")

    # The unnormalized horizontal frame is a product of I-k*dk*(sharp tensor xi).
    for i in range(4):
        initial = tuple(int(i == k) for k in range(4))
        column = initial
        old = squares = 0
        for k in (F(1, 7), F(-1, 5), F(0), F(1, 9)):
            step = k-old
            column = tuple(x-k*step*y*dot(xi, column) for x, y in zip(column, sharp))
            squares += step**2
            corrected = tuple(x+squares*y*dot(xi, column)/2 for x, y in zip(column, sharp))
            require(corrected == tuple(x-k*k*y*xi[i]/2 for x, y in zip(initial, sharp)),
                    "L6 null frame Gram correction")
            old = k
    print("PASS  L6 relative null energy, flux and frame normalization")


def l6_observation():
    # Two propagating and two stationary columns in L6-04 (8).
    unit = (F(1, 3), F(-2, 3), F(2, 3))
    for radius in (F(1, 4), F(1), F(3)):
        xi = tuple(radius*x for x in unit)
        cases = [(sign*radius, (1, *(sign*x for x in unit))) for sign in (-1, 1)]
        cases.extend(((0, (0, 2, 1, 0)), (0, (0, -2, 0, 1))))
        for speed, (t, *spatial) in cases:
            symbol = (sum(x*y for x, y in zip(xi, spatial)), *(t*x for x in xi))
            require(symbol == tuple(speed*x for x in (t, *spatial)), "L6 frozen modes")
        for z in ((2, -1, 5), unit, (0, 1, 1)):
            longitudinal = sum(x*y for x, y in zip(unit, z))
            transverse2 = sum((y-longitudinal*x)**2 for x, y in zip(unit, z))
            curl2 = sum((xi[i]*z[k]-xi[k]*z[i])**2 for k in range(3) for i in range(k))
            require(radius**2*transverse2 == curl2, "L6 spatial curl trace")

    # Dyadic gains in L6-04 (17), L6-01 (C6) and ordinary time observation.
    for p in (F(2), F(12, 5), F(3), F(4), F(9)):
        inv_z = F(1, 2)-1/p
        theta = 3*(F(1, 2)-inv_z)
        require(theta == 3/p and (theta >= 1) == (p <= 3), "L6 low slope threshold")
        for j, l in ((1, 0), (9, 1), (9, 9), (5, 17)):
            ratio = F(2**l, 2**j)
            require(min(1, ratio**2) <= ratio*min(1, ratio), "L6 coefficient tail")
            if p != 2:
                for duration in (0, -j, -2*j):
                    cost = theta*j+min(-j, duration)/p
                    require(cost == (2*j+min(0, j+duration))/p, "L6 short observation")
    for n in (1, 7, 31):
        require(2*n*F(1, n)**2 == F(2, n), "L6 equal source cuts on closed halves")
    print("PASS  L6 four modes, transverse trace, localization and source cuts")


def l7_count():
    # Base-two exponents of the two costs at time length 2**duration.
    for sigma in (F(1, 2), F(3, 5), F(11, 18), F(3, 4)):
        beta = 1/(1+sigma)
        alpha = 2*beta-1
        critical = sigma+alpha/2
        r = 2/(1-beta)
        require(1-2*sigma*beta == alpha == (1-sigma)*beta, "L7 fixed grid")
        require(alpha <= 1-beta and beta+2/r == 1, "L7 trace exponent")
        require(2*(sigma-critical) == -alpha and beta-2 == -1-2/r,
                "L7 dense endpoint model")
        if sigma == F(1, 2):
            require(r == 6 and critical == F(2, 3), "L7 sixth power at 8/3")
        if sigma == F(11, 18):
            require(F(3, 4)-critical == F(19, 1044), "L7 slope margin at 11/4")
            require(F(3, 4)-(2+alpha)/3 == F(1, 348), "L7 mixed margin at 11/4")
        # One active band. Test the crossing and the boundary cases of (5).
        for band, mass, duration in product((0, 9, 25), (-21, -2), (-26, -4, 0)):
            selected = {}
            for j in range(1, 49):
                ratios = []
                for k in range(j+1):
                    coarse = mass - abs(band-k)
                    length_cost = 2*k-j+duration
                    defect_cost = j-k+coarse
                    weighted = coarse+(2*sigma-1)*k
                    require((1-beta)*length_cost + beta*defect_cost ==
                            j*alpha+(1-beta)*duration+beta*weighted,
                            "L7 geometric mean")
                    ratios.append(length_cost-defect_cost)
                require(all(2 <= b-a <= 4 for a, b in zip(ratios, ratios[1:])),
                        "L7 consecutive cost ratios")
                if ratios[0] > 0 or ratios[-1] <= 0:
                    continue
                k = max(k for k, u in enumerate(ratios) if u <= 0)
                require(-4 < ratios[k] <= 0, "L7 interior choice")
                selected[k] = selected.get(k, 0)+1
            require(max(selected.values(), default=0) <= 2, "L7 bounded multiplicity")
    print("PASS  L7 coarse scales, count multiplicity, endpoint weights and margins")


def l8_commutation():
    # L8-01 (A2)-(A4) in an orthonormal basis, including the tilted jet (A12).
    ix, sign = range(4), (-1, 1, 1, 1)
    for tilted in (True, False):
        if tilted:
            # c=5/4, d=3/4. Divide Theta by c and D Theta by cd.
            theta = {(a, b): int(a == b < 2) for a, b in product(ix, repeat=2)}
            s = {(a, b, c): int(max(a, b, c) < 2 and (a+b+c) % 2 == 0)
                 for a, b, c in product(ix, repeat=3)}
        else:
            # Sums of null powers give symmetric, trace-free test arrays.
            rays = [(1, 1, 0, 0), (1, 0, -1, 0), (3, 2, 2, 1), (1, 0, 0, -1)]
            theta = {(a, b): sum(w*u[a]*u[b] for w, u in zip((2, 3, -1, 2), rays))
                     for a, b in product(ix, repeat=2)}
            s = {(a, b, c): sum(w*u[a]*u[b]*u[c] for w, u in zip((1, -1, 2, 1), rays))
                 for a, b, c in product(ix, repeat=3)}
        v = sum(sign[i]*sign[j]*theta[i, j]**2 for i, j in theta)
        a1 = [sum(sign[i]*sign[j]*theta[i, j]*s[a, i, j] for i, j in theta) for a in ix]
        ric = {(a, b): -sum(sign[i]*theta[i, a]*theta[i, b] for i in ix)
               for a, b in theta}
        curvature = {(r, b, i, a): sign[r]*(theta[r, i]*theta[b, a]-theta[r, a]*theta[b, i])
                     for r, b, i, a in product(ix, repeat=4)}
        divergence = {(r, b, a): sign[r]*sum(sign[i]*(
            s[i, r, i]*theta[b, a]+theta[r, i]*s[i, b, a]
            -s[i, r, a]*theta[b, i]-theta[r, a]*s[i, b, i]) for i in ix)
            for r, b, a in s}
        for a, b in theta:
            wave = -sum(sign[i]*(curvature[r, i, i, a]*theta[r, b]
                                +curvature[r, b, i, a]*theta[i, r]) for i, r in theta)
            require(wave == -v*theta[a, b], "L8 signed wave on Theta")
        for a, b, c in s:
            derivative = -v*s[a, b, c]-2*a1[a]*theta[b, c]
            free = -sum(sign[i]*curvature[r, i, i, a]*s[r, b, c] for i, r in theta)
            dr = -sum(divergence[r, j, a]*theta[r, k]
                      for j, k in ((b, c), (c, b)) for r in ix)
            action = -2*sum(sign[i]*curvature[r, j, i, a]*s[i, r, k]
                            for j, k in ((b, c), (c, b)) for i, r in theta)
            cyclic = -v*s[a, b, c]
            for i, j, k in ((a, b, c), (b, c, a), (c, a, b)):
                cyclic += sum(sign[r]*ric[i, r]*s[r, j, k] for r in ix)-2*a1[i]*theta[j, k]
                cyclic += 2*sum(sign[r]*sign[t]*theta[j, r]*theta[k, t]*s[i, r, t]
                                for r, t in theta)
            require(derivative+free+dr+action == cyclic, "L8 all curvature slots")
            if tilted and (a, b, c) == (1, 0, 1):
                require((derivative, free, dr, action) == (-2, -1, -4, -4), "L8 tilted trace")
            if tilted and (a, b, c) == (0, 0, 0):
                # Here S_0 = Theta after normalization. Differentiating either
                # Theta has the same coefficient, and the extra DR on S vanishes.
                extra = -3*sum(divergence[r, 0, 0]*s[r, 0, 0] for r in ix)
                require(extra == 0 and 2*cyclic+extra == -22, "L8 mixed cubic at m=4")
    print("PASS  L8 signed wave and derivative commutation on 128 tensor entries")


def l8_powers():
    # L8-04 (8)-(16). The time variable d below is log2(h).
    for m in range(2, 23):
        require(1-F(1, 2*m) > F(2, 3), "L8 ray kernel")
        for r in range(1, m):
            b_inverse = r/(2*m-F(1, 2))
            require(b_inverse > F(r, 2*m) and F(3, 2) < r+F(3, 2)-3*b_inverse < m,
                    "L8 normalized reverse estimate")
    for a, j, d in product((F(i, 28) for i in (11, 12, 13)), (-9, 0, 7, 28), (0, -7, -18)):
        target = a*d/3 + min(0, 2*a*(j+d)/3) + (7*a/3-1)*j
        mixed = (1-a)*(3*a-1)+a*(3*a-2)
        require(mixed == 2*a-1 and 0 < F(4, 3)-a < 1, "L8 connection and kernel")
        cost = (3*a-1)*j + a*min(d, -j)
        require(cost <= target and (j+d > 0 or cost == target), "L8 projected error")
    # Positive orders summing to m+1, with negative and tied annular indices.
    for n in (3, 4, 5):
        for orders in product((1, 2, 3), repeat=n):
            m = sum(orders)-1
            d = F(1, n-1)
            require(sum((r-d)/(m-d) for r in orders) == 1, "L8 pointwise split")
            for indices in ((-2,)*n, (7,)*n, (6, 2, -3, -5, -8)[:n], (-1, -3, -4, -5, -9)[:n]):
                k, j, l = indices[:3]
                cost = sum(r*i for r, i in zip(orders, indices))
                require(cost <= (m-1)*k+j+l, "L8 derivative allocation")
                require(cost-m*k-F(j+l, 2) <= -F((k-j)+(k-l), 2), "L8 slice kernel")
    print("PASS  L8 ray exponents, projected errors, mixed cubic and slice summation")


def l9_cutoff():
    # L9-01 (C1). A tilted plane with Q_p=9/16 and nonzero shift.
    p = (1, F(3, 4), 0, 0)
    chart = ((F(3, 5), 0, 0, 0), (F(3, 5), F(5, 4), 0, 0),
             (0, 0, 1, 0), (0, 0, 0, 1))
    axes = range(4)
    sign = (-1, 1, 1, 1)
    for a, b in product(axes, repeat=2):
        metric = sum(chart[i][a]*sign[i]*chart[i][b] for i in axes)
        require(metric == sign[a]*(a == b)+p[a]*p[b], "L9 plane chart")
    for v in product((F(-1, 128), F(0), F(1, 128)), repeat=4):
        slope = [p[a]+sum(chart[i][a]*v[i] for i in axes) for a in axes]
        q = 1+sum(sign[i]*slope[i]**2 for i in axes)
        require(q >= F(9, 32), "L9 coefficient ball")
        raised = [sum(chart[i][a]*sign[a]*slope[a] for a in axes) for i in axes]
        h = {(i, j): sum(chart[i][a]*sign[a]*chart[j][a] for a in axes)
             -raised[i]*raised[j]/q for i, j in product(axes, repeat=2)}
        sym = {(i, j): (-h[0, 0] if i == j == 0 else h[i, j] if i*j else 0)
               for i, j in product(axes, repeat=2)}
        for i in axes:
            off = sum(abs(sym[i, j]) for j in axes if j != i)
            require(sym[i, i]-off >= F(1, 2) and sym[i, i]+off <= 2,
                    "L9 positive energy")
        for i in range(1, 4):
            system = {(a, b): (-(1+(b == 0))*h[i, b]/h[0, 0] if a == 0
                               else int(a == i and b == 0))
                      for a, b in product(axes, repeat=2)}
            for a, b in product(axes, repeat=2):
                entry = sum(sym[a, c]*system[c, b] for c in axes)
                expected = (a == 0)*h[i, b]+(b == 0)*h[i, a]
                require(entry == expected, "L9 symmetric flux including shift")
    require(1-F(2**2, 1+2**2-2**2) == -3, "L9 unnormalized tilt")
    # Powers of R for A g(Rx) in (R1), (R3), (R9) at fixed amplitude.
    l2 = -F(3, 2)
    h3 = l2+3
    require(h3-F(3, 2) == 0 and h3-2 == l2+1, "L9 cutoff and residual")
    require((1+l2-1)-2*l2 == F(3, 2), "L9 quadratic source obstruction")
    for k in range(2, 13):
        for l in range(1, k+1):
            require(F(l-1, k-1)+F(k-l, k-1) == 1, "L9 commutator fractions")
    print("PASS  L9 shifted symmetrizer on 81 slopes, residual and source powers")


def l17_reconstruction():
    manuscript_tex("reconstruction", "L17",
                   {"lem:rec", "eq:rec-increment", "eq:rec-kernel", "eq:rec-main",
                    "eq:rec-leading", "eq:rec-edge", "eq:rec-half", "eq:rec-defect"},
                   date="2026-12-25")

    for gamma in (F(2, 3), F(17, 24), F(3, 4)):
        delta = gamma-F(1, 2)
        for power in (gamma, gamma-1):
            # Set the smaller frequency to one in the two separated estimates.
            up = 1+gamma-power-delta
            down = 1+gamma+power
            require(up-(1-gamma) >= F(1, 2) and down-gamma >= gamma,
                    "L17 closed weight margins")
            if power == gamma:
                require(up == F(3, 2)-gamma and down == 1+2*gamma, "L17 block tails")
        require(2*delta+F(1, 2) == gamma+delta, "L17 quadratic sharpness")
        require(2*delta-3*delta-F(1, 2) == -gamma, "L17 horizontal cubic")
        width = -(1+2*gamma)/3
        amplitude = -F(1, 2)
        second = amplitude+2+F(3, 2)*width
        require(second == 1-gamma and gamma+amplitude+second == F(1, 2)
                and 1+2*amplitude == 0, "L17 velocity loss")

    # Temporal slope W. Test the future column and its derivative in the
    # time and tilt plane with the square-root denominators cleared.
    for k, r, w in product((0, F(3, 5), F(-2, 3)), (0, F(4, 5)), (F(1, 16), F(-1, 9))):
        g00, shift = -1+2*k*w+w*w, r*w
        c = 1-r*r
        det = 1-2*k*w-c*w*w
        require(det > 0 and g00-shift**2 == -det, "L17 face determinant")
        dt, dx = k+c*w, -(1-k*w)*r
        require(dx == -det*r-shift*dt and 2*dt == 2*k+2*w-2*shift*r,
                "L17 future column derivative")
    print("PASS  L17 weight edges, actual input powers, velocity example and frame derivative")


def l18_chords():
    manuscript_tex("chords", "L18",
                   {"lem:ch-chord", "eq:ch-ambient", "eq:ch-test", "lem:ch-average",
                    "eq:ch-jacobian", "eq:ch-main", "eq:ch-density-test"},
                   date="2026-12-25")

    # Leave two spectator axes unchanged. Use -det(g), clearing square roots.
    for k, b in product((F(-3, 5), F(0), F(4, 7)), (F(0), F(4, 5), F(-1, 3))):
        a02 = 1+k*k-b*b

        def metric(t, x):
            g00, g01, g11 = -1+2*k*t+t*t, k*x+b*t+t*x, 1+2*b*x+x*x
            return g01*g01-g00*g11, g00, g01, g11

        for w in (F(-1, 16), F(1, 9)):
            den = metric(w, 0)[0]
            require(den > 0 and (1-k*w)**2-den == a02*w*w, "L18 projected column")

        vals = (F(-1, 32), F(0), F(1, 16))
        for t, x, u, y in product(vals, repeat=4):
            den, g00, g01, g11 = metric(t, x)
            den1 = metric(t+u, x+y)[0]
            shift = u*(-g11*(k+t)+g01*(b+x))+y*(g01*(k+t)-g00*(b+x))
            signed = -g11*u*u+2*g01*u*y-g00*y*y
            require(den > 0 and den1 > 0 and 2*(den+shift) > den,
                    "L18 projection orientation")
            require(den1*den == (den+shift)**2+a02*signed, "L18 graph Jacobian")
    # Take distortion at most |h|/32 in the support calculation.
    require(F(17, 256) < (F(31, 32)/3)**2 and F(1, 96) < F(1, 64),
            "L18 interior profiles")
    for g in (F(2, 3), F(3, 4)):
        amp = F(1, 2)-g
        require(0 < 1+2*amp < 2 and 1+2*amp-1 == 2*amp, "L18 example mass")
    print("PASS  L18 projection, signed Jacobian, time margins and sharp powers")


def l19_propagation():
    manuscript_tex("propagation", "L19",
                   {"lem:pr-residual", "eq:pr-frozen", "lem:pr-match", "eq:pr-symbol",
                    "lem:pr-prop", "eq:pr-before", "eq:pr-after", "eq:pr-loss"},
                   date="2026-12-25")
    # Test the flat residual on every symmetric third jet, including
    # the closure rows before replacing the 00 entry by the trace.
    for jet in product(range(4), repeat=3):
        if tuple(sorted(jet)) != jet:
            continue

        def third(a, b, c):
            return int(tuple(sorted((a, b, c))) == jet)

        def deriv(k, a, b):
            return (sum(third(k, i, i) for i in range(1, 4))
                    if a == b == 0 else third(k, a, b))

        for a, b in product(range(4), repeat=2):
            spatial = (deriv(a, 0, b) if a else
                       sum(deriv(i, i, b) for i in range(1, 4)))
            diff = 0
            if (a == 0) != (b == 0):
                i = a+b
                diff = third(i, 0, 0)-sum(third(i, h, h) for h in range(1, 4))
            require(deriv(0, a, b)-spatial == diff, "L19 frozen entries")

    # Test both conjugate column multipliers and two stationary modes
    # on a non-axis-aligned ray. The rational matrix has A^3 = A.
    v = (F(2, 3), F(2, 3), F(-1, 3))

    def act(z):
        return [sum(x*y for x, y in zip(v, z[1:])), *(x*z[0] for x in v)]
    def parts(z):
        # Unit real part on the stationary space, 3/5 + i 4/5
        # and its conjugate on the two propagating spaces.
        az = act(z)
        aaz = act(az)
        require(act(aaz) == az, "L19 mode polynomial")
        return ([x-F(2, 5)*y for x, y in zip(z, aaz)], [F(4, 5)*x for x in az])

    for z in ([0, 1, -1, 0], [0, 1, 0, 2]):
        require(parts(z) == (z, [0]*4), "L19 stationary test")
    for x, y in [([1, 3, 4, 2], [-5, 6, 1, 8]), ([1, *v], [0]*4)]:
        rx, ix = parts(x)
        ry, iy = parts(y)
        norms = [sum((a-s*b)**2+(c+s*d)**2 for a, b, c, d in zip(rx, iy, ry, ix))
                 for s in (-1, 1)]
        require(norms[0] == norms[1] and any(ix), "L19 equal norms, unequal maps")

    for gamma in (F(2, 3), F(3, 4)):
        for plus, minus in product((0, 1-gamma), (0, gamma)):
            require(2-gamma-plus >= 1 and 2+gamma-minus >= 2, "L19 initial tails")
            for a in (F(1, 32), F(1, 2), F(31, 32)):
                margin = min(1-gamma-max(a-gamma, 0), gamma-max(gamma-a, 0))
                require(margin >= min(a, 1-a, F(1, 4)), "L19 shifted order")
    for n in (2, 8, 31, 128):
        for eta in (F(0), min(F(1, 8), F(1, n))):
            for a in (eta, 1-eta):
                rows = range(1, n+1) if a == eta else range(3*n, 4*n+1)
                for j in rows:
                    exps = [a*(j-l)+min(0, l-j) for l in range(4, 4*n+1, 4)]
                    require(4*sum(-5 <= x <= 0 for x in exps) >= n,
                            "L19 positive triangular sum")
    print("PASS  L19 symmetric jets, all four modes, limiting weights and shifted orders")


def l20_rays():
    manuscript_tex("rays", "L20",
                   {"lem:ray-cut", "eq:ray-sharp", "eq:ray-test", "lem:ray-family",
                    "eq:ray-ric", "eq:ray-riccati", "eq:ray-mixed", "eq:ray-c",
                    "eq:ray-wave"}, date="2026-12-25")
    for r in range(17):
        gamma = F(2, 3)+F(r, 192)
        theta = 1/(2*(1-gamma))
        delta = gamma-F(1, 2)
        require(gamma*theta >= 1 and 1+2*delta*theta == theta, "L20 middle power")
        # Logarithms of M, |ell_0| and the upper slope tail. H is the
        # transition carrier. Compare the exact time row to both tail bounds.
        for m, tilt, e in product((0, 1, 17), (0, -1, -9), (-1, -11)):
            h = (F(m, 2)-tilt-e)/(1-gamma)
            amp = e+F(3*m, 2)-(1+gamma)*h
            high = tilt+2*amp+2*h
            sharp = ((1+gamma)*tilt+2*e+(3-4*gamma)*m)/(1-gamma)
            mixed = F(3*m, 2)+theta*(tilt+e-delta*m)+amp+h/2
            require(h >= m and high == sharp == mixed == 2*m+amp, "L20 tilt powers")
            require(sharp <= 6*e+m, "L20 uniform exceptional term")

    # Recover R_{a V b V} from the coordinate commutator, then contract
    # with the spacetime inverse. Keep the mean curvature of a coarse jet.
    ix = range(4)

    def dot(x, y):
        return sum(x[i]*y[i] for i in ix)

    def apply(mat, x):
        return [dot(row, x) for row in mat]

    nonminimal = 0
    for s in (F(-1, 13), F(0), F(1, 17)):
        v = F(5, 4)*2*s/(1+s*s)
        n = (1-s*s)/(1+s*s)
        u = [v, 0, 0, F(3, 5)]
        h0 = [-1, 1, 1, F(25, 16)]
        p = [h0[i]*u[i] for i in ix]
        q = 1+dot(u, p)
        g = [[(i == j)/F(h0[i])+u[i]*u[j] for j in ix] for i in ix]
        inv = [[(i == j)*h0[i]-p[i]*p[j]/q for j in ix] for i in ix]
        U = apply(inv, u)
        require(q*(1-dot(u, U)) == 1, "L20 vertical projection")
        for sign in (-1, 1):
            omega = [sign*F(i, 3) for i in (2, 1, 2)]
            shift = u[3]*v
            Y = [-n+shift*omega[2], *omega]
            V = apply(inv, Y)
            require(V[0] == 1/n and dot(Y, V) == 0, "L20 lapse and shift")
            for j in ix:
                a = [[(i+k+1)*(j+1)-2*(i == k) for k in ix] for i in ix]
                av = apply(a, V)
                au = apply(a, U)
                # Differentiate the inverse rank-one formula for U=p/Q.
                du = [[(h0[i]*a[b][i]-2*p[i]*au[b])/q for i in ix] for b in ix]
                dv = [sum(V[b]*du[b][i] for b in ix) for i in ix]
                ri = []
                for b in ix:
                    curv = [(du[b][i]+U[i]*au[b])*dot(av, V)
                            -(dv[i]+U[i]*dot(au, V))*av[b] for i in ix]
                    row = apply(g, curv)
                    require(all(row[k]*q == a[b][k]*dot(av, V)-av[b]*av[k]
                                for k in ix), "L20 Gauss sign")
                    ri.append(row)
                trace = sum(dot(inv[b], a[b]) for b in ix)
                ric = sum(dot(inv[b], ri[b]) for b in ix)
                require(ric*q == trace*dot(av, V)-dot(av, apply(inv, av)),
                        "L20 signed Ricci trace")
                nonminimal += trace*dot(av, V) != 0
    require(nonminimal > 0, "L20 nonminimal samples")
    print("PASS  L20 tilt powers, shifted root, coordinate curvature and full Ricci trace")


def l21_fixed():
    manuscript_tex("fixedtime", "L21",
                   {"eq:ft-defect", "eq:ft-contraction", "lem:ft", "eq:ft-bounds",
                    "eq:ft-piola", "eq:ft-local", "eq:ft-modes", "eq:ft-sharp"},
                   date="2026-12-25")

    def dot(a, b):
        return sum(x*y for x, y in zip(a, b))

    def cross(a, b):
        return [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]

    indices = range(3)
    samples = 0
    for seed in range(1, 10):
        # Arbitrary nonsymmetric first derivatives and symmetric second jets.
        hess = [[[F((a+seed)*(1+i*j)+i+j, 37) for j in indices]
                 for i in indices] for a in indices]
        direction = [seed, 2-seed, 1]
        base = [F(a-seed, 17) for a in indices]
        for s in (F(0), F(1, 5), F(1, 2), F(1)):
            samples += 1
            results = []
            for r in (-1, 0, 1):
                p = [a+r*b for a, b in zip(base, direction)]
                dp = [[F((a-2*i)*seed+1, 53)+F(r*direction[a]*(i+1), 41)
                       for i in indices] for a in indices]
                rows = [[(a == i)+s*dp[a][i] for i in indices] for a in indices]
                cof = [cross(rows[(a+1)%3], rows[(a+2)%3]) for a in indices]
                det = dot(rows[0], cof[0])
                flux = [dot(p, col) for col in zip(*cof)]
                results.append([det, *flux])
                require([dot(row, flux) for row in rows] == [det*x for x in p],
                        "L21 phase factor and adjugate orientation")
                for a in indices:
                    b, c = (a+1)%3, (a+2)%3
                    div = sum(cross(hess[b][i], rows[c])[i]+
                              cross(rows[b], hess[c][i])[i] for i in indices)
                    require(div == 0, "L21 divergence of cofactor row")
                derivative = sum(dot(x, y) for x, y in zip(cof, dp))

                def shifted(t):
                    u, v, w = [[x+t*y for x, y in zip(row, delta)]
                               for row, delta in zip(rows, dp)]
                    return dot(u, cross(v, w))

                require(12*derivative == shifted(-2)-8*shifted(-1)+
                        8*shifted(1)-shifted(2), "L21 determinant derivative")
            require(all(a+c == 2*b for a, b, c in zip(*results)),
                    "L21 affine dependence on the chord average")
    for a, b in product(range(10), repeat=2):
        require((1+a+b)**2 >= (1+a)*(1+b), "L21 box weight split")
    for cost, order in ((3, 19), (F(5, 2), 16), (2, 13)):
        require(cost-F(order-1, 6) == 0 < cost-F(order-2, 6), "L21 absolute orders")
    print(f"PASS  L21 Jacobian, divergence and affine chord ({samples} jets), Taylor powers")


def l22_error():
    manuscript_tex("error", "L22",
                   {"lem:err-rows", "eq:err-lift", "eq:err-leak", "eq:err-weight",
                    "sec:err-edge", "lem:err-wave", "eq:err-signed", "eq:err-height",
                    "eq:err-absorb", "eq:err-limit", "eq:err-energy"},
                   date="2026-12-25")
    # Divide the spatial rows by i for the two real columns here.
    for rho in (F(1, 8), F(1), F(5, 2)):
        v = [3*rho/5, 4*rho/5, 0]
        rows = [[1, eps*rho, *v] for eps in (-1, 1)]
        gram = [[sum(r[a]*r[b] for r in rows) for b in range(2)] for a in range(5)]
        require(gram == [[2, 0], [0, 2*rho*rho], *[[2*x, 0] for x in v]],
                "L22 two trace columns")
        for eps in (-1, 1):
            require(rows[(eps+1)//2][1] == eps*rho, "L22 sign of the velocity")
    # Complete the square after removing the projected rows.
    for k, s, r in product((F(0), F(1, 3), F(1), F(7, 4)), repeat=3):
        gap = s*s/(4-k*k) - ((s+k*r)**2/4 - r*r)
        require(gap == ((4-k*k)*r-k*s)**2/(4*(4-k*k)) >= 0,
                "L22 exact complementary norm inequality")
    for gamma in (F(2, 3), F(7, 10), F(3, 4)):
        power = 1/(2*(1-gamma))
        require(power >= 1 and power*(1-gamma) == F(1, 2) and 2*power*gamma >= 2,
                "L22 third derivative frequency split")
        require(-1-gamma+2 > 0, "L22 tilted harmonic ratio")
    for d, M, mass, level in product((F(1, 16), F(1)), (1, 16),
                                      (F(1, 64), F(1)), (F(1, 4), F(1), F(16))):
        d1 = d + F(1, M)
        require(2*sqrt(d1*mass)*level <= float(mass+d1*level**2)+1e-14,
                "L22 absorption with the length budget")
        if level <= d1*mass*M*M:
            require((level/M)**2 <= d1*mass*level, "L22 height tail at first scale")
    print("PASS  L22 signed traces, leakage, time derivative split and anchor costs")


def l23_dispersion():
    manuscript_tex("dispersion", "L23",
                   {"eq:disp-width", "lem:disp-sub", "eq:disp-sub", "eq:disp-move",
                    "eq:disp-model", "lem:disp-obs", "eq:disp-kernel", "eq:disp-schur",
                    "eq:disp-set", "eq:disp-speed", "eq:disp-real"},
                   date="2026-12-25")
    # Test the shifted chord decomposition on noncommuting matrices.
    add = lambda x, y: [a+b for a, b in zip(x, y)]
    sub = lambda x, y: [a-b for a, b in zip(x, y)]
    scale = lambda c, x: [c*a for a in x]
    apply = lambda a, x: [sum(u*v for u, v in zip(row, x)) for row in a]
    abar = [[2, 1, 0], [1, -3, 1], [1, 0, 1]]
    start = [[1, 1, 1], [0, 2, 0], [0, 1, 1]]
    chord, b, ct = [1, 3, -1], [-2, 0, 5], [1, 0, 1]
    cs = apply(start, b)
    for ht, hs in product((F(-1, 2), F(0), F(1, 3)), repeat=2):
        raw = add(apply(abar, chord), sub(scale(ht, ct), scale(hs, cs)))
        moved = apply(abar, add(chord, scale(ht-hs, b)))
        rem = add(scale(ht-hs, sub(cs, apply(abar, b))), scale(ht, sub(ct, cs)))
        require(add(moved, rem) == raw, "L23 chord and pole shift")
    # Logarithms to base M of the three-packet example.
    sigma, high = -F(1, 30), F(6, 5)
    require(high*F(5, 3) == 2 and 3*sigma + 2-F(3, 2)-F(2, 5) == 0,
            "L23 anchor packet and saddle scaling")
    area = F(1, 2)+F(1, 3)
    for pt in (2, 3, 4, 9):
        inv_x = F(1, 2)-F(1, pt)
        require(F(3, 2)-3*inv_x-F(1, pt) == F(2, pt), "L23 observation cost")
        require(F(1, pt)+area*(inv_x-F(1, 2)) == F(1, 6*pt),
                "L23 rank-one Hessian tube")
    print("PASS  L23 shifted pole, critical saddle and observation powers")


def l24_transfer():
    manuscript_tex("transfer", "L24",
                   {"eq:trf-goal", "eq:trf-cells", "eq:trf-freeze",
                    "eq:trf-conservative", "eq:trf-inverse", "lem:trf-recovery",
                    "lem:trf-form", "eq:trf-curl", "eq:trf-absorb",
                    "lem:trf-fields", "eq:trf-w", "eq:trf-low", "eq:trf-slope"},
                   date="2026-12-25")
    # The flat frozen group acts on two traveling and two stationary modes.
    for radius in (F(1, 4), F(1, 2), F(2), F(3)):
        xi = [radius*F(3, 5), radius*F(4, 5), F(0)]
        modes = [[radius, *xi], [-radius, *xi], [0, -xi[1], xi[0], 0], [0, 0, 0, 1]]
        for w, root in zip(modes, (-radius, radius, 0, 0)):
            symbol = [-sum(x*y for x, y in zip(xi, w[1:])), *(-x*w[0] for x in xi)]
            require(symbol == [root*x for x in w], "L24 divergence and time curl")
            # cos(s) >= 1-s^2/2 on both profile supports.
            require(radius**2*(1-radius**2/32)*(1-root**2/512) > F(1, 25),
                    "L24 uniform flat inverse")
    for p in (2, 3, 4, 20):
        inv_x = F(1, 2)-F(1, p)
        theta = F(3, 2)-3*inv_x
        require(theta-F(1, p) == F(2, p) and (theta < 1) == (p > 3),
                "L24 cell cost and need for low subtraction")
    print("PASS  L24 four frozen modes, uniform inverse and cell exponents")


def l37_overview():
    manuscript_tex("overview", "L37",
                   {"sec:ov-data", "eq:ov-graph", "eq:ov-geometry", "eq:ov-norms",
                    "eq:ov-data", "eq:ov-mass", "thm:ov-flow", "eq:ov-flow", "eq:ov-observe",
                    "eq:ov-balls", "eq:ov-restart", "sec:ov-route", "eq:ov-chart",
                    "sec:ov-energy", "eq:ov-envelope", "sec:ov-optics", "eq:ov-budget",
                    "eq:ov-count", "eq:ov-gap", "eq:ov-small", "sec:ov-comparison",
                    "sec:ov-trace", "eq:ov-local", "eq:ov-diff", "lem:ov-trace",
                    "eq:ov-intrinsic", "eq:ov-sobolev", "eq:ov-extend", "eq:ov-fourier",
                    "eq:ov-reflect", "eq:ov-jet", "eq:ov-pairs", "sec:ov-end", "eq:ov-regular",
                    "thm:ov-end", "eq:ov-concentration", "eq:ov-enlarge", "eq:ov-launch",
                    "eq:ov-pull", "eq:ov-nested", "sec:ov-scope"},
                   date="2026-12-26")
    # L37 is a separate entry point to the fixed L13-35 sources.
    modules = re.findall(r"\[L\d+\]\(\.\./tex/(\w+\.tex)\)", read(ROOT / "work/L36.md"))
    guide = read(ROOT / "tex/overview.tex")
    links = set(re.findall(r"\\href\{([^}]+)\}", guide))
    require(len(modules) == 23 and links == set(modules), "L37 component guide")
    # Evaluate the two spatial jets of a scalar extension through the sphere.
    coeff = (6, -8, 3)
    for k in range(3):
        require(sum(c*(-i)**k for i, c in enumerate(coeff, 1)) == 1, "L37 boundary moments")
    for t in (F(0), F(1, 64), F(1, 8)):
        dr = [(-i, (1-i*t)/(1+t), (1-i*t)/(1+t)) for i in (1, 2, 3)]
        for a, b in product(range(3), repeat=2):
            require(sum(c*d[a]*d[b] for c, d in zip(coeff, dr)) == 1, "L37 reflected Hessian")
        require(all(F(1, 2) <= d[1] <= 1 and abs(d[0]) <= 3 for d in dr), "L37 collar")
        require(sum(c*(1+i) for i, c in enumerate(coeff, 1)) == 0, "L37 second derivative cancellation")
    for r in (F(5, 3), F(5, 3) + F(1, 65536), F(7, 4)):
        rho, gamma = r-F(3, 2), r-1
        require(min(gamma, 1-gamma, r, 2-r) >= F(1, 4), "L37 difference and multiplier kernels")
        require(2-6+3+2*gamma == 2*rho and 2-3 == -1, "L37 physical powers")
        for k in range(9):
            for j in range(k+1):
                require(-k+j*(1-rho) == -k*rho-(k-j)*(1-rho), "L37 low frequencies")
            require(3*F(k, 2)-r*k == -k*rho, "L37 high frequencies")
    # The base enlarges strictly even for internal tangency.
    for d in (F(1, 9), F(1, 2048)):
        for h in (d, 2*d, 1):
            for excess in (F(1, 17), F(1, 2**50)):
                radius = h + excess
                require(radius-d > h-d >= 0 and d/radius < 1, "L37 open comparison cone")
    print("PASS  L37 extension jets, scaling powers and exact-radius enlargement")


def l38_stability():
    # Plane p=(0,3/4,0,0). Covectors are in physical coordinates.
    def minkowski(x, y):
        return -x[0]*y[0] + sum(a*b for a, b in zip(x[1:], y[1:]))

    p = (F(0), F(3, 4), F(0), F(0))
    xi = (-1, F(5, 4), 0, 0)
    opposite = (1, F(5, 4), 0, 0)
    q = 1+minkowski(p, p)
    mixed = minkowski(p, xi)
    require(q*minkowski(xi, xi) == mixed**2, "L38 characteristic equation")
    for amplitude in (F(-1, 7), 0, F(1, 4)):
        shifted = tuple(x+amplitude*y for x, y in zip(p, xi))
        margin = 1+minkowski(shifted, shifted)

        def inverse(u, v):
            return (minkowski(u, v) -
                    minkowski(shifted, u)*minkowski(shifted, v)/margin)

        require(margin == q*(1+amplitude*mixed/q)**2 and
                inverse(xi, xi) == 0 and inverse(xi, opposite) > 0,
                "L38 exact one-phase perturbation")
        correction = -inverse(opposite, opposite)/(2*inverse(xi, opposite))
        back = tuple(x+correction*y for x, y in zip(opposite, xi))
        require(inverse(back, back) == 0 and
                back[0]-(1+correction)*xi[0] == 2,
                "L38 second phase and Cauchy velocity")
    for gamma in (F(2, 3), F(7, 10), F(3, 4)):
        gap = gamma-F(2, 3)
        require(1+gamma-F(19, 12) >= F(1, 12) and
                F(1, 2)-gamma <= -F(1, 6) and
                F(1, 2)-gamma+F(1, 6) == -gap, "L38 multiplier and observation powers")
    require(F(1, 6)+F(1, 3) == F(1, 2) and
            3*(F(1, 6)-F(1, 2)) == -1 and
            6*(F(1, 2)-F(2, 3)) == -1 and
            2*(F(1, 6)-F(2, 3)) == -1, "L38 two sequence edges")
    print("PASS  L38 tilted waves, second phase, multiplier and weight powers")


def l39_physical():
    manuscript_tex("stability", "L39", {
        "sec:st-data", "eq:st-graph", "eq:st-path",
        "thm:st-main", "eq:st-data", "eq:st-main",
        "eq:st-lower", "sec:st-free", "eq:st-chart",
        "lem:st-plane", "eq:st-plane", "eq:st-sizes",
        "sec:st-hessian", "eq:st-free", "eq:st-hessian",
        "eq:st-triple", "sec:st-obs", "eq:st-count",
        "eq:st-observe", "sec:st-products", "eq:st-coeff",
        "eq:st-commute", "sec:st-normal", "eq:st-jacobi",
        "eq:st-cancel", "sec:st-table", "eq:st-tail",
        "eq:st-split", "sec:st-absorb", "eq:st-source",
        "eq:st-absorb", "sec:st-diff", "eq:st-groups",
        "eq:st-grouped", "sec:st-physical", "eq:st-physical-group",
        "sec:st-cut", "eq:st-trace", "eq:st-analysis",
        "sec:st-finite", "eq:st-charges", "eq:st-number",
        "sec:st-sum", "eq:st-synthesis", "sec:st-sharp",
        "sec:st-tilt", "eq:st-null", "eq:st-launch",
        "eq:st-power", "sec:st-log", "eq:st-opposite",
        "eq:st-many", "sec:st-modulus", "eq:st-modulus",
        "sec:st-scope",
    }, date="2026-12-26")

    # Both tails of the analysis and synthesis kernel, and the large-group cost.
    for b in (F(1, 100), F(2, 3), F(3, 4), F(5, 3), F(7, 4)):
        require(2-b >= F(1, 4) and 1+b > 1, "L39 two summable tails")
    require(F(1, 2)-F(1, 6) == F(1, 3) and
            6*(F(1, 2)-F(2, 3)) == -1 and
            3*(F(1, 6)-F(1, 2)) == -1, "L39 grouped and limiting exponents")

    # Physical null profiles including a second, nonzero launch velocity.
    c = F(3, 4)
    base = 1+c*c
    for v, h in ((F(4, 5), F(0)), (F(3, 5), F(7, 20))):
        require(v*v+(h+c*v)**2 == 1 and
                (base*v+c*h)**2 == base-h*h, "L39 physical speed")
        for slope in (F(-1, 8), F(0), F(2, 13)):
            cross = v+(h+c*v)*(c+slope)
            margin = 1+(c+slope)**2-(h-v*slope)**2
            require(cross > 0 and cross**2 == margin, "L39 signed null density")
            if h == 0:
                factor = 1+c*slope/base
                require(factor**2/margin == 1/base, "L39 second phase amplitude")
    require(all(pow(2, i, 3) in (1, 2) for i in range(256)) and
            1+F(5, 3) > F(5, 4)*F(5, 3), "L39 phase separation and launch error")
    print("PASS  L39 localization powers, two physical launches and limiting weights")


def l40_tame():
    # Exterior multiplication plus contraction on all increasing index lists.
    eta = (-1, 1, 1, 1)

    def clifford(a, mask):
        sign = (-1)**((mask & ((1 << a)-1)).bit_count())
        return mask ^ (1 << a), sign * (eta[a] if mask & (1 << a) else 1)

    for a, b, mask in product(range(4), range(4), range(16)):
        ma, sa = clifford(a, mask)
        mb, sb = clifford(b, mask)
        mab, sab = clifford(a, mb)
        mba, sba = clifford(b, ma)
        require(mab == mba and sb*sab+sa*sba == (2*eta[a] if a == b else 0),
                "L40 signed Clifford relation")
        require(clifford(a, ma) == (mask, eta[a]*sa),
                "L40 Euclidean adjoint of Clifford generator")

    # Pure spatial tilt. Its time row is unchanged by the plane normalization.
    c, det = F(3, 4), F(5, 4)
    require((1+c*c)/det**2 == 1 and det != 1, "L40 focus clock")
    r, sigma = F(7, 4), F(5, 8)
    alpha, d = (1-sigma)/(1+sigma), 1-sigma
    require(F(7, 16)-F(5, 12) == F(1, 48) and
            r-1-sigma-alpha/2 == F(1, 104) and
            1+alpha/2-sigma-F(1, 2) == -F(1, 104),
            "L40 two free estimates and observation margin")
    require(1+sigma+F(1, 2)-r == d < F(1, 2) and
            d+sigma == 1 and 2*d-1 == d-sigma < 0,
            "L40 commutator, high source and summable tails")
    for b in (F(7, 8), F(1), F(13, 8), F(2), F(23, 3)):
        m = int(b)
        delta = b-m
        require(1-delta > 0 and 1+delta > 0 and
                m+F(1, 4)+F(3, 4)+delta == b+1,
                "L40 adjoint summation and low output in reconstruction")
    print("PASS  L40 exterior signs, time row and higher comparison powers")


def publication():
    # Match the restricted article grammar in preview_publication.mjs.
    base = ROOT / "publication"
    master = read(base / "main.tex")
    parts = re.findall(r"\\input\{([\w/-]+)\}", master)
    expected = {f.relative_to(base).as_posix()[:-4] for f in base.rglob("*.tex")} - {"main"}
    require(set(parts) == expected and len(parts) == len(expected), "article inputs")
    require(r"\usepackage{krs}" in master and (base / "../../tex/krs.sty").is_file(),
            "shared notation")
    tex = re.sub(r"\\input\{([\w/-]+)\}", lambda m: read(base / (m[1] + ".tex")), master)
    body = tex.split(r"\maketitle")[1].split(r"\end{document}")[0]
    require(not re.search(r"\b(?:L\d{1,2}(?!\w)|M0[.]|AGENTS|STATE)\b|(?:work|notes)/"
                          r"|\\(?:mathscr|todo|input)\b|[?]{2}", body), "publication separation")
    stack = []
    for verb, env in re.findall(r"\\(begin|end)\{([^}]+)\}", tex):
        if verb == "begin":
            stack.append(env)
        else:
            require(stack and stack.pop() == env, "mismatched environment " + env)
    require(not stack, "unclosed environment")
    require(not re.search(r"(?:\\begin\{aligned\}|\\\\)\s*\[[^]\n]+\]_", body),
            "possible optional spacing argument before a bracketed norm")
    labels = re.findall(r"\\label\{([^}]+)\}", tex)
    refs = re.findall(r"\\(?:eq)?ref\{([^}]+)\}", tex)
    require(len(labels) == len(set(labels)) and set(refs) <= set(labels), "article labels")
    cites = re.findall(r"\\cite(?:\[[^\]]*\])?\{([^}]+)\}", tex)
    entries = re.findall(r"\\bibitem\{([^}]+)\}", tex)
    require(len(set(entries)) == len(entries) and set(entries) == set(cites), "article citations")
    guide = read(ROOT / "notes/publication-provenance.md")
    require(all(key in guide for key in labels), "provenance for each article label")
    for name, digest in re.findall(r"\]\(\.\./((?:publication|tex)/[\w./-]+\.tex)\) \| ([0-9A-F]{12})", guide):
        require(sha256((ROOT / name).read_bytes()).hexdigest()[:12].upper() == digest, name)
    for name in parts + ["main"]:
        require(f"](../publication/{name}.tex) | " in guide, "missing version " + name)
    # Check the bytes read by the article-only referees, before corrections.
    for report, count, number in (("L42-03-geometry", 5, "01"), ("L42-03b-energy", 6, "01"),
                                  ("L42-03d-references", 4, "01"), ("L43-03-article", 9, "02"),
                                  ("L44-02-article", 10, "03"), ("L45-03-article", 11, "04"),
                                  ("L46-03-article", 12, "05"), ("L47-03-article", 13, "06"),
                                  ("L48-03-article", 14, "07"), ("L49-03-article", 15, "08"),
                                  ("L50-03-article", 16, "09"), ("L51-03-article", 17, "10"),
                                  ("L52-03-article", 18, "11"), ("L53-03-article", 19, "12"),
                                  ("L54-03-article", 20, "13"), ("L55-03-article", 21, "14"),
                                  ("L56-03-article", 22, "15"), ("L57-03-article", 23, "16"),
                                  ("L58-03-article", 24, "17")):
        day = "2026-12-26" if int(number) <= 8 else "2026-12-27"
        submitted = ROOT / f"review/{day}-publication-{number}-submitted"
        checked = 0
        for row in read(ROOT / "work" / (report + ".md")).splitlines():
            digest = re.search(r"\b[0-9A-Fa-f]{64}\b", row)
            if not (row.startswith("|") and digest):
                continue
            name = re.search(r"(?:(?:sections/)?[\w-]+\.tex|krs\.sty)", row)
            require(name, "missing source name for " + report)
            target = (SHARED / "tex/krs.sty" if name[0] == "krs.sty" else
                      submitted / (name[0] if name[0] in ("main.tex", "references.tex")
                                   else "sections/" + Path(name[0]).name))
            require(sha256(target.read_bytes()).hexdigest() == digest[0].lower(), str(target))
            checked += 1
        require(checked == count, "review version count " + report)
    # The two independent calculations used specified parts of the prior edition.
    archived = ROOT / "review/2026-12-27-publication-13-final"
    for report, count in (("L55-01-residual", 5), ("L55-02-window", 13)):
        note = read(ROOT / "work" / (report + ".md"))
        rows = re.findall(r"^\| ([\w-]+\.tex) \| ([a-fA-F0-9]{16}) \|", note, re.M)
        require(len(rows) == count, "edition 13 input list " + report)
        for name, digest in rows:
            target = (archived if name == "main.tex" else archived / "sections") / name
            require(sha256(target.read_bytes()).hexdigest()[:16] == digest.lower(), str(target))
        for source in (ROOT / "work/L55.md", archived / "main.tex"):
            require(sha256(source.read_bytes()).hexdigest()[:16] in note.lower(), str(source))
    for table in ("L42-04-result", "M0.B2-74-result", "L43-04-result", "M0.D-88-result",
                  "L44-03-result", "L45-04-result", "M0.B2-77-result", "M0.D-89-transfer",
                  "L46-04-result", "M0.D-92-result", "L47-04-result",
                  "M0.B2-80-result", "M0.D-93-transfer", "L48-04-result",
                  "M0.D-94-force", "M0.D-95-audit", "M0.D-95b-moments", "M0.D-96-result",
                  "L49-01-angular", "L49-04-result", "M0.B2-81-variation", "M0.B2-81c-path",
                  "M0.B2-83-result", "M0.D-97-transfer", "L50-04-result",
                  "M0.D-98-adjacent", "M0.D-99-model", "M0.D-99c-signs", "M0.D-100-result",
                  "L51-04-result", "M0.B2-86-result", "M0.D-101-transfer",
                  "L52-01-higher", "L52-04-result", "M0.D-102-inner",
                  "M0.D-103-audit", "M0.D-103b-faces", "M0.D-103c-strip", "M0.D-104-result",
                  "L53-02-path", "L53-04-result", "M0.B2-87-decay", "M0.B2-89-result",
                  "M0.D-105-transfer", "L54-04-result", "M0.D-106-matched", "M0.D-107b-stress",
                  "M0.D-108-result", "L55-04-result", "M0.B2-90-angular", "M0.B2-91-audit",
                  "M0.B2-92-result", "M0.D-109-transfer", "L56-01-extension", "L56-02-cones",
                  "L56-04-result", "M0.D-110-annuli", "M0.D-111-audit", "M0.D-111b-moments",
                  "M0.D-112-result", "L57-01-lattice", "L57-02-physical", "L57-04-result",
                  "M0.B2-93-overlap", "M0.B2-94-audit", "M0.B2-94b-peak", "M0.B2-95-result",
                  "M0.D-113-transfer", "L58-01-limit", "L58-02-restart", "L58-03b-orders",
                  "L58-04-result", "M0.D-114-cubes", "M0.D-115-audit", "M0.D-115b-moments",
                  "M0.D-116-result", "M0.B2-96-dilates", "M0.B2-96b-launch",
                  "M0.B2-96c-flux", "M0.B2-97-audit", "M0.B2-97b-launch",
                  "M0.B2-97c-flux", "M0.B2-97d-local", "M0.B2-97e-caps",
                  "M0.B2-98-result", "M0.D-117-transfer"):
        for name, digest in re.findall(r"\]\(([^)]+)\) \| [^|\n]+ \| ([0-9A-F]{12}) \|",
                                       read(ROOT / "work" / (table + ".md"))):
            require(sha256((ROOT / "work" / name).read_bytes()).hexdigest()[:12].upper() == digest, name)
    for report, target in (("82-audit", "81-variation"), ("82b-tube", "81b-tube"),
                           ("82c-path", "81c-path"), ("82d-split", "82b-tube"),
                           ("85-audit", "84-selection"), ("85b-dilation", "84-selection"),
                           ("88-audit", "87-decay"), ("88b-cutoff", "87-decay"),
                           ("91-audit", "90-angular"), ("91b-optics", "90-angular"),
                           ("94-audit", "93-overlap"), ("94b-peak", "93-overlap")):
        source = ROOT / "work" / ("M0.B2-" + target + ".md")
        audit = ROOT / "work" / ("M0.B2-" + report + ".md")
        require(sha256(source.read_bytes()).hexdigest() in read(audit).lower(), str(audit))
    for report, target in (("99-model", "98-adjacent"), ("99b-graph", "98-adjacent"),
                           ("99c-signs", "98-adjacent"), ("99d-increment", "99b-graph"),
                           ("103-audit", "102-inner"), ("103b-faces", "102-inner"),
                           ("103c-strip", "103-audit"), ("107-audit", "106-matched"),
                           ("107b-stress", "106-matched"), ("107c-graphs", "107-audit"),
                           ("107c-graphs", "107b-stress"), ("111-audit", "110-annuli"),
                           ("111b-moments", "110-annuli"), ("115-audit", "114-cubes"),
                           ("115b-moments", "114-cubes")):
        source = ROOT / "work" / ("M0.D-" + target + ".md")
        audit = ROOT / "work" / ("M0.D-" + report + ".md")
        require(sha256(source.read_bytes()).hexdigest() in read(audit).lower(), str(audit))
    centers = read(ROOT / "work/M0.B2-88c-centers.md").lower()
    radial = read(ROOT / "work/M0.B2-88-audit.md")
    countertest = radial[radial.index("## 6."):radial.index("## 7.")].strip()
    require(sha256(countertest.encode()).hexdigest() in centers and
            sha256((ROOT / "work/M0.B2-88b-cutoff.md").read_bytes()).hexdigest() in centers,
            "translated profile review versions")
    edition = "2026-12-27-publication-17"
    before = (ROOT / "review/2026-12-26-publication-03-submitted/sections/reconstruction.tex")
    after = (ROOT / "review/2026-12-26-publication-03-final/sections/reconstruction.tex")
    require(before.read_bytes().count(rb"\mathcal L_") == 3 and
            before.read_bytes().replace(rb"\mathcal L_", rb"\mathsf C_") == after.read_bytes(),
            "reviewed completion symbol")
    before = ROOT / "review/2026-12-26-publication-04-submitted/sections/propagation.tex"
    after = ROOT / "review/2026-12-26-publication-04-final/sections/propagation.tex"
    chord, split, rest = read(before).partition(r"\subsection{The weighted estimate}")
    require(split and chord.count("C_0") == 4 and rest.count("C_0") == 7,
            "propagation constants in submitted text")
    amended = chord.replace("C_0", "R_0") + split + rest.replace("C_0", r"C_{\rm en}")
    amended = amended.replace(r"For any closed interval $I\subseteq J^\iota$",
                              "Let $j\\ge1$ and $a\\le|J|$. For any closed interval\n"
                              r"$I\subseteq J^\iota$")
    require(amended == read(after), "reviewed scale and constant clarifications")
    rays = read(ROOT / "review/2026-12-26-publication-05-submitted/sections/rays.tex")
    reason = r"""term is $-V^\rho V^\sigma(\bR_v)_{\sigma\beta\rho\alpha}$,
equal to $-(\bR_v)_{\alpha V\beta V}$ by the two antisymmetries."""
    corrected = r"""term is $-V^\rho V^\sigma(\bR_v)_{\sigma\beta\rho\alpha}$.
Antisymmetry in each pair gives $-(\bR_v)_{\beta V\alpha V}$.
Exchanging the pairs by \eqref{eq:coarse-curvature} gives
$-(\bR_v)_{\alpha V\beta V}$."""
    require(rays.count(reason) == 1 and rays.count(r"\paragraph{") == 3,
            "submitted optical equation and headings")
    amended = rays.replace(reason, corrected).replace(r"\paragraph{", r"\textbf{")
    require(amended == read(ROOT / "review/2026-12-26-publication-05-final/sections/rays.tex"),
            "reviewed curvature symmetry and proof headings")
    ops = read(ROOT / "review/2026-12-26-publication-06-submitted/sections/operators.tex")
    old = r"boxes used for \eqref{eq:op-box},"
    new = r"boxes used for \eqref{eq:op-box} and on the fixed annulus in" + "\n" + r"$\xi/\lambda$,"
    require(ops.count(old) == 1 and ops.replace(old, new) ==
            read(ROOT / "review/2026-12-26-publication-06-final/sections/operators.tex"),
            "fixed-annulus clarification in the reviewed separation estimate")
    submitted = ROOT / "review/2026-12-26-publication-07-submitted"
    final = ROOT / "review/2026-12-26-publication-07-final"
    for path in submitted.rglob("*.tex"):
        source = path.relative_to(submitted)
        expected_text = read(path)
        if source.name == "operators.tex":
            old = r"The second notation also denotes the integral operator in $dy$."
            expected_text = expected_text.replace(
                old, old + "\n" + r"In Fourier multipliers we write $D_x=-\mathrm i\partial_x$.")
        if source.name == "waves.tex":
            expected_text = expected_text.replace(
                "The mass is finite on the smooth graph and its size is not\n"
                r"used in \eqref{eq:wave-bounds}. Integrating the continuous",
                r"Smoothness as in \eqref{eq:smooth-class} gives" + "\n" +
                r"$\mathcal I(q,I)<\infty$. The bounds in \eqref{eq:wave-bounds}" + "\n" +
                "are independent of this mass. Integrating the continuous")
        require(expected_text == read(final / source), "edition 07 review changes " + source.name)
    submitted = ROOT / "review/2026-12-26-publication-08-submitted"
    final = ROOT / "review/2026-12-26-publication-08-final"
    for path in submitted.rglob("*.tex"):
        source = path.relative_to(submitted)
        expected_text = read(path)
        if source.name == "introduction.tex":
            old = "and proves dispersion on each optical interval. The transfer to"
            require(expected_text.count(old) == 1, "submitted dispersion scope")
            expected_text = expected_text.replace(
                old, "and proves dispersion on optical intervals satisfying\n"
                r"\eqref{eq:disp-budget}. The transfer to")
            digest = sha256((final / source).read_bytes()).hexdigest()
            require(digest in read(ROOT / "work/L49-03-article.md"), "reviewed budget qualification")
        require(expected_text == read(final / source), "edition 08 review changes " + source.name)
    submitted = ROOT / "review/2026-12-27-publication-09-submitted"
    final = ROOT / "review/2026-12-27-publication-09-final"
    for path in submitted.rglob("*.tex"):
        source = path.relative_to(submitted)
        expected_text = read(path)
        if source.name == "introduction.tex":
            old = r"and to the slope under \eqref{eq:transfer-budget}. The interval"
            require(expected_text.count(old) == 1, "submitted transfer scope")
            expected_text = expected_text.replace(
                old, r"and to the slope under the scale condition \eqref{eq:op-scales}" "\n"
                r"and the smallness assumptions \eqref{eq:transfer-budget}. The interval")
            digest = sha256((final / source).read_bytes()).hexdigest()
            require(digest in read(ROOT / "work/L50-03-article.md").lower(), "reviewed scale condition")
        require(expected_text == read(final / source), "edition 09 review changes " + source.name)
    submitted = ROOT / "review/2026-12-27-publication-10-submitted"
    final = ROOT / "review/2026-12-27-publication-10-final"
    for path in submitted.rglob("*.tex"):
        source = path.relative_to(submitted)
        require(path.read_bytes() == (final / source).read_bytes(),
                "edition 10 review changes " + source.name)
    submitted = ROOT / "review/2026-12-27-publication-11-submitted"
    final = ROOT / "review/2026-12-27-publication-11-final"
    for path in submitted.rglob("*.tex"):
        source = path.relative_to(submitted)
        require(path.read_bytes() == (final / source).read_bytes(),
                "edition 11 review changes " + source.name)
    submitted = ROOT / "review/2026-12-27-publication-12-submitted"
    final = ROOT / "review/2026-12-27-publication-12-final"
    for path in submitted.rglob("*.tex"):
        source = path.relative_to(submitted)
        expected_text = read(path)
        if source.name == "introduction.tex":
            old = """keep smooth approximations on the common interval. The normal
variation of a graph solves a Jacobi equation. The associated
estimate along paths of compatible data is used first to compare
smooth solutions on physical cones and then to pass to the limit."""
            new = """keep smooth approximations on the common interval. In a smooth
variation through exact solutions the normal component solves
the homogeneous Jacobi equation. For finite increments along
paths of compatible data we retain the quadratic error as a
source. The resulting estimates allow us to compare smooth
solutions on physical cones and then to pass to the limit."""
            require(expected_text.count(old) == 1, "submitted Jacobi description")
            expected_text = expected_text.replace(old, new)
            digest = sha256((final / source).read_bytes()).hexdigest()
            require(digest in read(ROOT / "work/L53-03-article.md").lower(),
                    "reviewed distinction between variations and increments")
        elif source.name == "comparison.tex":
            require(expected_text.count("subsec:increments") == 1, "submitted path label")
            expected_text = expected_text.replace("subsec:increments", "subsec:path-increments")
            digest = sha256((final / source).read_bytes()).hexdigest()
            require(digest in read(ROOT / "work/L53-03-article.md").lower(), "reviewed path label")
        require(expected_text == read(final / source), "edition 12 review changes " + source.name)
    submitted = ROOT / "review/2026-12-27-publication-13-submitted"
    final = ROOT / "review/2026-12-27-publication-13-final"
    for path in submitted.rglob("*.tex"):
        source = path.relative_to(submitted)
        require(path.read_bytes() == (final / source).read_bytes(),
                "edition 13 review changes " + source.name)
    submitted = ROOT / "review/2026-12-27-publication-14-submitted"
    final = ROOT / "review/2026-12-27-publication-14-final"
    for path in submitted.rglob("*.tex"):
        source = path.relative_to(submitted)
        require(path.read_bytes() == (final / source).read_bytes(),
                "edition 14 frozen text " + source.name)
    submitted = ROOT / "review/2026-12-27-publication-15-submitted"
    final = ROOT / "review/2026-12-27-publication-15-final"
    for path in submitted.rglob("*.tex"):
        source = path.relative_to(submitted)
        require(path.read_bytes() == (final / source).read_bytes(),
                "edition 15 frozen text " + source.name)
    submitted = ROOT / "review/2026-12-27-publication-16-submitted"
    final = ROOT / "review/2026-12-27-publication-16-final"
    for path in submitted.rglob("*.tex"):
        source = path.relative_to(submitted)
        require(path.read_bytes() == (final / source).read_bytes(),
                "edition 16 frozen text " + source.name)
    archive = ROOT / "review" / (edition + "-final")
    submitted = ROOT / "review" / (edition + "-submitted")
    expected_inputs = {Path(name + ".tex") for name in parts + ["main"]}
    for folder in (submitted, archive):
        require({p.relative_to(folder) for p in folder.rglob("*.tex")} == expected_inputs,
                "edition 17 input list " + folder.name)
    for source in expected_inputs:
        path, final_input = submitted / source, archive / source
        if source == Path("main.tex"):
            old = "A common time of existence depends only on the initial timelike margin and"
            new = "For fixed $s$, a common time of existence depends only on the\ninitial timelike margin and"
            require(read(path).count(old) == 1 and read(path).replace(old, new) == read(final_input),
                    "edition 17 abstract lifespan qualifier")
            digest = sha256(final_input.read_bytes()).hexdigest()
            require(digest in read(ROOT / "work/L58-03-article.md").lower(),
                    "edition 17 amended abstract reviewed")
        else:
            require(path.read_bytes() == final_input.read_bytes(),
                    "edition 17 frozen section " + source.name)
    previous = archive
    edition = "2026-12-27-publication-18"
    submitted = ROOT / "review" / (edition + "-submitted")
    archive = ROOT / "review" / (edition + "-final")
    for folder in (submitted, archive):
        require({p.relative_to(folder) for p in folder.rglob("*.tex")} == expected_inputs,
                "edition 18 input list " + folder.name)
    changed = {p.as_posix() for p in expected_inputs
               if (previous / p).read_bytes() != (submitted / p).read_bytes()}
    require(changed == {"main.tex", "sections/theorem.tex", "sections/introduction.tex",
                        "sections/operators.tex", "sections/transfer.tex", "sections/counting.tex",
                        "sections/short.tex", "sections/cones.tex"}, "L60 edited inputs")
    def principal(root):
        return re.findall(r"\\begin\{theorem\}[\s\S]*?\\end\{theorem\}",
                          read(root / "sections/theorem.tex"))
    require(len(principal(previous)) == 1 and principal(previous) == principal(submitted),
            "L60 scope and theorem")
    require(read(previous / "sections/cones.tex").replace("R_j", r"\mathcal Y_j")
            == read(submitted / "sections/cones.tex"), "L60 cone notation")
    submitted_sha = sha256(re.sub(
        r"\\input\{([\w/-]+)\}", lambda m: read(submitted / (m[1] + ".tex")),
        read(submitted / "main.tex")).encode()).hexdigest()
    require(submitted_sha.startswith("62012dd23672") and
            sha256(tex.encode()).hexdigest().startswith("cbe73a55e8c0"),
            "L60 submitted or revised source")
    copy_edits = {
        "main.tex": (
            "comparison in a negative norm gives uniqueness without a spacetime\nestimate on the competing graph.",
            "comparison in a negative norm gives uniqueness without any\nadditional spacetime bound on the competing graph."),
        "sections/theorem.tex": (
            "included time faces. No spacetime estimate is imposed on the\ncompeting solution.",
            "included time faces. No additional spacetime estimate is imposed\non the competing solution."),
        "sections/rays.tex": (
            "By averaging choose a single $t_*\\in I^\\circ$ for all initial",
            "Here $t_*$ denotes the launch time of the optical functions.\nThe initial face for the energy estimate may be different.\nBy averaging choose a single $t_*\\in I^\\circ$ for all initial"),
        "sections/counting.tex": (
            "frequencies in $G$. On any measurable $S'\\subseteq K$,\n$d'=|S'|$, we have",
            "frequencies in $G$. For the fixed list of exponents and profiles\nand any measurable $S'\\subseteq K$, $d'=|S'|$, we have"),
    }
    for source in expected_inputs:
        if source.as_posix() in copy_edits:
            old, new = copy_edits[source.as_posix()]
            before = read(submitted / source)
            require(before.count(old) == 1 and before.replace(old, new) == read(archive / source),
                    "L60 final clarification " + source.name)
        elif source == Path("sections/introduction.tex"):
            digest = sha256((archive / source).read_bytes()).hexdigest()
            require(digest in read(ROOT / "work/L60-09b-amendment.md").lower(),
                    "L60 radial band clarification reviewed")
            before = read(submitted / source).splitlines()
            after = read(archive / source).splitlines()
            require(before[:163] == after[:163] and before[165:174] == after[166:175]
                    and before[177:] == after[180:], "L60 scope of overview amendment")
        else:
            require((submitted / source).read_bytes() == (archive / source).read_bytes(),
                    "edition 18 frozen section " + source.name)
    print("PASS  L60 publication inputs, theorem and notation")
    for name in parts + ["main"]:
        source = Path(name + ".tex")
        require((archive / source).read_bytes() == (base / source).read_bytes(),
                "publication archive mismatch " + name)
    page = ROOT / "review" / (edition + ".html")
    html = read(page)
    version = sha256(tex.encode()).hexdigest()[:12].upper()
    require(version in html and "<script" not in html, "stale or active publication preview")
    groups = re.findall(r"\$([^$]+)\$|\\\[([\s\S]*?)\\\]|"
                        r"\\begin\{equation\}\\label\{[^}]+\}([\s\S]*?)\\end\{equation\}", body)
    formulas = [next(v.strip() for v in row if v) for row in groups]
    actual = [fromstring(eq).find(".//{*}annotation").text.strip()
              for eq in re.findall(r"<math\b[\s\S]*?</math>", html)]
    require(actual == formulas, "MathML annotation order or text")
    plain = re.sub(r"<math\b[\s\S]*?</math>", "", html)
    require("\\" not in plain and "Poincaré" in plain, "unrendered TeX in reading copy")
    # The class numbers equations by section and all theorem statements together.
    section = subsection = equation = theorem = 0
    numbers = {}
    headings = re.compile(r"\\(section|subsection)\{[^{}]*\}\\label\{([^}]+)\}|"
                          r"\\begin\{(equation|theorem|lemma|proposition|remark)\}\\label\{([^}]+)\}")
    for heading, key, env, label in headings.findall(body):
        if heading == "section":
            section += 1
            equation = subsection = 0
            numbers[key] = str(section)
        elif heading == "subsection":
            subsection += 1
            numbers[key] = f"{section}.{subsection}"
        elif env == "equation":
            equation += 1
            numbers[label] = f"({section}.{equation})"
        else:
            theorem += 1
            numbers[label] = str(theorem)
    require(set(numbers) == set(labels), "unrecognized article numbering")
    # Structural inventory of references in the technical body. An earlier
    # numbered section can still use an unstated hypothesis or a circular argument.
    sections = re.split(r"\\section\{[^{}]*\}\\label\{([^}]+)\}", body)
    chunks = [r"\label{" + k + "}" + v for k, v in zip(sections[1::2], sections[2::2])]
    owner = {key: i for i, chunk in enumerate(chunks, 1)
             for key in re.findall(r"\\label\{([^}]+)\}", chunk)}
    require(set(owner) == set(labels), "unassigned article label")
    inventory = read(ROOT / "notes/publication.md").split("### Theorem and dependency inventory")[1]
    inventory = inventory.split("## Section register")[0]
    rows = re.findall(r"^\| (\d+) \| ([\d–]+) \| ([\d, –]+) \|", inventory, re.M)
    require(len(rows) == len(chunks) == 19 and theorem == 50, "edition 18 statement inventory")
    for i, (chunk, row) in enumerate(zip(chunks, rows), 1):
        idx = [numbers[k] for k in re.findall(
            r"\\begin\{(?:theorem|lemma|proposition|remark)\}\\label\{([^}]+)\}", chunk)]
        uses = re.findall(r"\\(?:eq)?ref\{([^}]+)\}", chunk)
        earlier = sorted({owner[k] for k in uses if 1 < owner[k] < i})
        require(idx and row == (str(i), idx[0] if len(idx) == 1 else idx[0]+"–"+idx[-1],
                                ", ".join(map(str, earlier)) or "–"),
                "technical reference inventory in section " + str(i))
        if i > 1:
            require([k for k in uses if owner[k] > i] == (["sec:energy"] if i == 2 else []),
                    "review forward cross-reference in section " + str(i))
    print("PASS  publication statement ranges and explicit earlier technical references")
    equations = re.findall(r'<div class="formula" id="([^"]+)">.*?<small>([^<]+)</small>', html, re.S)
    require(dict(equations) == {k: v for k, v in numbers.items() if v.startswith("(")},
            "offline equation numbering")
    crossrefs = re.findall(r'<a href="#([^"]+)">([^<]+)</a>', html.split("</nav>")[-1])
    visible = [(key, number) for key, number in crossrefs if key in numbers]
    require(visible == [(key, numbers[key]) for key in refs], "offline cross-references")
    require(not re.search(r'<mi mathvariant="(?!normal)', html), "unsupported MathML letter style")
    ids = re.findall(r'\bid="([^"]+)"', html)
    require(len(ids) == len(set(ids)) and set(ids) == set(labels) | {"bib-" + b for b in entries},
            "rendered identifiers")
    links = re.findall('href="([^"]+)"', html)
    for url in links:
        if url.startswith("#"):
            require(url[1:] in ids, "unknown article anchor " + url)
        elif not url.startswith("https://"):
            require((page.parent / url).is_file(), url)
    require(all(links.count("#bib-" + key) == cites.count(key) for key in entries),
            "missing citation in review copy")
    for tag in ("p", "section", "span", "div", "math", "h2", "h3", "em", "a"):
        require(html.count("</" + tag + ">") == len(re.findall("<" + tag + r"\b", html)), tag)
    print(f"PASS  publication {version}, {len(actual)} MathML round trips, "
          f"{len(labels)} labels, {len(entries)} bibliography entries")


def l43_sources():
    # The splitting frequency has exponents (3/2,-3) in (M,E_t).
    for M, E in [(F(1), F(0)), (F(0), F(1))]:
        cut = 3*M/2 - 3*E
        require(M/2 + E + cut/3 == M, "L43 lower input up to the split")
        require(3*M + 2*E - 4*cut/3 == M + 6*E, "L43 two high returns")
    for gamma in (F(2, 3), F(17, 24), F(3, 4)):
        delta = gamma - F(1, 2)
        require(F(3, 2)-delta == 2-gamma, "L43 residual")
        # Conjugate the output min(1,theta*2^(l-j)) by a centered weight.
        for j, l, center, s in product(range(8), range(8), (0, 4, 11), (0, 1, 5)):
            n = l-j
            w = F(abs(l-center)-abs(j-center), 8)
            entry = min(0, n-s) + w - gamma*n
            up, down = 1-gamma-F(1, 8), gamma-F(1, 8)
            require(up >= F(1, 8) and down >= F(13, 24), "L43 weight gaps")
            require(entry <= (up*n-s if n <= 0 else min(0, n-s)-down*n),
                    "L43 displacement diagonal")
    for tau, s in product((F(-1), F(-2, 3), F(0), F(3, 4), F(1)), (0, F(1, 3), 1)):
        left, right = max(0, -tau), min(1, 1-tau)
        require(0 <= left+s*tau <= right+s*tau <= 1, "L43 translated time faces")
    print("PASS  L43 optical split, centered weights and both time faces")


def l44_reconstruction():
    # Scale the larger of two separated input and output blocks to radius one.
    for gap in range(4, 16):
        smaller = F(2, 2**gap)
        require(F(1, 2)-smaller >= F(3, 8) and 2+smaller <= F(17, 8),
                "L44 separated support including the ball")
        for gamma in (F(2, 3), F(17, 24), F(3, 4)):
            delta = gamma-F(1, 2)
            # Binary exponents before and after the maximal admissible weight ratio.
            up = gap*(gamma+delta-(1+gamma))
            down = -gap*(1+gamma+gamma)
            require(up+gap*(1-gamma) == -F(gap, 2) and
                    down+gap*gamma == -gap*(1+gamma), "L44 zero gaps")
    print("PASS  L44 separated supports and both closed weight exponents")


def l45_propagation():
    # Data tails use a two-power multiplier. The projected difference
    # uses only one low power and no high power, after each time supremum.
    for gamma in (F(2, 3), F(17, 24), F(3, 4)):
        for up, down in [(F(1, 8), F(1, 8)), (1-gamma, gamma)]:
            gap = min(1-gamma-up, gamma-down)
            require(2-gamma-up >= 1 and 2+gamma-down >= 2,
                    "L45 face leakage at both weight equalities")
            if up == F(1, 8):
                require(gap >= F(1, 8), "L45 centered displacement loss")
            else:
                require(gap == 0, "L45 displacement needs open gaps")
        for sigma in (F(1, 12), gamma, F(15, 16)):
            shift = sigma-gamma
            require(min(1-gamma-max(0, shift), gamma-max(0, -shift))
                    >= min(sigma, 1-sigma, F(1, 4)), "L45 order change")
            for ell in range(7):
                capped = [gamma*ell + shift*min(ell, k) for k in range(7)]
                if shift > 0:
                    require(capped == sorted(capped) and capped[-1] == sigma*ell,
                            "L45 monotone rescaling")
    # Both signs point into the slab even when the scale fills the slab.
    for sign in (1, -1):
        for t in (F(1, 2), F(1-sign, 2)):
            for tau in (F(1, 64), F(1, 8)):
                require(0 < t+sign*tau < 1, "L45 inward average")
    print("PASS  L45 inward support, face leakage, displacement gaps and order change")


def l46_rays():
    # Two independent graph jets with horizontal reference. Compare the
    # projected vector and the corrected null error using exact fractions.
    def dot(a, b):
        return sum(x*y for x, y in zip(a, b))

    def flat(a):
        return [-a[0], *a[1:]]

    def Q(a):
        return 1+dot(a, flat(a))

    def raise_index(a, z):
        return [x-y*dot(z, flat(a))/Q(a) for x, y in zip(flat(z), flat(a))]

    for sign in (1, -1):
        for v, V in [([F(3, 5), 0, 0, 0], [F(5, 4), sign, 0, 0]),
                     ([0, F(3, 4), 0, 0], [1, sign*F(4, 5), 0, 0])]:
            c = dot(v, V)
            Y = [x+c*y for x, y in zip(flat(V), v)]
            require(dot(Y, V) == 0 and raise_index(v, Y) == V, "L46 coarse null ray")
            q = [F(1, 7), -F(2, 9), F(1, 13), F(2, 15)]
            dh = [x-y for x, y in zip(q, v)]
            projected = [x+c*y for x, y in zip(Y, dh)]
            vh = dot(dh, V)
            U = raise_index(q, q)
            require(raise_index(q, projected) == [x-vh*y for x, y in zip(V, U)],
                    "L46 tangential projection")
            # Vary S by a rank one tensor annihilating V. Take A diagonal.
            r = [V[1], -V[0], 1, 0]
            av = [(2*i-1)*x for i, x in enumerate(V)]
            for scale, h in product((-11, 0, 37), (0, F(1, 23), -F(1, 17))):
                dc = [scale*x*dot(r, raise_index(v, v))+y/Q(v) for x, y in zip(r, av)]
                require(dot(dc, V) == dot(av, V)/Q(v), "L46 Hessian cancellation")
                full = [x+h*y for x, y in zip(projected, dc)]
                expected = (-vh**2/Q(q)+2*h*(dot(av, V)/Q(v)-vh*dot(dc, U))
                            + h*h*dot(dc, raise_index(q, dc)))
                require(dot(full, raise_index(q, full)) == expected, "L46 signed phase error")
    for M, d in product((1, 4, 256), (F(1), F(1, 4), F(1, 1024))):
        require(M*d/(1+M*d) <= 1, "L46 label commutator integral")
    print("PASS  L46 two null directions, projected phase, Hessian cancellation and labels")


def l47_operators():
    # Test the frequency divergence on Xi = xi + s (p(xi) + a c(xi)).
    # A quadratic p tests the cofactor derivatives and orientation off axis.
    def determinant(A):
        return sum(A[0][j]*(A[1][(j+1) % 3]*A[2][(j+2) % 3] -
                            A[2][(j+1) % 3]*A[1][(j+2) % 3]) for j in range(3))

    def chord(x, s, t):
        a = [t, -3*t, 2*t]
        c = 2*x[0]+5*x[1]-x[2]
        p = [x[0]*x[1], x[1]*x[2], x[2]*x[0]]
        p = [p[i]+a[i]*c for i in range(3)]
        J = [[x[1], x[0], 0], [0, x[2], x[1]], [x[2], 0, x[0]]]
        A = [[int(i == j)+s*(J[i][j]+a[i]*[2, 5, -1][j])
              for j in range(3)] for i in range(3)]
        det = determinant(A)
        flux = [determinant([[p[i] if j == k else A[i][j] for j in range(3)]
                             for i in range(3)]) for k in range(3)]
        require(all(sum(A[i][j]*flux[j] for j in range(3)) == det*p[i] for i in range(3)),
                "L47 adjugate applied to the replaced column")
        return [det, *flux]

    # Exact derivative at zero for polynomials of degree at most four.
    def diff(f):
        return (f(-2)-8*f(-1)+8*f(1)-f(2))/12

    x = [F(-1, 7), F(2, 5), F(4, 3)]
    for s in (F(0), F(3, 7), F(1)):
        rows = [chord(x, s, t) for t in (F(-1, 5), F(0), F(1, 5))]
        require(all(u-2*v+w == 0 for u, v, w in zip(*rows)), "L47 affine chord dependence")
        for t in (F(0), F(2, 17)):
            div = 0
            for i in range(3):
                div += diff(lambda h: chord([v+h*(j == i) for j, v in enumerate(x)], s, t)[i+1])
            require(div == diff(lambda h: chord(x, s+h, t)[0]), "L47 frequency divergence")
    for n, m in product((0, 1, 17, 1234), repeat=2):
        require((1+n+m)**2 >= (1+n)*(1+m), "L47 split reciprocal weights")
    require(2*5 > 8 and 5 > 4 and 4 > 3 and 5+4 == 9, "L47 modes and cube sums")
    print("PASS  L47 cofactor divergence, affine parameter and cube summation powers")


def l48_waves():
    # Test the projected inverse with a self-adjoint off-diagonal error
    # that does not commute with the velocity weight. Include equality.
    for r, factor, u, v in product((F(1, 8), F(1), F(9, 4)), (0, F(2, 3), 1),
                                   (-4, -1, 0, 3), (-5, 0, 1, 7)):
        b2 = min(1, r)**2
        a = factor*b2
        x, y = 2*u+a*v, 2*r*r*v+a*u
        require((x, y/r**2) == (2*u+a*v, 2*v+a*u/r**2), "L48 left weighting")
        require(x*x+(y/r**2)**2 >= u*u+v*v, "L48 weighted complementary rows")
        require(b2*(u*u+v*v) <= u*x+v*y and b2*(u*x+v*y) <= x*x+y*y,
                "L48 compressed inverse and minimum norm")
    for wave, radius, sign in product((2, 32, 65536), (F(1, 8), F(2, 3), F(5)), (-1, 1)):
        rho = wave*radius
        require((-wave*radius**2, sign*radius) == (-rho**2/wave, sign*rho/wave),
                "L48 homogeneous wave factors")
    for M, wave, d in ((1, 2, F(1)), (2, 2, F(1, 16)), (32, 1024, F(1, 2))):
        for slopes in ((0, 0, 0), (0, 1, 0), (8, 2, 1)):
            sq = d*sum(x*x for x in slopes)/3
            mass = sq/M
            require(wave*sq/M**2 == F(wave, M)*mass and M*d*mass == d*sq,
                    "L48 integrated principal cost")
    print("PASS  L48 weighted inverse, homogeneous labels and integrated wave cost")


def l49_dispersion():
    # Dyadic strips with their two radial integrations by parts.
    for exponent in range(-6, 24):
        separation = F(2)**exponent
        total = sum(F(1, 4)**k*min(1, 2**k/separation) for k in range(40))
        require(total*(1+separation) <= 4, "L49 radial sum")
    for wave, M, tau, V in product((16, 512), (1, 8), (F(1, 8), F(1)), (0, F(1, 4), 3)):
        J = F(M, wave)*V
        for r in (tau/2, tau, 2*tau):
            require(wave*(tau+r)*J/(M*tau) <= 3*V, "L49 polar cap budget")
    for a in (F(1, 3), *(F(i, 28) for i in (7, 8, 9, 11, 12, 13))):
        b, pp, beta = 1/(F(1, 2)+a), 1/(1-a), 2*a
        require(1 < b < 2 and 2/b-1 == beta and pp*(2-beta) == 2, "L49 interpolation")
        for n, l in product(range(-4, 5), repeat=2):
            require(n+l-pp*(n+(1-beta)*l) == -(pp-1)*(n-l), "L49 time levels")
    print("PASS  L49 radial sum, cap budget and ordinary time exponents")


def l50_transfer():
    # Cell weights and estimates for the low column, including the ball.
    for j, l in product(range(1, 24), range(30)):
        a, mu = F(1, 2**j), 2**l
        require(a*min(1/a, mu)**2 == F(mu, 2**abs(j-l)), "L50 squared cell kernel")
        x = a*mu
        require(min(1, x*x) <= x*min(1, x), "L50 coefficient tail")
        if j < 4:
            require(min(1, x) >= F(1, 8), "L50 short low blocks")
        else:
            require(2*2**(j-3) < 1/(2*a), "L50 excluded low product")
    for freq in (F(2)**i for i in range(-30, 31)):
        profile = min(freq**2, freq**-2)
        require(profile/freq <= 1, "L50 flat transverse and longitudinal multipliers")
    for u, v, w in product(range(-2, 3), repeat=3):
        for x, y, z in ((1, -2, 0), (0, 2, 1), (-2, 2, 2)):
            curl = (y*w-z*v)**2 + (z*u-x*w)**2 + (x*v-y*u)**2
            require(curl == (x*x+y*y+z*z)*(u*u+v*v+w*w) - (x*u+y*v+z*w)**2,
                    "L50 transverse projection")
    print("PASS  L50 local weights, support, flat multipliers and curl projection")


def l51_partition():
    # Exact piece densities for several constant arrays of block suprema.
    cases = ((), ((0, F(1, 2**40)),), ((8, F(1, 64)),),
             ((0, F(1, 3)), (1, F(1, 2)), (2, F(1, 4)), (3, F(1, 8))),
             ((4, F(1, 16)), (9, F(1, 128)), (15, F(1, 512))))
    saw = set()
    for values, d in product(cases, (F(1), F(1, 2**20))):
        mass = sum(d*2**l*x**2 for l, x in values)
        require(0 <= mass <= 1, "L51 test mass")
        coarse = [d*sum(2**min(k, l)*x for l, x in values)**2/2**k for k in range(23)]
        crossings = {}
        for j in range(1, 23):
            wave = 2**j
            k0 = 2*j//3
            require(2**(3*k0) <= wave**2 < 2**(3*k0+3), "L51 fixed floor")
            admissible = [k for k in range(j+1) if 2**(3*k)*d <= wave**2*coarse[k]]
            k = max(admissible, default=0)
            M = 2**k
            u, v = M*M*d/wave, wave*coarse[k]/M
            require(u*v == M*d*coarse[k], "L51 optical product")
            if not admissible:
                saw.add("empty")
                require(v <= u == d/wave, "L51 left boundary")
            elif k == j:
                saw.add("last")
                require(u <= v == coarse[j], "L51 right boundary")
            else:
                crossings[k] = crossings.get(k, 0)+1
                require(u <= v < 16*u and u*v*v == wave*d*coarse[k]**2,
                        "L51 interior crossing")
                if u == v:
                    saw.add("tie")
        require(max(crossings.values(), default=0) <= 2, "L51 multiplicity")
        if 2 in crossings.values():
            saw.add("double")
    require(saw == {"empty", "last", "tie", "double"}, "L51 crossing coverage")
    for gap in (F(1, 12), F(1, 48), F(1, 4096)):
        gamma = F(2, 3)+gap
        rho = 2*gamma-1
        require(F(1, 3)-rho == -2*gap and rho*3 == 1+6*gap, "L51 time powers")
        require(F(1, 4)-2*gap >= F(1, 12) and 1-gamma-F(1, 8) >= F(1, 8),
                "L51 envelope margins")
    print("PASS  L51 fixed and optimized counts, exact crossings and time powers")


def l52_integer():
    # L52-01 §5. Algebra at a single jet in the basis L, Lbar, e2, e3.
    # The arrays are Theta and its covariant derivative. Only d_0 Theta is nonzero.
    idx = range(4)
    h = ((0, F(-1, 2), 0, 0), (F(-1, 2), 0, 0, 0),
         (0, 0, 1, 0), (0, 0, 0, 1))
    theta = ((1, 0, 1, 0), (0, -1, 0, 0), (1, 0, 0, 0), (0, 0, 0, 0))
    jet = tuple(tuple(int(i == j == 0) for i in idx) for j in idx)

    def curvature(a, b, i, j, left, right):
        return sum(h[a][r]*(left[r][i]*right[b][j]-left[r][j]*right[b][i]) for r in idx)

    def pairing(left, right):
        return sum(h[a][i]*h[b][j]*left[a][b]*right[i][j]
                   for a, b, i, j in product(idx, repeat=4))

    tr = pairing(theta, theta)
    require(tr == F(-1, 2), "L52 signed trace")
    first = other = differentiated = 0
    for i, j, a in product(idx, repeat=3):
        first -= h[i][j]*curvature(a, j, i, 0, theta, theta)*jet[a][0]
        other -= 2*h[i][j]*curvature(a, 0, i, 0, theta, theta)*int(j == a == 0)
        if j == 0:
            differentiated -= 2*h[i][j]*theta[a][0]*(
                curvature(a, 0, i, 0, jet, theta)+curvature(a, 0, i, 0, theta, jet))
    base = -2*pairing(jet, theta)*theta[0][0]-tr*jet[0][0]
    require(first == F(1, 4) and differentiated == F(1, 2) and
            base+first+2*other+differentiated == F(11, 4), "L52 commuted divergence")
    for d in range(2, 14):
        for a, b in product(range(1, d), repeat=2):
            c = d+1-a-b
            if c < 1:
                continue
            for k, l, i in ((-2, -2, -7), (4, -1, -2), (7, 7, 7), (8, 3, 2)):
                # Remove top H^d and the lower half derivatives.
                require(a*k+b*l+c*i-d*k-F(l+i, 2) <= F(l+i-2*k, 2),
                        "L52 homogeneous cubic exponent")
    print("PASS  L52 signed trace, derivative slot, curvature derivative and cubic powers")


def l53_comparison():
    # Put the largest time reciprocal shift on the lowest input,
    # including ball and all ties. Test both branches of the block minimum.
    for indices in product(range(5), repeat=3):
        lo, _, hi = sorted(range(3), key=indices.__getitem__)
        a = [F(2, 7), F(2, 7), F(3, 7)]
        a[lo] += F(1, 28)
        a[hi] -= F(1, 28)
        require(sum(a) == 1 and sum(F(1, 2)-v for v in a) == F(1, 2)
                and a[2] > F(1, 3) and max(a) < F(1, 2), "L53 mixed Holder and ball")
        for gamma in (F(2, 3), F(17, 24), F(3, 4)):
            order = [gamma, gamma, F(1)]
            shift = [gamma-F(2, 3), gamma-F(2, 3), F(0)]
            require(all(0 <= s <= 2*v/3 for s, v in zip(shift, a))
                    and sum(shift)+sum(a)/3 == 2*gamma-1, "L53 short time minimum")
            exponent = sum((7*v/3-b+s)*i for v, b, s, i in zip(a, order, shift, indices))
            i, l, j = indices
            require(exponent == F(indices[lo]-indices[hi], 12)
                    and exponent <= -F(abs(i-j)+abs(l-j), 24), "L53 three block gap")
    # Nonzero shift. Test the two time rows against the oriented current.
    a00, a01, a11 = -F(5, 4), F(1, 3), F(2, 3)
    v, vt, vx, f, fx, g = map(F, (7, -2, 5, 3, -4, 6))
    wt = -(g+a01*fx)/a00
    pi = -(a00*vt+a01*vx)
    require(-(a00*wt+a01*fx) == g and
            f*(a00*vt+a01*vx)-v*(a00*wt+a01*fx) == v*g-f*pi,
            "L53 terminal momentum")
    require(wt*(a00*vt+a01*vx)+fx*(a01*vt+a11*vx) ==
            vt*(a00*wt+a01*fx)+vx*(a01*wt+a11*fx),
            "L53 cancellation in current divergence")
    for order, k in ((F(-3, 4), 1), (F(0), 1), (F(5, 3), 2), (F(25, 4), 7)):
        for j, l in product(range(6), repeat=2):
            raw = 2*order*(j-l)+2*(k*(l-j) if l <= j else j-l)
            tail = -2*((k-order)*(j-l) if l <= j else (1+order)*(l-j))
            require(raw == tail and (j == l or tail < 0), "L53 high and low tails")
    print("PASS  L53 three-factor powers, terminal momentum and real-order kernels")


def l54_completion():
    # A nonzero shift, an indefinite spatial inverse, and null and strict sides.
    # The first two slopes also give null sides for one orientation each.
    for v, w, sign in product((F(2), F(-2), F(0), F(1, 2)), (F(2), F(-3)), (-1, 1)):
        q = 1+w*w-v*v
        n2, shift, d2 = q/(1+w*w), v*w/(1+w*w), 1/(1+w*w)
        a2 = (1-sign*shift)**2/n2
        require(0 < n2 <= 1 and abs(shift) < 1 and a2 >= d2 > 0
                and a2-d2 == (v-sign*w)**2/q, "L54 moving side")
        a, d = sqrt(a2), sqrt(d2)
        for u, z, screen in ((1, -1, 0), (1, 1, 0), (-3, 2, 7)):
            side = a*(u*u+z*z+screen*screen)/2+d*u*z
            split = (a+d)*(u+z)**2/4+(a-d)*(u-z)**2/4+a*screen**2/2
            require(abs(side-split) < 1.e-12 and split >= 0, "L54 stress split")
    for v, w, dv, dw, t in product((0, 1), (1, 2), (0, F(-1, 2)), (0, 1), (0, F(1, 2), 1)):
        q0, q1 = 1+w*w-v*v, 1+(w+dw)**2-(v+dv)**2
        qt = 1+(w+t*dw)**2-(v+t*dv)**2
        require(qt == (1-t)*q0+t*q1-t*(1-t)*(dw*dw-dv*dv)
                and qt >= min(q0, q1)-(dv*dv+dw*dw)*F(1, 4), "L54 plane segment")
    require(1-2**2+2**2 == 1 and 1-2**2 < 0, "L54 distant planes")
    for radius in (F(1, 1024), F(1), F(2048)):
        for t in (F(1), F(5, 4), F(3, 2)):
            s = t*radius
            require(F(1, 3) <= (2*radius-s)/s <= 1, "L54 collar stretches")
    for b, k in ((F(17, 10), 2), (F(7, 4), 2), (F(2), 3), (F(25, 4), 7)):
        for j, l in product(range(8), repeat=2):
            u = k if j > l else 0
            raw = (b-1)*j+(1+u)*l-u*j-b*l
            tail = -(k+1-b)*(j-l) if l < j else -(b-1)*(l-j)
            require(raw == tail and (j == l or tail < 0), "L54 time derivative kernel")
        r = min(b, F(7, 4))
        rho, gap = 2*r-3, r-F(5, 3)
        require(0 < 1-rho and rho == F(1, 3)+2*gap and 3*rho == 1+6*gap,
                "L54 normalized observation")
    print("PASS  L54 physical cone, distinct planes, collar and uniform tails")


def l55_short():
    # Check the physical time coefficient with a shift and both possible
    # signs of the longitudinal spatial block of the spacetime inverse.
    for v, w, dv, dw in product((F(-2), F(0), F(1, 2)), (F(-3), F(2)), (0, 1), (-1, 1)):
        q = 1+w*w-v*v
        h00, h01, h11 = -1-v*v/q, v*w/q, 1-w*w/q
        solved = (2*v*w*dv+(1-v*v)*dw)/(1+w*w)
        require(q > 0 and h00*solved+2*h01*dv+h11*dw == 0, "L55 physical time row")
    # At output radius 2^k from comparable inputs at 2^l use the Fourier
    # supremum of the product. The homogeneous shell sum continues below 1.
    for j, l in product((2, 11, 24), range(32)):
        for k in (-32, -1, 0, l, l+2):
            raw = 2*min(0, l-j)-F(7, 3)*l+F(k, 2)
            loss = (F(1, 6) if l <= j else F(11, 6))*abs(j-l)
            require(raw == -F(11, 6)*j-loss+F(k-l, 2), "L55 homogeneous shell gain")
    theta, a, a1, b = F(9, 5), F(67, 100), F(269, 400), F(251, 250)
    require(F(16, 9) < theta < F(11, 6) and F(2, 3) < a < a1 < 3*theta/8
            and 1 < b < 3*a/2, "L55 strict window")
    for j in (2, 11, 100, 399, 400, 751):
        for l in range(int(b*j)+1):
            k = (2*l)//3
            require(a*j-k >= (a-2*b/3)*j > 0 and 1+l <= 2*(1+k),
                    "L55 coarse index gap")
        require(int(b*j)+1-j > (b-1)*j > 0, "L55 geometric tail above smoothing")
    require(F(1, 4)-2*F(1, 32) == F(3, 16), "L55 centered envelope gap")
    print("PASS  L55 physical time row, negative returns, recovered range and upper tail")


def l56_cones():
    # Match the interior jets and the trace of the adjoint velocity test.
    coeff = (-10, 40, -45, 16)
    for order in (-1, 0, 1, 2):
        require(sum(c*F(-i)**order for i, c in enumerate(coeff, 1)) == 1,
                "L56 reflection moment")
    require(1+sum(F(c, i) for i, c in enumerate((6, -8, 3), 1)) == 4,
            "L56 three-copy velocity test")
    for radius, i in product((F(1, 2), F(3, 5), F(1)), range(1, 5)):
        require(radius-i*F(1, 32) >= F(3, 8), "L56 inner collar")
        s = F(i, 64)
        adj = (radius+s/i)**2/((radius-s)**2*i)
        require(adj*i*(radius-s)**2 == (radius+s/i)**2, "L56 adjoint volume")
    require(2-F(5, 3)-F(1, 32) == F(29, 96)
            and F(5, 3)-F(1, 32) == F(157, 96), "L56 two weight gaps")
    theta = F(9, 5)
    for cost in (1, 7, 21):  # C_4 = 2^cost
        limit = (F(11, 6)-theta)/(2*cost)
        for j in (2, 10, 1000, 10000):
            start, end = limit/4, min(limit, limit/4+F(1, j+1))
            for h in ((start-end)/2, (end-start)/2):
                a = (start+end)/2
                rad = 1-F(1, 2**j)-a
                require(rad-h-(end-a-h) == 1-F(1, 2**j)-end >= F(1, 2),
                        "L56 signed advance to fixed target")
            require(F(11, 6)-limit*cost > theta and limit <= F(1, 4),
                    "L56 strict first exit")
    print("PASS  L56 reflection, adjoint trace, weighted returns and signed first exit")


def l57_assembly():
    require(F(3, 4) < 1 and F(5, 4)+F(5, 8) < 2 and F(5, 8) > F(1, 2),
            "L57 lattice, partition and open cone margin")
    # The covector time component includes the shear before undoing n.
    slope, velocity, det = F(3, 4), F(3, 4), F(5, 4)
    shift, lapse = slope*velocity/det**2, 1/det
    require(lapse**2*det**2 == 1+slope**2-velocity**2, "L57 volume")
    for ft, fy in ((F(2), F(-3)), (F(0), F(1))):
        qt, qx = (ft-shift*fy)/lapse, fy/det
        require(lapse*qt+det*shift*qx == ft and det*qx == fy, "L57 time trace")
    for b in (F(1, 2), F(2, 3), F(5, 3), F(7, 4), F(2), F(101, 7)):
        ceil_b = -(-b//1)
        d = 2*(int(b/2)+1)
        require(ceil_b-1 <= b <= ceil_b and 0 < b < d, "L57 derivative orders")
        for j, k, l in ((0, 1, 0), (2, 4, 7), (8, 8, 0), (21, 3, 4)):
            u = j-k-l
            require(b*j-d*max(0, u) ==
                    b*(k+l)-(d-b)*max(0, u)-b*max(0, -u), "L57 physical returns")
    for r in (F(5, 3)+F(1, 4096), F(7, 4)):
        gap, rho = r-F(5, 3), 2*r-3
        require(0 < rho < 1 and 1+6*gap-rho == F(2, 3)+4*gap and
                4*F(3, 4) == 3 and 2*(r-F(3, 2)) == rho, "L57 interval powers")
    print("PASS  L57 slab, shear, cutoff returns and physical scaling")


def l58_flow():
    # The common-plane extension must correct both rows, including the
    # derivative of the height cutoff. Test the signed cancellation on its collar.
    for chi, grad in ((F(1), F(0)), (F(1, 3), F(-4, 5)), (F(0), F(0))):
        y, h, dh, vel = F(-5, 8), F(9, 13), F(7, 2), F(-7, 6)
        def trace(pt, px):
            return chi*(vel-pt), chi*(dh-px)+grad*(h-px*y)
        p0, p1 = F(1, 7), F(-2, 5)
        dt, dx = F(-1, 8), F(3, 5)
        f, g = trace(p0+dt, p1+dx)
        require((f+chi*dt, g+(chi+grad*y)*dx) == trace(p0, p1),
                "L58 common plane and cutoff derivative")
    require(F(5, 4) < F(15, 8)-F(1, 2) < F(3, 2), "L58 two cone faces")
    for a in (F(5, 3)+F(1, 4096), F(7, 4), F(5)):
        r = min(a, F(7, 4))
        gap = r-F(5, 3)
        require(0 < gap <= F(1, 12) and 4*F(3, 4)-3 == 0, "L58 sixth power")
        for b in (a+1, F(9), F(101, 7)):
            k = int(b)+1
            require(b > a and k-b > 0 and 1+b > 0 and k+1-b > 0 and b-1 > 0,
                    "L58 two real order and two time kernel gaps")
    print("PASS  L58 fixed planes, collar terms and higher order tails")


def d121_curvature():
    # Cancel the common Fourier factors. Only spatial slots enter the inverse.
    for xi, a, w in product(((7, 2, -1, 0), (0, 2, 5, -3), (-4, 0, 0, 3)),
                            ((1, 0, 0, 0), (-2, 1, 3, -1), (3, -5, 0, 4)),
                            ((1, 1, 0, 0), (1, -1, 0, 0), (1, 0, F(3, 5), F(4, 5)))):
        norm = sum(x*x for x in xi[1:])
        u = F(sum(xi[k]*a[k] for k in range(1, 4)), norm)
        transport = u*sum(x*y for x, y in zip(w, xi))
        curl = sum(w[i]*xi[k]*(xi[k]*a[i]-xi[i]*a[k])
                   for k in range(1, 4) for i in range(4))/F(norm)
        require(transport + curl == sum(x*y for x, y in zip(w, a)), "D-121 signed projection")

    # Both primitives have the same exterior derivative on a difference mode.
    p, q = (-5, 0, 3, 4), (-5, 0, -3, 4)
    diff = [x-y for x, y in zip(p, q)]
    require(p[0]+p[1] == q[0]+q[1] and
            all(sum(x*x for x in a[1:]) == a[0]**2 for a in (p, q)), "D-121 plane pair")

    def wedge(a, b, i, j):
        return a[i]*b[j]-a[j]*b[i]

    for i, j in product(range(4), repeat=2):
        require(wedge(diff, q, i, j) == wedge(diff, p, i, j) == wedge(p, q, i, j),
                "D-121 ordered primitive")
    require(wedge(p, q, 2, 0)+wedge(p, q, 2, 1) == -30, "D-121 longitudinal resonance")
    print("PASS  D-121 spatial inverse, ordered primitives and equal longitudinal frequencies")

    # Powers of nu for the derivative and modulus errors relative to X,
    # and the shifted faces relative to beta_0.
    ell, high = F(9, 4), F(2)
    require((5*ell/6-high, ell-7*high/6, ell/3-high+1) == (-F(1, 8), -F(1, 12), -F(1, 4)),
            "D-121 derivative, modulus and shifted faces")
    require(ell-high-1 == -F(3, 4), "D-121 local time collar")
    # Powers of m relative to X. The sufficient mass also needs p_m^(-2).
    outer, gap, mass = -F(1, 8), -F(1, 2), -F(3, 8)
    require(outer+gap == -F(5, 8) and outer+mass == gap and mass-1 == -F(11, 8),
            "D-121 removed pairs and full-loss exception count")
    print("PASS  D-121 coefficient, transport and exceptional mass powers")

    # Antisymmetry with L=T+N, Lbar=T-N and opposite transverse slots.
    require(wedge((1, 1), (1, -1), 0, 1) == -2, "D-122 null orientation")
    # Unit-test outputs fall below D. Dilate both null covectors by the same factor.
    for D in (4, 16, 256):
        L, scale = 8*D, 2*D
        require(2 <= D and 2*D < 2*scale <= L and 2*scale**2 <= L**2,
                "D-122 off-resonant passband")
        require(2 <= D**2 and (2*D)**2 < 2*scale**2 <= L**2,
                "D-122 transverse passband")
    print("PASS  D-122 null orientation and cutoff examples")

    # The exponent loss from the square roots of the frequency weights
    # is at most a quarter of the separation plus one endpoint constant.
    for bottom, top in ((4, 12), (36, 40), (13, 35)):
        def loss(i):
            return F(max(0, bottom-i, i-top), 2)
        for k in range(bottom-2, top+1):
            for n in range(top+19):
                gap = abs(k-n)
                exponent = -F(gap, 2) + (loss(k)+loss(n))/2
                require(exponent <= 1-F(gap, 4), "D-123 weighted primitive kernel")
    # The bad-fragment count times the two log factors in the singleton cost.
    require(-F(5, 8)+2 == F(11, 8), "D-123 weighted exception budget")
    print("PASS  D-123 square weights, tails and singleton excess")
    # The sum branch at fixed external cutoffs. Its raw symbol does not
    # share the instantaneous estimate of the free difference branch.
    for mu in (2, 8, 32):
        for rho in (8*mu, 128*mu):
            h = rho*(rho-mu) - (mu-rho)*rho
            size = F(h*h, mu*rho**3)
            require(F(rho, mu) <= size <= 4*F(rho, mu), "D-122c equal signs")
    print("PASS  D-122c sum-branch multiplier on opposite spatial directions")


def d124_returns():
    # Two possible admissible charges on each time step. Verify a greedy
    # subdivision against the minimum over all allowed cut points.
    for word in product(((1, 3), (3, 1), (2, 2)), repeat=6):
        end = len(word)

        def fits(left, right):
            return min(sum(x[k] for x in word[left:right]) for k in (0, 1)) <= 4

        cuts = [0]
        while cuts[-1] < end:
            right = cuts[-1] + 1
            while right < end and fits(cuts[-1], right + 1):
                right += 1
            cuts.append(right)
        idx = [sum(c <= t for c in cuts) for t in range(end)]
        for left in range(end):
            cost = [0]
            for right in range(left + 1, end + 1):
                cost.append(1 + min(cost[v-left] for v in range(left, right) if fits(v, right)))
                gap = idx[right-1] - idx[left]
                require(gap-1 <= cost[-1] <= gap+1, "D-125d restricted interval count")
            if left == 0:
                require(cost[-1] == len(cuts)-1, "D-125d minimal subdivision")
    print("PASS  D-125d variable cutoff and boundary cells")

    # Z = P M / lambda, M^2 = lambda P / d. Ignore dyadic rounding.
    for nu in (64, 128):
        for d in (F(1), F(1, 4), F(1, 16)):
            for P in (1, 3, 8):
                lam = nu**3
                screen2 = lam * P / d
                require(P**2*screen2/lam**2 == F(P, nu)**3/d, "D-125d recurring mass")
    # Track powers in F*, m, h at a near-maximizer.
    powers = (F(1), F(0), F(1, 3))
    mass = tuple(F(3, 2)*(v-int(i == 1))-F(int(i == 2), 2) for i, v in enumerate(powers))
    trace = tuple((u-v)/2 for u, v in zip(mass, powers))
    require(trace == (F(1, 4), -F(3, 4), -F(1, 6)), "D-125d first successor")
    print("PASS  D-125d quantile charge and first successor powers")

    # Closed plane rows (time derivative, three spatial derivatives).
    # The exterior derivative identity has a sign in the exchanged order.
    for xi, eta in (((3, 4, 0), (3, -4, 0)), ((1, 2, 2), (0, 0, 5))):
        x, y = isqrt(sum(i*i for i in xi)), isqrt(sum(i*i for i in eta))
        for eps, eps2 in product((-1, 1), repeat=2):
            A = (-eps*x, *xi)
            B = (-eps2*y, *eta)
            K = tuple(v+w for v, w in zip(A, B))
            for i, k, u in product(range(4), repeat=3):
                require((A[i]*B[k]-A[k]*B[i])*B[u] == (K[k]*A[i]-K[i]*A[k])*B[u],
                        "D-125c closed row ordering")
            screen = sum(t*t for t in K[2:])
            angle = sum((F(eps*v, x)-F(eps2*w, y))**2 for v, w in zip(xi, eta))
            require(screen - (K[0]+K[1])*(K[0]-K[1]) == -eps*eps2*x*y*angle,
                    "D-125c null signs")
    print("PASS  D-125c closedness sign and both temporal branches")

    # Polynomial exponents of m and p_m. Cubic angular mesh and squared strip.
    sig = -F(1, 4)
    for sigma, log_factor in ((sig, 0), (0, 1)):
        gain = sigma/4 + F(log_factor, 8)
        mesh = 3*gain
        require(sigma + F(log_factor, 2) - mesh == gain, "D-125e exterior error")
        for y in (0, sigma):
            band = F(2, 3)*(mesh-y)
            require(2*(mesh-y-band) == band, "D-125e squared energy balance")
    gain = sig/4
    require(F(13, 4) + 2*gain + sig/3 > 3, "D-125e longitudinal width")
    direct = F(1, 2) + sig/2 + gain
    require((direct, direct+sig, direct+1) == (F(5, 16), F(1, 16), F(21, 16)),
            "D-125e direct, nested and marked powers")
    print("PASS  D-125e strip, time integral and marked powers")


def a08_paths():
    # Common signed quadratic. Include zeros and a terminal partial block.
    for d in (1, 2, 3):
        size = 4*d + 1
        blocks = [range(i, min(i+d, size)) for i in range(0, size, d)]
        alpha = [((i+1) % 4) for i in range(size)]
        masses = [sum(alpha[i] for i in block) for block in blocks]
        def entry(i, k):
            return (-1)**(i+k)*(1+abs(i-k))

        total = sum(alpha[i]*alpha[k]*entry(i, k)
                    for i, k in product(range(size), repeat=2) if abs(i//d-k//d)>1)
        expectation = F(0)
        for bits in product((0, 1), repeat=len(blocks)+1):
            marked = [b for b, mass in enumerate(masses)
                      if mass and bits[b:b+2] == (1, 0)]
            for b, c in product(marked, repeat=2):
                if b == c:
                    continue
                require(abs(b-c)>1, "A-09 neighboring marks")
                sample = sum(F(alpha[i]*alpha[k], masses[b]*masses[c])*entry(i, k)
                             for i in blocks[b] for k in blocks[c])
                expectation += F(masses[b]*masses[c], d)*sample
        require(16*d*expectation == total*2**(len(blocks)+1), "A-09 sparse signed sum")
    print("PASS  A-09 common samples, signs and incomplete blocks")

    # Weighted time intervals for a directed graph in increasing time.
    edges = [(i, k) for i in range(5) for k in range(i+2, 5)]
    for mask in product((0, 1), repeat=len(edges)):
        arrows = [pair for pair, active in zip(edges, mask) if active]
        weights = (2, 0, 4, 1, 3)
        start = []
        for k in range(len(weights)):
            start.append(max((start[i]+weights[i] for i, j in arrows if j == k), default=0))
        require(all(start[i]+weights[i]<=start[k] for i, k in arrows), "A-09 arrow-free layers")
        longest = max(sum(weights[i] for i in seq) for seq in
                      ([i for i in range(5) if select[i]] for select in product((0, 1), repeat=5))
                      if all(pair in arrows for pair in zip(seq, seq[1:])))
        require(max(a+w for a, w in zip(start, weights)) == longest, "A-09 chain length")
    print("PASS  A-09 weighted reach and layers")

    # Dyadic area bound at the crossing of h/d and X*(nu/b)^(3/2)*sqrt(d).
    for u, v, w in product((1, 2, 7), repeat=3):
        h, x, ratio = F(1, u**3), F(1, v**3), F(w**2)
        split = F(v**2, u**2*w**2)
        require((h/split)**2 == x**2*ratio**3*split and
                h/split == ratio/(u*v**2), "A-09b pair area")
    print("PASS  A-09b flat pair area balance")

    # Unrounded scales with y'/m=a^2, h=b^6, n=nu*h^(1/3)/m.
    for nu, a, b, m in product((2**12, 2**30), (F(1,2), F(1,17)), (F(1), F(1,3)), (13, 71)):
        lam, h = nu**3, b**6
        count, coarse = nu*a**2, nu**2*a/b**3
        require(coarse**2*h == lam*count and count*coarse/lam == a**3/b**3,
                "A-09d quantile mass")
        radius = h*m/(nu*b**2)
        fixed_sq = lam/radius
        require((F(m*lam, nu)**2)/fixed_sq == m**3*b**4, "A-09d moving tube coefficient")
    powers = [F(3, 2)]
    for _ in range(3):
        powers.append(F(3, 2)*(1+powers[-1]))
    require(powers[1:] == [F(15, 4), F(57, 8), F(195, 16)], "A-09d depth powers")
    print("PASS  A-09c and A-09d quantiles, tube coefficient and finite depth")


def d128_currents():
    # Orthonormal frame, signature (-+++), Y = (1,1,0,0).
    for u, v, w, z in product(range(-2, 3), repeat=4):
        trace = -u*u + v*v + w*w + z*z
        s00 = u*u + F(trace, 2)
        sy0 = s00 + u*v
        sy1 = (u+v)*v - F(trace, 2)
        norm = sy1**2 + (u+v)**2*(w*w+z*z)
        require(2*sy0 == (u+v)**2+w*w+z*z and sy0**2 == norm,
                "D-129d null current")
        require(sy0+sy1 == (u+v)**2 and sy0 >= 0, "D-129d generator contraction")
    print("PASS  D-129d signed stress and two positive currents")

    # Each first failing parent pays one count. Test the two geometric crossovers
    # in radius powers and the incoming sums on nonuniform dyadic charge trees.
    first, second = F(1,3), F(3,5)
    require(first == (1-first)/2 and (1-second)/2 == second*first == F(1,5),
            "D-129d leaf balance")
    for charges in product((0, 1, 3), repeat=8):
        total = sum(charges)
        if total == 0:
            continue
        for r in (F(1, 2), F(1, 16), F(1, 256)):
            stack = [(0, 8)]
            counts = {}
            while stack:
                i, span = stack.pop()
                t = F(span, 8)
                mass = F(sum(charges[i:i+span]), total)
                if t*mass*mass > r and span>1:
                    stack.extend([(i, span//2), (i+span//2, span//2)])
                elif span < 8:
                    counts[t] = counts.get(t, 0)+1
            for t, num in counts.items():
                require(num*t <= 1 and num*num*r <= 8*t, "D-129d disjoint split parents")
    print("PASS  D-129d stopped intervals, incoming masses and radius powers")

    # Powers of nu in L^(2/3) R^(4/5), and m in the two D-128 thresholds.
    for radius, gain in ((2, F(1,10)), (F(31,16), F(1,20))):
        require(F(2,3)*F(9,4)-F(4,5)*radius == -gain, "D-129d tube margin")
    for eta, nested in ((-F(3,8), 0), (-F(1,8), -F(1,4))):
        require(1-F(1,8)+nested+eta == F(1,2), "D-128 event thresholds")
        require(-1-eta < eta-F(1,8), "D-129d unmarked event")
    print("PASS  D-128 direct and nested costs, D-129d contraction gain")

    # A common shifted profile, angular and projected screen exponents.
    sig = -F(1, 4)
    for e in (sig, sig/2, F(0)):
        a = (sig+e)/2
        require(sig-a+e/2 == sig/2 and 2*a-e == sig,
                "D-129b mismatch shell")
    require(1+sig-F(1, 2) == F(1,4) and 1+2*sig == F(1,2),
            "D-129b direct and nested ratios")
    require(F(15,7)*F(7,3) == 5 and 10*F(7,3) > 13+6,
            "D-129 transverse high threshold")
    require(1+F(1,4)+F(3,8)+1 == F(21,8), "D-129 remaining signed band")
    print("PASS  D-129 high cutoffs and D-129b angular margins")

    # The integrated velocity error is charged once per leaf and reappears
    # with R/t per length, starting at the smallest non-root length t > R/8.
    for n in range(30):
        r = F(1, 2**n)
        require(sum(r*2**k for k in range(n+3)) < 16, "D-129e velocity error")
    require(F(3,2)-2 < -F(1,10) and -F(1,10)/2 == -F(1,20),
            "D-129e mixed charge")
    # m exponents. The marking at kappa separates the two frequency prices.
    kappa = -F(1,4)
    require(1-kappa == F(5,4) and 0 < -2*kappa < 1 and 1+2*kappa > 0,
            "D-129c marked price and separation")
    require(F(3,2)-F(3,4) == F(3,4) and F(3,2)*F(2,3) == 1,
            "D-129c two-label subdivision and short spans")
    print("PASS  D-129c marked observations and D-129e causal averaging")


def g12_physical():
    # Scaled samples, compatible height and translated field, including the ball.
    r = F(5, 3)
    delta = r - F(3, 2)
    for d, l in product(range(17), repeat=2):
        field = (2 - r) * max(0, d - l) + r * max(0, l - d)
        primitive = (2 - r) * d + delta * l
        require(min(field, primitive) >= delta * abs(d - l),
                "G-13d lattice return")
    for b, t, x, outside in ((r, 0, F(1, 2), 0), (r - 1, 0, F(1, 2), -1),
                             (F(1, 2), F(1, 2), 0, -delta)):
        require(t + 3 * x - b + outside == -delta, "G-13b physical dilation")
        require(min(4 - b, b) >= F(1, 2) and 4 - b >= 2,
                "G-13b separate interval suprema")
        require(min(2 - b, b, delta, F(1, 4)) > F(1, 8), "G-13d envelope slack")
        require(min(2 - b, b, F(1, 4)) - delta == F(1, 12),
                "G-14d residual decay with the exact data exponent")
    # Remaining powers of m for the main grid at length m/nu.
    d, M, x, log_cost = 1, -10, 4, 1
    children = F(d + 2 * x, 3)
    require((M + d + x, x - M, children) == (-5, 14, 3),
            "G-05 deformation, uncorrected forcing and adaptive count")
    require(children + log_cost + M + d + x == -1 and log_cost == d,
            "G-05 residual and principal prices")
    require(F(d - x, 3) + log_cost == 0,
            "G-05 heavy length and Holder count")
    require(1 + F(1, 3) == 2 * (r - 1) and 1 - F(1, 3) == 2 - 2 * (r - 1),
            "G-05 return on long and short intervals")
    for n, a, l in product(range(9), repeat=3):
        require(4 * max(0, n - l) + max(0, l - a) >= max(0, n - a),
                "G-13b tail contraction")
    # Tilting affects the spatial/time Jacobians independently of the dilation.
    for n, det, R in product((F(1, 9), F(1, 2), F(1)), (1, 2, 7),
                             (F(1, 2), F(1, 128))):
        require((R**3 / (n * det)) * n * det / R**3 == 1,
                "G-13b physical time face")
        require((R / n)**3 * R**7 * (n / R) * (det / R**3)**3 == det**3 / n**2,
                "G-13c cubed price after projection")
    for t, s in product((F(i, 8) for i in range(-4, 5)), repeat=2):
        require(2 <= 3 - abs(t - s) and 3 < 4 - max(abs(t), abs(s)),
                "G-13e common base and output")
    print("PASS  G-12 sampled traces, tails, time faces and physical observation powers")


def g08_localization():
    # Side normal along x1, arbitrary spatial tilt in the x1,x2 plane.
    for v, w1, w2, eps in product((0, F(-3, 5), F(4, 3)), (-1, 0, 2),
                                    (0, F(1, 2), 2), (-1, 1)):
        g = F(1 + w1**2 + w2**2)
        q = g - v**2
        if q <= 0:
            continue
        n2 = q / g
        beta = v * w1 / g
        require(0 < n2 <= 1 and 1 - eps * beta > 0, "G-09 face orientation")
        a2, d2 = (1 - eps * beta)**2 / n2, 1 - w1**2 / g
        require(a2 - d2 == (v - eps * w1)**2 / q, "G-09 signed moving flux")
    # A shifted comparison can cross the older launch in either time direction.
    for sign, a, b in product((-1, 1), range(8), range(8)):
        start, target = F(2, 3), F(2, 3) + sign * F(7, 8)
        old, new = start + sign * F(a, 8), start + sign * F(b, 8)
        base = 1 - abs(new - start)
        require(max(abs(old - new), abs(target - old)) < 1 and
                base - abs(target - new) == 1 - abs(target - start), "G-09e fixed ball")
    r = F(5, 3)
    rho = r - F(3, 2)
    for i, l in product(range(12), range(-11, 12)):
        centered = (1 - rho) * max(-l, 0) + rho * max(l, 0) + (2 - r) * i
        require(centered >= rho * abs(l - i), "G-09b centering and cutoff")
        if l >= 0:
            field = (2 - r) * max(i - l, 0) + r * max(l - i, 0)
            require(field >= rho * abs(l - i), "G-09b rescaled field")
    # G-09d (4) before inversion of the annular derivative.
    for a in (F(11, 28), F(12, 28), F(13, 28)):
        connection = 3 * (F(1, 2) - F(2, 7) + F(1, 6) - (F(1, 2) - a))
        require(max(2 * a, connection) <= 7 * a / 3, "G-09d mixed exponents")
    # Central phases in units of pi in the compact velocity example.
    for k in (3, 7, 101, 1009):
        speed = 1 - F(1, 2 * k)
        require(speed**2 >= F(1, 2) and 2 * k * speed == 2 * k - 1,
                "G-09f time phase separation")
    print("PASS  G-08 cone orientation, shifted launches, extension, Hessian and phase powers")


def g04_endpoint():
    # Apply the exponential weights before taking the separate suprema.
    slopes = F(1, 3), F(2, 3)
    require(min(s - F(1, 4) for s in slopes) == F(1, 12), "G-05d reciprocal weight")
    for b in range(1, 19):
        for j, l in product(range(b, b + 7), range(b)):
            if 2 * l < b:
                require(2 * (j - l) * slopes[0] >= F(b, 3), "G-05c squared low input")
            require(F(j - l, 2) == F(b - l, 2) + F(j - b, 2), "G-05d trace tail")
    # Jacobi normal product. Any tie can use the original order of slots.
    base = [F(2, 7), F(2, 7), F(3, 7)]
    for indices in product((0, 1, 4, 13), repeat=3):
        lo, _, hi = sorted(range(3), key=indices.__getitem__)
        a = base.copy()
        a[lo] += F(1, 28)
        a[hi] -= F(1, 28)
        require(sum(a) == 1 and min(a) >= F(1, 4) and max(a) < F(1, 2),
                "G-05b Jacobi time exponents")
        powers = [7 * x / 3 - y for x, y in zip(a, (F(2, 3), F(2, 3), F(1)))]
        require(sum(i * p for i, p in zip(indices, powers)) == -F(max(indices) - min(indices), 12),
                "G-05b Jacobi frequency gain")
    # Count the radius for terminal variation, smoothing and fixed target separately.
    for propagation, cutoff in product((1, 2, 19), (F(1, 2), F(1), F(3))):
        smooth = F(1)
        negative = target = smooth / (2 * propagation)
        tails = negative / max(1, cutoff)
        radius = min(tails, target / (2 * propagation))
        require(cutoff * radius <= negative and propagation * negative <= smooth / 2 and
                propagation * radius <= target / 2 and propagation * target <= smooth / 2,
                "G-05e restart radii")
    # G-06 (R1)–(R3). Keep m for the logarithm and P=m^a for the time grid.
    for a in (1, 3):
        length, mass, cutoff = a, 4 * a, -10 * a
        children = F(length + 2 * mass, 3)
        deformation = cutoff + length + mass
        heavy = 1 + F(length - mass, 3)
        waves = 1 - length
        require(children == 3 * a and deformation == -5 * a and
                children + deformation == -2 * a, "G-06 residual subdivision power")
        require(heavy == waves and mass - cutoff == 14 * a, "G-06 grid and forcing")
        charge = F(3, 2) + waves
        require(charge == (F(-1, 2) if a == 3 else F(3, 2)), "G-06 whole-mark excess")
    print("PASS  G-04 endpoint envelope powers, Jacobi triples, restart radii and D2 grid")


def a20_grid():
    # Frozen signed lines, including a nontrivial lapse and shift.
    for n, beta in [(F(1), F(0)), (F(9, 8), F(1, 20))]:
        for sign in (-1, 1):
            rho = F(5)
            tau = beta*rho-sign*n*rho
            other = beta*rho+sign*n*rho
            for t, b in [(1, 0), (0, 1), (-1, 2), (tau, 1)]:
                line = (t-b*other)/(tau-other)
                require(line*tau+(b-line)*other == t, "A-21e signed trace")
            for v in [F(1), F(3, 5), F(-3, 5), F(-1)]:
                # Y = T + v e1 + sqrt(1-v^2) e2, direction of root = sign e1.
                require((tau-beta*rho)/n+rho*v == -sign*rho*(1-sign*v),
                        "A-21f frozen contraction")
    print("PASS  A-21e signed root and A-21f frozen null factor")

    # Ordered powers of nu and m on the nonheavy grid, up to fixed constants.
    def powers(*items):
        return tuple(sum(c*t[i] for c, t in items) for i in (0, 1))
    lam, coarse, length, mass, angle = (3, 0), (2, -10), (-1, 1), (-1, 4), (0, -40)
    high_count = powers((F(1, 3), lam), (F(1, 3), length), (F(2, 3), mass))
    low_count = powers((F(1, 3), coarse), (F(1, 3), length), (F(2, 3), mass))
    require(high_count == (0, 3) and low_count[0] == -F(1, 3)
            and powers((1, length), (1, mass), (1, coarse)) == (0, -5)
            and powers((2, coarse), (1, length), (-1, lam)) == (0, -19),
            "A-21d counts and A-21f deformation")
    forcing = powers((1, lam), (1, mass), (-1, coarse))
    require(forcing == (0, 14) and powers((1, forcing), (1, angle)) == (0, -26)
            and powers((1, forcing), (-F(1, 3), coarse))[0] < 0
            and powers((1, lam), (-2, coarse), (-F(2, 3), length))[0] < 0,
            "A-21f signed error, corrected observation and A-21d collar")
    require(80-500 <= -40 and high_count[1]+1-2*2 == 0
            and powers((-F(1, 3), lam), (1, (0, 1)), (-1, length)) == (0, 0),
            "A-21e residual, main trace and grid length")
    # mu_l D_l^2 / c_l^2 versus nu^-1, then charge high data per parent.
    exceptions = 1-F(2, 3)
    require(exceptions == F(1, 3) and exceptions-1 == -F(2, 3)
            and 1+F(1-4, 3) == 0 and 1-F(9, 2)*F(2, 9) == 0,
            "A-21d exceptional times, heavy and short spans")
    print("PASS  A-21d grid, A-21e summation and A-21f optical exponents")


def d136_angles():
    # Flat stress sign and the two relative-energy expansions of D-137.
    dot = lambda a, b: sum(x*y for x, y in zip(a, b))
    rows = [(p, v) for p in (-2, 0, 1, 3) for v in
            [(0, 0, 0), (1, 0, 0), (0, 2, 1), (2, 2, -1)]]
    for (p, u), (q, v) in product(rows, repeat=2):
        a, b, c = dot(u, u), dot(v, v), dot(u, v)
        x = tuple(q*i-p*l for i, l in zip(u, v))
        deficit4 = (p*p+a)*(q*q+b)-4*p*q*c
        require(deficit4 == dot(x, x)+a*b-c*c+(p*q-c)**2
                == 2*dot(x, x)+(a-p*p)*(b-q*q) and deficit4 >= 0,
                "D-137 relative stress")
        # Twice the trace of the spatial interaction matrix at unit radius.
        pressure2 = ((a-3*F(a-p*p, 2))*(b+q*q)
                     + (b-3*F(b-q*q, 2))*(a+p*p)-4*p*q*c)
        if p == q == 0 and u == v and a == 1:
            require(pressure2 == -1, "D-137 negative coincidence pressure")
    require(2*(F(2, 3)-F(23, 30)) == -F(1, 5), "D-137 conditional trace price")
    print("PASS  D-137 relative energy, pressure and conditional exponent")

    # Powers of nu for phase averaging. Test an exact longitudinal match.
    shift = F(1, 128)
    require(12*shift-F(1, 8) == -F(1, 32) and -shift/2 == -F(1, 256)
            and 2*shift-F(1, 8) < -F(1, 32), "D-137b phase and kernel loss")
    for sign in (-1, 1):
        p, r = (30, 2, 0), (30, 9, 0)
        k = p[1]-r[1]
        def mismatch(y):
            a = (0, k/2-y, k/2)
            b = (0, -k/2-y, k/2)
            return sign*(sqrt(dot(p, p))-sqrt(dot(r, r))-sqrt(dot(a, a))+sqrt(dot(b, b)))
        require(mismatch(0)*mismatch(-2) < 0 and p[0] == r[0] and k != 0,
                "D-137b time resonance with nonzero transfer")
    print("PASS  D-137b modulation width and two time signs")

    # One projected slot is transverse. Square it before paying the other by B.
    for v, w in product([(1, 0), (F(3, 5), F(4, 5)), (-1, 0), (0, -1)], repeat=2):
        for u in [(0, 0), (F(5, 13), F(12, 13)), (1, 0), (0, 1), v, w]:
            require(min(dot(u, v), dot(u, w)) <= sqrt((1+dot(v, w))/2),
                    "D-137c direction selection")
        diff = tuple(i-l for i, l in zip(v, w))
        require(dot(diff, v)-dot(diff, w) == dot(diff, diff), "D-137c strip sign")
    h0 = F(5, 6)
    require(F(7, 3)*(h0-1) == -F(7, 18) and F(2, 3)-h0 == -F(1, 6)
            and 2*(F(2, 3)-h0)/2 < -F(1, 10), "D-137c ordered observation powers")
    print("PASS  D-137c direction, strip and spatial frequency prices")

    for a in (F(11, 28), F(12, 28), F(13, 28)):
        b = 7*a/3-F(2, 3)
        require(0 < b < 1 and b+F(1, 2) == 7*a/3-F(1, 6)
                and 2*a <= 7*a/3 and 2*a < 1, "D-137d high coefficient and high returns")
    require(F(7, 3)*F(1, 28) == F(1, 12) and 3*3-2*8 == -7,
            "D-137d redistribution and spatial tail")
    print("PASS  D-137d mixed norms and two-row tail")

    # D-137e (9) and D-137f (3) in a slice-orthonormal frame. Both orders
    # and both input signs, including equal longitudinal components.
    directions = ((1, 0, 0), (0, -1, 0), (0, 0, 1),
                  (F(1, 3), F(2, 3), F(-2, 3)), (0, F(3, 5), F(4, 5)))
    for n, u, v in product(directions, repeat=3):
        for sign, a, b in product((-1, 1), (1, 3, 4), (1, 3, 4)):
            spatial = tuple(sign*(a*i-b*l) for i, l in zip(u, v))
            t, z = sign*(b-a), dot(n, spatial)
            screen2 = dot(spatial, spatial)-z*z
            omega_over_lapse = t+z
            require(screen2 >= 0 and
                    screen2+omega_over_lapse*(z-t) == 2*a*b*(1-dot(u, v)),
                    "D-137e signed screen and lapse")
            if n == directions[0] and u == directions[1] and v == directions[2] and a == b:
                require(omega_over_lapse == 0 and screen2 == 2*a*b,
                        "D-137f transverse exact resonance")
    for shift, tail in ((5, 1), (8, 4)):
        width = tail-shift
        require(width == -4 and width+F(5, 4)+1 == -F(7, 4)
                and 2*(width+F(5, 4)) < -F(7, 4) and F(-6, 6) < -F(1, 2),
                "D-137e/f profile width, relative error and velocity comparison")
    print("PASS  D-137e/f screen relation, resonance and separation powers")

    # In D-138e (R), measure h and the two kernel radii relative to mu.
    for ratio in (F(1, 4), F(1, 2), F(1), F(2), F(4)):
        overlap = min(1, ratio**3)
        recovery = F(overlap)/min(1, ratio)
        projection = F(min(1, ratio**3))/ratio
        require(recovery <= 1 and projection == min(1/ratio, ratio**2) <= 1
                and (recovery == 1) == (ratio >= 1), "D-138i overlap and projection")
    # Powers of mu from the normalized slot, then of nu for mu >= c nu^2.
    slot = 2-2*F(2, 3)-1
    low = F(7, 3)*(h0-1)
    error = max(low, F(2, 3)-1)
    require(slot == -F(1, 3) and low < error == slot
            and 2*error == -F(2, 3) and slot/2 == -F(1, 6), "D-139 improved exponent")
    print("PASS  D-138i convolution price and D-139 observed mass gain")


def a16_visits():
    # Exponents in (m, p_m) at the ordinary mark, and at the two cost thresholds.
    for p in (2, 3):
        kappa = (F(-1, 4), -p)
        require((1+2*kappa[0], 2*kappa[1]) == (F(1, 2), -2*p)
                and (-2*kappa[0], -2*kappa[1]) == (F(1, 2), 2*p)
                and -2*3*kappa[0]/3 == F(1, 2), "A-17 marker and crossover")
        require(3-kappa[0]-3*F(17, 12) == -1 and -kappa[1]-p == 0,
                "A-17 cubed envelope and multiplicity")
    require(1-F(2, 3)-F(7, 24) == F(1, 24) and F(7, 12)-F(1, 2) == F(1, 12),
            "A-17 propagated weight margins")
    print("PASS  A-17 marker, price and exponential margins")

    # Finite model of (5). Fix one background octave, so length grows as
    # 2^j and the price falls as 2^-j. The offset changes with the octave.
    for seed in range(9):
        accepted, pending = [], {}
        for j in range(7):
            length = 2**j
            for i in range((seed+j*j) % length, 256-length+1, length):
                if (i//length+2*j+seed) % 5 == 0:
                    continue
                cell = (i, i+length, j)
                hit = next((d for d in accepted if d[0] < i+length and i < d[1]), None)
                if hit is None:
                    accepted.append(cell)
                    pending[cell] = F(1, length)
                else:
                    pending[hit] += F(1, length)
        require(all(cost <= F(3, 2**j) for (_, _, j), cost in pending.items()),
                "A-17 disjoint packing and geometric rejections")
    print("PASS  A-17 packing across frequencies")

    # Entries have two signs of the real observation. Compute full optima
    # by using each signed part separately, then check the short deletion.
    gap = (2, -1, 0, 0, -1, 0, 2, 0)
    vis = (0, 0, 3, -2, 0, 1, 0, -3)
    both = tuple(x+y for x, y in zip(gap, vis))
    for v in (gap, vis, both):
        for sign in (-1, 1):
            z = [max(sign*x, 0)**2 for x in v]
            for n in (1, 2, 3):
                kept = sum(x*y for i, x in enumerate(z) for l, y in enumerate(z)
                           if abs(i-l) > n)
                block = max(sum(z[i:i+n+1]) for i in range(0, len(z), n+1))
                require(0 <= sum(z)**2-kept <= 3*block*sum(z),
                        "A-17d original greedy mask")
    for sign in (-1, 1):
        gap_y, vis_y, all_y = (sum(max(sign*x, 0)**2 for x in v)
                               for v in (gap, vis, both))
        require(gap_y+vis_y == all_y and 4*gap_y*vis_y <= all_y**2,
                "A-17d disjoint supports and mixed square")
    require(F(1, 2)-F(1, 3) == F(1, 6) and 1+1+F(1, 2) == F(5, 2),
            "A-17d spatial tail and grouped packing price")
    print("PASS  A-17d signed squares, short pairs and grouped visits")

    # Transport the levels of Jacobian times density, including interior
    # drops and zeros between entering faces. A surviving level may die once.
    for d in product(range(4), repeat=5):
        active = {}
        total = 0
        history = []
        for k in (0, 2, 4):
            lower = min(d[k-2:k+1]) if k else 0
            active = {level: born for level, born in active.items() if level <= lower}
            for level in range(lower+1, d[k]+1):
                active[level] = k
                total += 1
            history.append(set(active.items()))
            require(len(active) == d[k], "A-17c entering measure")
        require(total <= d[0]+sum(max(0, v-u) for u, v in zip(d, d[1:])),
                "A-17c source charge")
        for i in range(3):
            for l in range(i, 3):
                require(len(history[i] & history[l]) == min(d[2*i:2*l+1]),
                        "A-17c intervening minimum")
    # Reciprocal weights reconstruct the observed energy on the whole square.
    tags = [(F(1, 8), (0, 1)), (F(1, 3), (1, 2)), (F(1, 4), (0, 2))]
    y = (1, 5, 2)
    z = [sum(w for w, ids in tags if k in ids) for k in range(3)]
    require(sum(w*sum(y[i]/z[i] for i in ids) for w, ids in tags) == sum(y),
            "A-17c reciprocal incidence")
    print("PASS  A-17c transport, survival and reciprocal incidence")

    # D-131 screen cutoff, signed band, and balance between low and high counts.
    s, tau, d1 = F(-1, 4), F(-1, 4), F(5, 4)
    require(d1+F(3, 8)+1 == F(21, 8) and 1+tau == F(3, 4)
            and d1-tau == F(3, 2) and d1-s/2-tau == F(13, 8),
            "A-17b input bandwidth powers")
    split = 1+2*tau/3
    require(split == F(5, 6) and split-tau == F(3, 2)-split/2 == F(13, 12)
            and 2*F(-2-1, 3) == -2, "A-17b count balance")
    # Finite row and column sums of the ratio kernel with the signed upper gain.
    for l in range(-8, 12):
        weights = []
        for b in range(-20, 24):
            hi, lo = 2.0**max(l, b), 2.0**min(l, b)
            if hi > 1/4:
                weights.append(lo/hi*min(1, 4/sqrt(hi*lo)))
        require(sum(weights) <= 16*min(1, 2.0**l, 4*2.0**(-l)),
                "A-17b ratio kernel at both ends")
    print("PASS  A-17b screen and input powers, ratio kernel and visit balance")


def d132_local():
    # The Y-current exit charge and its two geometric length sums.
    chi = (11-sqrt(13))/9
    b = 2/(8/3-chi)
    q = 1-2*b/3
    r = 2*chi-1
    require(4/5 < chi < 5/6 and 1 < b and 0 < b*r < 1 and q > 0,
            "D-133d intermediate radius")
    require(max(abs(x) for x in (9*chi**2-22*chi+12, 1+b*(chi-2)+q,
                                 r*(1+2*q)-1, 1-r*q-chi)) < 1e-12
            and min(1-r, 1+r*(1-2*b)) > 0, "D-133d visit powers")
    # Check the two alternatives on sample inverse powers of R.
    for n in range(1, 91):
        length_powers = range(n+4)
        small = sum(2**((k-n)/-2) for k in length_powers if k > n*r)
        large = sum(2**(q*k) for k in length_powers if k <= n*r)
        require(small+large <= 12*2**((1-chi)*n), "D-133d crossover")
    print("PASS  D-133d generator flux recursion and integrated velocity cost")

    gain = 2*chi - 4/3
    sep = F(7, 40)
    errors = [F(5, 2)-2, F(5, 6)-2*sep, 1-2*sep, F(2, 3)-2*sep]
    require(errors == [F(1, 2), F(29, 60), F(13, 20), F(19, 60)]
            and 0.30 < gain < min(errors) and gain/2 < sep,
            "D-133d force and mixed terms")
    require(2*chi-3/2 > 1/10 and F(9, 4)*F(5, 6) < 2, "D-133d full range")
    print("PASS  D-133d scale-dependent radii and separated angular sum")

    # Clipped longitudinal potential and the large-ball residual.
    a = F(15, 19)
    radius = 1-a + a*(F(4, 5)+F(2, 3))/2
    middle = 1-a + a*F(1, 3)
    require(radius == a and middle == F(9, 19)
            and 2*middle-a == F(3, 19) < 1-a, "D-133c cutoff balance")
    require(2*(a-F(2, 3)) == F(14, 57)
            and F(9, 4)*(F(2, 3)-F(3, 19)) == F(87, 76)
            and 2*(F(2, 3)-F(3, 19)) == F(58, 57), "D-133c cut")
    print("PASS  D-133c clipped potential and localized deficit powers")

    # Screen transport and corrected initial position in the full frequency range.
    ell, screen, delta = F(9, 4), F(5, 4), F(-1)
    amplitude = [ell-3+F(1, 3), max(screen, 2*ell/3)-(3+delta),
                 (-1+delta+max(screen, ell+delta))/2, F(-1)]
    require(amplitude == [F(-5, 12), F(-1, 2), F(-3, 8), F(-1)]
            and max(amplitude)+ell-3-delta < 0, "D-133 transported mask")
    require(ell-F(1, 3)-3-delta == -F(1, 12) and max(amplitude)/2 < 0,
            "D-134 position repair")
    print("PASS  D-133 longitudinal enlargement and D-134 initial moment")

    # Conformal face and trace term from a real scalar test in the flat frame.
    for u, v, w, z, h, x, y in product(range(-1, 2), repeat=7):
        trace = -u*u + v*v + w*w + z*z
        uy = u+v
        m0 = h*(u-v)+x*w+y*z
        n1, n2 = h*w+x*uy, h*z+y*uy
        k0 = h*h+x*x+y*y
        k1 = -h*h+x*x+y*y
        uk = u*k0+v*k1+2*h*(x*w+y*z)
        require(-k0*k0+k1*k1+4*h*h*(x*x+y*y) == 0
                and 2*u*uk+k0*trace == m0*m0+n1*n1+n2*n2+(x*z-y*w)**2,
                "D-133b null conformal face")
        require(w*n1+z*n2-uy*m0 == h*trace, "D-133b conformal trace")
    print("PASS  D-133b null conformal multiplier and trace")

    # Exponents in m, log(2+m), before restoring the terminal normalization.
    direct, early, late = (F(-1, 4), 0), (F(-1, 2), 0), (F(-1, 2), F(1, 2))
    levels = [(F(-1, 4), -2), (0, -2), (0, -F(5, 2))]
    for obs, level in zip((direct, early, late), levels):
        require(tuple(x+y for x, y in zip(obs, level)) == (F(-1, 2), -2),
                "D-134b enlarged level")
    require(1-levels[0][0] == F(5, 4), "D-133b mass count")
    # epsilon=m^-x, a=m^-y. Test both endpoints and the sole change of slope.
    for x in (F(0), F(1, 6), F(1, 4)):
        y = max(x, F(1, 8)+x/4)
        require(y <= F(1, 8)+x/2 and -x-1+2*y <= -F(3, 4)
                and 10*y-6*(3-x) <= -14, "D-133b incoming strip")
    print("PASS  D-133b overlap, positive levels and marked count")

    # Model at the matched direct event. Powers in m at a fixed graph strength.
    window, angle, beta = F(3, 4), F(5, 4), F(1, 2)
    require(window+2*angle == F(13, 4) and window+angle == 2
            and window-2*(beta-1)-angle == F(1, 2),
            "D-133e travel, angular resolution and mass edge")
    require(1-2*sep == F(13, 20), "D-134d summed deficit comparison")
    print("PASS  D-133e transverse test and D-134d translated angle costs")


def a12_propagation():
    # Alternating gaps/marks, including uneven numbers of gaps and empty padding.
    for count in range(1, 28):
        size = 2*count+1
        visits = {}
        for depth in range((size-1).bit_length()):
            span = 1 << depth
            for k in range(0, size, 2*span):
                for i in range(k, min(size, k+span)):
                    for j in range(k+span, min(size, k+2*span)):
                        visits[i, j] = visits.get((i, j), 0)+1
        require(visits == {(i, j): 1 for i in range(size) for j in range(i+1, size)},
                "A-13 ordered cover")
        # One-cut model with inputs in the gaps, outputs immediately after.
        for i in range(count):
            row = [F(1, i-l) if i != l else F(0) for l in range(count)]
            require(sum(row[:i+1]) == sum(F(1, l) for l in range(1, i+1)),
                    "A-13d lower triangle")
    print("PASS  A-13 separated time pairs and A-13d triangular example")

    # Signed path cost and density variation on every discrete subinterval.
    for costs in product((-2, 0, 1, 3), repeat=4):
        peak = max(sum(costs[i:j]) for i in range(5) for j in range(i, 5))
        for masses in product((0, 1, 4), repeat=4):
            loss = sum(max(0, x-y) for x, y in zip(masses, masses[1:]))
            value = sum(x*y for x, y in zip(costs, masses))
            require(value <= peak*(masses[-1]+loss), "A-13 signed source primitive")
    print("PASS  A-13d source sign and stopped path charge")

    # A scalar face model. The step factors are isometries between varying
    # face norms. Keep substitutions ending exactly at the next initial face.
    for n in range(1, 6):
        face = [F(i+1) for i in range(n+1)]
        u = [F(i+3, i+2) for i in range(n)]
        for signs in product((-1, 1), repeat=n):
            v = [signs[i]*face[i]/face[i+1] for i in range(n)]

            def advance(seq, start, end):
                state = F(1)
                for p in range(start, end):
                    state *= seq[p]
                return state

            for end in range(1, n+1):
                actual = advance(u, 0, end)
                replaced = advance(v, 0, end)
                require((replaced*face[end])**2 == face[0]**2, "A-13c isometry")
                for first, last in ((v, u), (u, v)):
                    change = sum(advance(last, k+1, end)*(u[k]-v[k])*advance(first, 0, k)
                                 for k in range(end))
                    require(change == actual-replaced, "A-13c intervening products")
    print("PASS  A-13c both telescope orders and touching faces")

    # The last incomplete mass costs even if no block is complete.
    for mass in (F(1, 8), F(1, 2), F(1), F(9, 8), F(4), F(63, 8)):
        complete = int(mass)
        for rounding in (1, 2, 4):
            one = 1+rounding*mass
            stopped = complete*(1+rounding)
            if mass != complete:
                stopped += 1+rounding*(mass-complete)
            require(1+complete <= one <= stopped <= 5*(1+complete),
                    "A-13b additive model with remainder")
            if not complete:
                require(one > 1+5*complete, "A-13b incomplete obstruction")
    for s in (F(0), F(1, 4), F(1)):
        # a/m = m^{-s}. M_a/nu^2 = m^{-s/2}.
        require(F(3, 2)*s == s+s/2, "A-13b retained octave width")
        require(1+s/2 == F(3, 2)-(1-s)/2, "A-13b price at each level")
    print("PASS  A-13b last incomplete cost and repeated visit powers")

    a, r = F(1, 5), F(5, 2)
    require((F(9, 4)-r, 2*a-r/3, 2*a+2*r-6) ==
            (-F(1, 4), -F(13, 30), -F(3, 5)), "A-13e slice errors")
    require(2*a+F(3, 2)-2 == -F(1, 10) and F(3, 2)-F(8, 5) == -F(1, 10),
            "A-13e angular charge and A-13d single-cut threshold")
    require(2*(a-F(1, 20)) == F(3, 10), "A-13e packing")
    print("PASS  A-13e spatial separation and mixed-term exponents")


def publication_review():
    from specialist import verify

    targets = {
        "L60-08-integration": 11, "L60-09-article": 24, "L60-09b-amendment": 8,
        "L60-09c-final": 26, "L60-10-result": 10,
        "M0.D-118-faces": 23, "M0.D-119-audit": 27, "M0.D-119b-low": 25,
        "M0.D-120-result": 5, "M0.A-01-hierarchy": 21, "M0.A-02-audit": 25,
        "M0.A-02b-cross": 20, "M0.A-02c-spans": 14, "M0.A-02d-tests": 5,
        "M0.A-03-result": 7, "L61-01-inputs": 6, "L61-02-package": 3,
        "L61-02b-recheck": 3, "L61-03-result": 6,
        "M0.D-121-connection": 15, "M0.D-121b-transport": 13,
        "M0.D-121c-resonance": 13, "M0.D-121d-flux": 5,
        "M0.D-122-audit": 16, "M0.D-122b-current": 16, "M0.D-122d-flux": 6,
        "M0.D-122c-resonance": 14, "M0.D-122e-composition": 11, "M0.D-123-result": 14,
        "M0.A-05-covariance": 22, "M0.A-05b-path": 9, "M0.A-06-audit": 23,
        "M0.A-06b-path": 13, "M0.A-07-result": 13,
        "M0.G-01-columns": 17, "M0.G-01b-tests": 30, "M0.G-01c-time": 12,
        "M0.G-01d-separated": 8, "M0.G-02-columns": 18, "M0.G-02b-tests": 31,
        "M0.G-02c-time": 13, "M0.G-02d-separated": 11, "M0.G-02e-reverse": 8,
        "M0.G-03-result": 14,
        "M0.D-125-relative": 17, "M0.D-126-relative": 18,
        "M0.D-125b-longitudinal": 21, "M0.D-126b-longitudinal": 22,
        "M0.D-125c-transfer": 14, "M0.D-126c-transfer": 15,
        "M0.D-125d-count": 14, "M0.D-126d-count": 15,
        "M0.D-125e-strip": 5, "M0.D-126e-strip": 12,
        "M0.D-127-result": 22,
        "M0.A-09-gram": 23, "M0.A-10-gram": 24,
        "M0.A-09b-flat": 13, "M0.A-10b-flat": 14,
        "M0.A-09c-quantiles": 21, "M0.A-10c-quantiles": 30,
        "M0.A-09d-curve": 15, "M0.A-10d-curve": 17,
        "M0.A-10e-exceptions": 4, "M0.A-10f-refinements": 10,
        "M0.A-11-result": 26,
        "M0.D-129-concentration": 24, "M0.D-130-concentration": 24,
        "M0.D-129b-strip": 13, "M0.D-130b-strip": 14,
        "M0.D-129c-aggregate": 19, "M0.D-130c-aggregate": 23,
        "M0.D-129d-currents": 15, "M0.D-130d-currents": 18,
        "M0.D-129e-evolution": 9, "M0.D-130e-evolution": 19,
        "M0.D-130f-local": 6, "M0.D-131-result": 28,
        "M0.A-13-tails": 17, "M0.A-14-tails": 18,
        "M0.A-13b-prices": 14, "M0.A-14b-prices": 15,
        "M0.A-13c-maps": 13, "M0.A-14c-maps": 14,
        "M0.A-13d-cut": 17, "M0.A-14d-cut": 18,
        "M0.A-13e-directions": 12, "M0.A-14e-directions": 14,
        "M0.A-14f-far": 10, "M0.A-15-result": 29,
        "M0.D-133-current": 14, "M0.D-134-current": 15,
        "M0.D-133b-positive": 17, "M0.D-134b-positive": 20,
        "M0.D-133c-path": 21, "M0.D-134c-path": 21,
        "M0.D-133d-visits": 17, "M0.D-134d-visits": 23,
        "M0.D-133e-transverse": 9, "M0.D-134e-transverse": 29,
        "M0.D-134f-angular": 8, "M0.D-134g-launch": 23,
        "M0.D-135-result": 28,
        "M0.A-17-prices": 18, "M0.A-18-prices": 19,
        "M0.A-17b-band": 17, "M0.A-18b-band": 18,
        "M0.A-17c-path": 21, "M0.A-18c-path": 24,
        "M0.A-17d-split": 14, "M0.A-18d-split": 18,
        "M0.A-19-result": 27,
        "M0.D-137-relative": 13, "M0.D-138-relative": 14,
        "M0.D-137b-signed": 15, "M0.D-138b-signed": 18,
        "M0.D-137c-patches": 20, "M0.D-138c-patches": 21,
        "M0.D-137d-derivative": 11, "M0.D-138d-derivative": 20,
        "M0.D-137e-sum": 16, "M0.D-138e-sum": 22,
        "M0.D-137f-alternate": 18, "M0.D-138f-alternate": 19,
        "M0.D-138g-ordered": 12, "M0.D-138h-ordered": 7,
        "M0.D-138i-gain": 4, "M0.D-139-result": 32,
        "M0.A-21-lower": 19, "M0.A-21b-pairs": 12, "M0.A-21c-strip": 21,
        "M0.A-21d-grid": 15, "M0.A-21e-lift": 14, "M0.A-21f-optics": 9,
        "M0.A-21h-independent": 20, "M0.A-21j-synthesis": 30,
        "M0.A-22-lower": 21, "M0.A-22bc-audit": 23, "M0.A-22d-grid": 17,
        "M0.A-22e-lift": 16, "M0.A-22f-optics": 12, "M0.A-22g-composition": 25,
        "M0.A-22h-independent": 26, "M0.A-22i-geometry": 22,
        "M0.A-22j-synthesis": 36, "M0.A-23-result": 39,
        "M0.G-05-optics": 32, "M0.G-05b-comparison": 15,
        "M0.G-05c-tails": 17, "M0.G-05d-target": 7,
        "M0.G-05e-flow": 12, "M0.G-06-optics": 34,
        "M0.G-06b-comparison": 17, "M0.G-06c-tails": 18,
        "M0.G-06d-target": 10, "M0.G-06e-flow": 26,
        "M0.G-06f-ordered": 14, "M0.G-06g-grid": 30,
        "M0.G-07-result": 34,
        "M0.G-09-planes": 11, "M0.G-09b-local": 11,
        "M0.G-09c-rough": 14, "M0.G-09d-forms": 13,
        "M0.G-09e-cones": 10, "M0.G-09f-operators": 7,
        "M0.G-10-planes": 13, "M0.G-10b-local": 16,
        "M0.G-10c-rough": 17, "M0.G-10df-forms": 19,
        "M0.G-10e-cones": 12, "M0.G-11-result": 25,
        "M0.G-13-cells": 10, "M0.G-13b-assembly": 8,
        "M0.G-13c-forms": 12, "M0.G-13d-continuity": 7,
        "M0.G-13e-physical": 11, "M0.G-14-cells": 11,
        "M0.G-14b-assembly": 12, "M0.G-14c-forms": 14,
        "M0.G-14d-continuity": 9, "M0.G-14e-physical": 12,
        "M0.G-14f-chain": 36, "M0.G-14g-lower": 16,
        "M0.G-14h-high": 16, "M0.G-15-result": 32,
    }
    sub = ROOT / "review/2026-12-27-publication-18-submitted"
    final = ROOT / "review/2026-12-27-publication-18-final"
    files = {p.resolve() for p in sub.rglob("*.tex")} | {SHARED / "tex/krs.sty"}
    revised = {p.relative_to(sub) for p in sub.rglob("*.tex")
               if p.read_bytes() != (final / p.relative_to(sub)).read_bytes()}
    for stem, count in targets.items():
        note = read(ROOT / "work" / (stem + ".md"))
        rows = re.findall(r"\]\(([^)]+)\) \| [^|\n]+ \| ([0-9A-F]{12}) \|", note)
        paths = {(ROOT / "work" / name).resolve() for name, _ in rows}
        require(len(rows) == count and len(paths) == count, stem + " input manifest size")
        for name, digest in rows:
            require(sha256((ROOT / "work" / name).read_bytes()).hexdigest()[:12].upper() == digest,
                    stem + " input " + name)
        if stem == "L60-09-article":
            require(files == paths, "L60 second full reading")
        if stem == "L60-09c-final":
            require(len(revised) == 5 and
                    all((root / p).resolve() in paths for p in revised for root in (sub, final)),
                    "L60 amended files covered on both sides")
    for stem, reviews in [("M0.D-118-faces", ("M0.D-119-audit", "M0.D-119b-low")),
                          ("M0.D-121-connection", ("M0.D-122-audit",)),
                          ("M0.D-121b-transport", ("M0.D-122b-current", "M0.D-122e-composition")),
                          ("M0.D-121c-resonance", ("M0.D-122c-resonance",)),
                          ("M0.D-121d-flux", ("M0.D-122d-flux", "M0.D-122e-composition")),
                          ("M0.A-01-hierarchy", ("M0.A-02b-cross", "M0.A-02c-spans")),
                          ("M0.A-05-covariance", ("M0.A-06-audit",)),
                          ("M0.A-05b-path", ("M0.A-06b-path",)),
                          ("M0.A-06-audit", ("M0.A-06b-path",)),
                          ("M0.G-01-columns", ("M0.G-02-columns",)),
                          ("M0.G-01b-tests", ("M0.G-02b-tests",)),
                          ("M0.G-01c-time", ("M0.G-02c-time",)),
                          ("M0.G-01d-separated", ("M0.G-02d-separated",)),
                          ("M0.G-02c-time", ("M0.G-02e-reverse",)),
                          ("M0.D-125-relative", ("M0.D-126-relative",)),
                          ("M0.D-125b-longitudinal", ("M0.D-126b-longitudinal",)),
                          ("M0.D-125c-transfer", ("M0.D-126c-transfer",)),
                          ("M0.D-125d-count", ("M0.D-126d-count",)),
                          ("M0.D-125e-strip", ("M0.D-126e-strip",)),
                          ("M0.A-09-gram", ("M0.A-10-gram",)),
                          ("M0.A-09b-flat", ("M0.A-10b-flat",)),
                          ("M0.A-09c-quantiles", ("M0.A-10c-quantiles",)),
                          ("M0.A-09d-curve", ("M0.A-10d-curve",)),
                          ("M0.A-10-gram", ("M0.A-10e-exceptions",)),
                          ("M0.A-10d-curve", ("M0.A-10f-refinements",)),
                          ("M0.A-10e-exceptions", ("M0.A-10f-refinements",)),
                          ("M0.D-129-concentration", ("M0.D-130-concentration",)),
                          ("M0.D-129b-strip", ("M0.D-130b-strip",)),
                          ("M0.D-129c-aggregate", ("M0.D-130c-aggregate",)),
                          ("M0.D-129d-currents", ("M0.D-130d-currents",)),
                          ("M0.D-129e-evolution", ("M0.D-130e-evolution",)),
                          ("M0.D-130b-strip", ("M0.D-130f-local",)),
                          ("M0.A-13-tails", ("M0.A-14-tails",)),
                          ("M0.A-13b-prices", ("M0.A-14b-prices",)),
                          ("M0.A-13c-maps", ("M0.A-14c-maps",)),
                          ("M0.A-13d-cut", ("M0.A-14d-cut",)),
                          ("M0.A-13e-directions", ("M0.A-14e-directions",)),
                          ("M0.A-14d-cut", ("M0.A-14f-far",)),
                          ("M0.D-133-current", ("M0.D-134-current", "M0.D-134e-transverse")),
                          ("M0.D-133b-positive", ("M0.D-134b-positive", "M0.D-134e-transverse")),
                          ("M0.D-133c-path", ("M0.D-134c-path",)),
                          ("M0.D-133d-visits", ("M0.D-134d-visits",)),
                          ("M0.D-133e-transverse", ("M0.D-134e-transverse",)),
                          ("M0.D-134-current", ("M0.D-134e-transverse",)),
                          ("M0.D-134d-visits", ("M0.D-134f-angular",)),
                          ("M0.D-134e-transverse", ("M0.D-134g-launch",)),
                          ("M0.A-17-prices", ("M0.A-18-prices",)),
                          ("M0.A-17b-band", ("M0.A-18b-band",)),
                          ("M0.A-17c-path", ("M0.A-18c-path",)),
                          ("M0.A-17d-split", ("M0.A-18d-split",)),
                          ("M0.D-137-relative", ("M0.D-138-relative",)),
                          ("M0.D-137b-signed", ("M0.D-138b-signed",)),
                          ("M0.D-137c-patches", ("M0.D-138c-patches",)),
                          ("M0.D-137d-derivative", ("M0.D-138d-derivative",)),
                          ("M0.D-137e-sum", ("M0.D-138e-sum", "M0.D-138g-ordered",)),
                          ("M0.D-137f-alternate", ("M0.D-138f-alternate",)),
                          ("M0.D-138g-ordered", ("M0.D-138h-ordered",)),
                          ("M0.D-138e-sum", ("M0.D-138i-gain",)),
                          ("M0.A-21-lower", ("M0.A-22-lower",)),
                          ("M0.A-21b-pairs", ("M0.A-22bc-audit",)),
                          ("M0.A-21c-strip", ("M0.A-22bc-audit",)),
                          ("M0.A-21d-grid", ("M0.A-22d-grid", "M0.A-22g-composition",
                                            "M0.A-22i-geometry")),
                          ("M0.A-21e-lift", ("M0.A-22e-lift", "M0.A-22g-composition")),
                          ("M0.A-21f-optics", ("M0.A-22f-optics", "M0.A-22g-composition")),
                          ("M0.A-21h-independent", ("M0.A-22h-independent",)),
                          ("M0.A-21j-synthesis", ("M0.A-22j-synthesis",)),
                          ("M0.G-05-optics", ("M0.G-06-optics", "M0.G-06f-ordered",
                                              "M0.G-14g-lower", "M0.G-14h-high")),
                          ("M0.G-05b-comparison", ("M0.G-06b-comparison",)),
                          ("M0.G-05c-tails", ("M0.G-06c-tails",)),
                          ("M0.G-05d-target", ("M0.G-06d-target",)),
                          ("M0.G-05e-flow", ("M0.G-06e-flow",)),
                          ("M0.G-06-optics", ("M0.G-06g-grid",)),
                          ("M0.G-09-planes", ("M0.G-10-planes",)),
                          ("M0.G-09b-local", ("M0.G-10b-local",)),
                          ("M0.G-09c-rough", ("M0.G-10c-rough",)),
                          ("M0.G-09d-forms", ("M0.G-10df-forms",)),
                          ("M0.G-09e-cones", ("M0.G-10e-cones",)),
                          ("M0.G-09f-operators", ("M0.G-10df-forms",)),
                          ("M0.G-13-cells", ("M0.G-14-cells",)),
                          ("M0.G-13b-assembly", ("M0.G-14b-assembly",)),
                          ("M0.G-13c-forms", ("M0.G-14c-forms",)),
                          ("M0.G-13d-continuity", ("M0.G-14d-continuity",)),
                          ("M0.G-13e-physical", ("M0.G-14e-physical", "M0.G-14f-chain"))]:
        digest = sha256((ROOT / "work" / (stem + ".md")).read_bytes()).hexdigest()
        for review in reviews:
            require(digest in read(ROOT / "work" / (review + ".md")).lower(), review + " target")
    print("PASS  L60 and endpoint reports with raw input versions")
    # Ordered path pairing with covariance evaluated at the earlier event.
    # Use a finite measure and include the discrete diagonal in every square.
    def ordered_square(rows, cov, start=0):
        return sum(rows[i]*rows[k]*cov[min(i, k)]
                   for i in range(start, len(rows)) for k in range(start, len(rows)))

    cov = (F(1), F(2, 3), F(3, 4), F(1, 2))
    weight = (F(1), F(3, 2), F(2), F(3))
    weighted = [w*p for w, p in zip(weight, cov)]
    require(all(y >= x for x, y in zip(weighted, weighted[1:])), "A-05b increasing weight")
    for rows in [(1, -2, 3, -1), (-1, 3, 1, -4), (3, -1, -1, -1)]:
        lhs = ordered_square(rows, weighted)
        tails = sum((weighted[i]-weighted[i-1])*sum(rows[i:])**2 for i in range(1, 4))
        restricted = sum((weight[i]-weight[i-1])*ordered_square(rows, cov, i)
                         for i in range(1, 4))
        require(lhs == weighted[0]*sum(rows)**2 + tails
                and lhs == ordered_square(rows, cov) + restricted and tails >= 0,
                "A-05b earlier covariance and signed restricted squares")
        for anchor in range(4):
            # C_s-C_k is minus the signed increment from s to k.
            direct = sum(rows[k]*(cov[anchor]-cov[k]) for k in range(4))
            cut = sum((cov[i-1]-cov[i])*(sum(rows[i:]) if i > anchor else -sum(rows[:i]))
                      for i in range(1, 4))
            require(direct == cut, "A-05 signed cut on the second argument")
    print("PASS  A-05 and A-05b signed restriction and earlier covariance")

    # Spatial integration by parts in the actual columns. Work in log2 units.
    for j in range(1, 23):
        for l in range(27):
            require(min(j, l) - F(j+l, 2) == -F(abs(j-l), 2), "G-02e column kernel")
    for sigma in (F(0), F(1, 2)):
        require(1 - (3+sigma)/3 + sigma/3 == 0, "G-01d physical time strip")
    # W^3 = length * mass^2. The adjacent union can violate the cell bound.
    for m in (4, 16, 64):
        width = F(1, m**6)
        require(width < F(1, m**3) < F(8, m**3) < 1, "G-02d terminal layer")
        for a, b in ((1, 1), (2, 1), (1, 3)):
            for x, y in ((0, 1), (1, 2), (2, 1)):
                require(a**3*x**6 + b**3*y**6 + 3*(a*x*x)*(b*y*y)*(a*x*x+b*y*y)
                        <= (a**3+b**3)*(x**3+y**3)**2, "G-01d superadditivity")
    print("PASS  G-01d strip exponents, adaptive costs and G-02e reverse kernel")

    verify()

    a_star = F(9, 28)
    for gamma in (F(2, 3), F(17, 24), F(3, 4)):
        for a in (F(1, 7), F(2, 7), 3*gamma/7):
            weight = a/a_star
            require(0 < weight <= 1 and 7*a_star*weight/3 <= gamma, "L60 block first")
            require((1-weight)/2 + weight*(F(1, 2)-a_star) == F(1, 2)-a, "L60 mixed norms")
    theta, s0, s1, s2 = F(9, 5), F(67, 100), F(84, 125), F(401, 400)
    require(F(16, 9) < theta < F(11, 6) and F(2, 3) < s0 < s1 < 3*theta/8 and 1 < s2 < 3*s0/2,
            "L60 trace exponents")
    require(theta-8*s1/3 == F(1, 125) and F(11, 6)-theta == F(1, 30), "L60 first exit")
    print("PASS  L60 interpolation and amplification margins")

    # Exponents of m at X comparable to d. beta_0/X also has a log denominator.
    sig = -F(1, 4)
    delta = 1-sig
    require(1+sig+2*delta == F(13, 4) and -3*delta/2 == -F(15, 8), "D-118 window")
    require(3*sig/2 + F(1, 2) == F(1, 8) and 5*sig/2 + F(1, 2) == -F(1, 8),
            "D-118 first vs second mismatch")
    for co, si in [(1, 0), (0, 1), (F(3, 5), F(4, 5)), (-1, 0)]:
        require(co*co + si*si == 1 and 2 + (-1 + co) == 1+co and si*si == (1+co)*(1-co),
                "D-118 mixed jet trace")
    print("PASS  D-118 powers and corrected mixed energy")
    d121_curvature()
    d124_returns()
    a08_paths()
    d128_currents()
    a16_visits()
    g12_physical()
    g08_localization()
    g04_endpoint()
    a20_grid()
    d136_angles()
    d132_local()
    a12_propagation()
    for nu, u, v in product((8, 64, 512), (1, 2, 2**16), (1, 4, 2**19)):
        # d=u^(-3), x=v^(-3), so the unrounded optimizer is nu^2*u/v.
        d, x, lam = F(1, u**3), F(1, v**3), nu**3
        M = max(F(1), min(F(lam), F(nu**2*u, v)))
        cost = M**2*d/lam + lam*x/M
        require(cost <= 2*(1+F(nu, u*v**2)), "M0.A clipped transfer costs")
        require(lam*F(1, nu**2)**2 == F(1, nu), "M0.A block normalization")
    # Paid absolute costs for the graph vs separate localized weights.
    for b, c, x, y in product((1, 3), (1, 2), (0, 2, 5), (1, 3, 7)):
        joint = max(0, x+y-2*max(b, c))
        split = max(0, x-b) + max(0, y-c)
        require(joint <= split and 0 <= x+y-joint <= 2*max(b, c), "M0.A graph excess")
    for R in (2, 16, 1024):
        require(R-1 == R*F(R-1, R), "M0.A abstract weighted excess")
    print("PASS  M0.A transfer scale, clipped counts and graph excess")


def l59_audit():
    # Reconstruct the reviewed input tree and check the style lookup from
    # the live build directory. An archive is nested one level deeper.
    live = ROOT / "publication"
    frozen = ROOT / "review/2026-12-27-publication-17-final"
    style = SHARED / "tex/krs.sty"
    require((live / "../../tex/krs.sty").resolve() == style ==
            (frozen / "../../../tex/krs.sty").resolve(), "L59 shared style path")
    require(r"\def\input@path{{../../tex/}}" in read(frozen / "main.tex"),
            "L59 relative search path in the reviewed master")
    require(sha256(style.read_bytes()).hexdigest().startswith("96d39b73944d"),
            "L59 shared style version")
    master = read(frozen / "main.tex")
    source = re.sub(r"\\input\{([\w/-]+)\}", lambda m: read(frozen / (m[1] + ".tex")), master)
    require(sha256(source.encode()).hexdigest().startswith("3c3a05c8c0e3"),
            "L59 edition 17 assembled source")
    print("PASS  L59 frozen master, shared style and source order")

    reports = {"L59-01-energy": 24, "L59-02-optics": 24,
               "L59-03-construction": 24, "L59-04-joins": 20,
               "L59-05-global": 24, "L59-06-result": 7,
               "L60-01-immersion": 3, "L60-02-increments": 5,
               "L60-03-cones": 11, "L60-04-literature": 4,
               "L60-05-interim": 7, "L60-06-skeptical": 24,
               "L60-07-references": 3}
    inputs = {p.resolve() for p in frozen.rglob("*.tex")} | {style}
    for report, count in reports.items():
        note = read(ROOT / "work" / (report + ".md"))
        rows = re.findall(r"\]\(([^)]+)\) \| [^|\n]+ \| ([0-9A-F]{12}) \|", note)
        paths = {(ROOT / "work" / name).resolve() for name, _ in rows}
        require(len(rows) == len(paths) == count, report + " source count")
        if count == 24:
            require(paths == inputs, report + " reviewed files")
        for name, digest in rows:
            path = ROOT / "work" / name
            require(sha256(path.read_bytes()).hexdigest()[:12].upper() == digest,
                    report + " input " + name)
    print("PASS  L59 reports, reconciliation and L60 focused reviews")

    # Clamp both ends of k in (12.5), then check the multiplicity
    # and (cubed) crossing identity, with simultaneous separated masses.
    for d, atoms in product((F(1), F(1, 2**18), F(1, 3**8)),
                            ({}, {0: F(1)}, {31: F(1)}, {2: F(1, 4), 19: F(1, 8)})):
        counts = {}
        energy = [sum((F(2)**(-abs(l-k))*size for l, size in atoms.items()), F(0))
                  for k in range(34)]
        if not atoms:
            require(not any(energy), "L59 zero mass")
            continue
        A = [F(8)**k * d / mass for k, mass in enumerate(energy)]
        require(all(4 <= y/x <= 16 for x, y in zip(A, A[1:])), "L59 crossing ratios")
        for j in range(1, 34):
            lam = F(2)**j
            if A[0] > lam**2:
                require(lam*energy[0] < d/lam, "L59 bottom clipped")
            elif A[j] <= lam**2:
                require(lam*d <= energy[j], "L59 top clipped")
            else:
                k = max(k for k in range(j) if A[k] <= lam**2)
                counts[k] = counts.get(k, 0) + 1
                M = F(2)**k
                U, V = M*M*d/lam, lam*energy[k]/M
                require(U <= V < 16*U and U*V**2 == lam*d*energy[k]**2,
                        "L59 balanced charge")
                require(U*V == M*d*energy[k], "L59 square of deformation")
        require(all(n <= 2 for n in counts.values()), "L59 half-open multiplicity")
    # The Jacobi sums use finite time exponents even at zero regularity gap.
    for gap in (F(0), F(1, 4096), F(1, 12)):
        gamma, rho = F(2, 3)+gap, F(1, 3)+2*gap
        require(1-gamma-F(1, 8) >= F(1, 8) and gamma-F(1, 8) >= F(13, 24) and
                2*gamma-1 == rho and 3*rho == 1+6*gap, "L59 single face powers")
        for i, l, j in product(range(4), repeat=3):
            order = sorted(range(3), key=lambda t: (i, l, j)[t])
            shifts = [8, 8, 12]
            shifts[order[0]] += 1
            shifts[order[-1]] -= 1
            a, b, c = (F(x, 28) for x in shifts)
            require(a+b+c == 1 and c > F(1, 3) and min(a, b)*F(2, 3) >= gap,
                    "L59 Jacobi time and ball")
            power = F(7, 3)*(a*i+b*l+c*j)-F(2, 3)*(i+l)-j
            require(power == F(min(i, l, j)-max(i, l, j), 12), "L59 Jacobi returns")
    print("PASS  L59 clipped costs, crossings, closed weight range and Jacobi powers")


def m0_b2_dilates():
    # (5)-(6) use shrunken cones only. Work in log_2 so that ceiling
    # errors, large indices and the displaced logarithmic weights are exact.
    for A in (5, 11, 47):
        B = 24*A
        C = 12*(A+B)
        D = 48*(A+3*(C+1)+B)
        require(B//12 == 2*A and F(C, 6)-F(B, 2) >= A, "B2-96 early time")
        require(F(4*D, 32) >= F(D, 12) > 2*(C+1)+A,
                "B2-96 cone gains after square summation")
        for length in (32, 73, 128):
            for d, w in ((0, B*length), (C*length+(length+7)//8, D*length)):
                for a in (6, length+5):
                    for parity in (0, 1):
                        i = d+400*w+parity
                        j = (3*i+1)//2+3*a
                        n, m = i-d, j-d
                        # log_2 s_i=-a, log_2 s_{i+1}=1-a.
                        exponent = F(2*m-3*n, 6)-F(d, 6)+1-a
                        require(1 <= exponent <= F(4, 3) and F(d, 6)+a <= w,
                                "B2-96 cancellation at adjacent centers")
                        require(0 <= n-w <= m-w and n-w-F(2*(m-w), 3) <= -F(w, 3),
                                "B2-96 admissible shifted cutoff")
    require(F(7, 12)-F(1, 2) == F(1, 12) and
            F(1, 4)*F(5, 3)-F(3, 4)*F(4, 3) == -F(7, 12),
            "B2-96 trace and displacement powers")
    # Squared spreading error, the cap test and short-pulse powers.
    r, alpha = F(1, 8), F(1, 2)
    require(min(F(1, 2)-r, 1-2*r, 1-r-alpha) == F(3, 8) > 2*r,
            "B2-96 Fourier cutoff errors")
    tau = F(19, 27)
    require(1-tau == F(8, 27) and 1+F(5, 3)*F(2, 3)-3*tau == 0 and
            F(5, 6)*F(2, 3) == F(5, 9), "B2-96b launch scales")
    print("PASS  B2-96 rescaling, shifted cutoff, cover, cap and launch powers")


def m0_d_cubes():
    # Tilt the slice normal and the transverse testing direction independently.
    def lorentz(x, y):
        return -x[0]*y[0]+sum(a*b for a, b in zip(x[1:], y[1:]))

    n, c = F(7, 8), F(3, 5)
    e0, y, axis = (1, 0, 0, 0), (1, c, 0, F(4, 5)), (c, 1, 0, 0)
    require(lorentz(y, y) == lorentz(axis, y) == 0, "D-114 shifted null axis")
    for normal in ((F(5, 4), F(3, 4), 0, 0), (F(13, 12), 0, F(5, 12), 0)):
        tau = -lorentz(normal, y)
        for w in ((3, -4, 2, 1), (0, 1, -2, 3)):
            # G is y-flat, W is w-flat.
            current = tuple(-a*lorentz(w, e0)-b*lorentz(y, e0)+f*lorentz(y, w)
                            for a, b, f in zip(y, w, e0))
            face = (-tau*lorentz(w, axis)+lorentz(normal, w)*lorentz(y, axis)
                    -lorentz(normal, axis)*lorentz(y, w))
            trace = (lorentz(normal, axis)+tau*c)*lorentz(y, w)
            require(n*lorentz(axis, current) == -(face+trace)/(tau/n),
                    "D-114 linear tilt trace and normalized time")
    # Track powers of m and p_m in the bounds divided by beta_0 squared.
    require(F(1, 4)-F(1, 2) == -F(1, 4) and
            F(1, 2)-F(3, 4) == -F(1, 4) and 2+2*F(3, 4) == F(7, 2) and
            F(1, 2)-F(1, 8) == F(3, 8), "D-114 short time, cube diameter and width")
    print("PASS  D-114 tilted momentum and width powers")


def m0_b2_overlap():
    require(F(1, 3)-F(1, 4) == F(2, 3)-F(7, 12) == F(7, 12)-F(1, 2) == F(1, 12),
            "B2-93 two propagation gaps and the high input sum")
    for depth in (8, 11, 64, 151):
        w = depth**2//64
        n = depth**2
        for _ in range(depth-1):
            parent = (3*n+1)//2
            require(n >= 64*w and parent-n >= 32*w and 0 <= 2*parent-3*n <= 1,
                    "B2-93 rounded chain and separation")
            k = n-w
            for j in (parent-w, parent, parent+w):
                require(k >= 0 and j >= k and 3*k-2*j <= -w, "B2-93 length budget")
                require(3*(parent-j)+2*j-3*n == (parent-j)+2*parent-3*n,
                        "B2-93 displacement in weighted recursion")
                for l in (n-3*w, k, n, n+w, parent):
                    require(2*j-3*l+6*min(0, l-k) ==
                            2*j-3*n+3*(n-l)+6*min(0, l-n+w),
                            "B2-93 exact high and low coefficients")
            n = parent
    require(2-F(3, 2)*F(25, 6) == -F(17, 4) < -4 < -F(23, 6),
            "B2-93 extra face, current error and tuned pulse")
    print("PASS  B2-93 asymmetric decay, rounded windows, high weights and mixed peak")


def m0_d_annuli():
    # D-110. Check the linear terms in the mixed flux (8) at a tilted
    # normal T = (5/4,3/4,0,0) in the e frame. Use Y = (1,0,0,1)
    # and n = 1, so Y^0 = 5/4. Spatial projections are represented by
    # four-vectors tangent to the time slice. The trace is needed here.
    tau = F(5, 4)
    for w0, w1, w2, w3 in product((-1, 0, 1), repeat=4):
        trace = w0+w3
        # j_e0 = -w0 Y + W^sharp + e0 W(Y)
        j = (w3-w0, w1, w2, w3-w0)
        jt = tau*j[0]-F(3, 4)*j[1]
        lhs = (j[0]-jt/tau, j[1], j[2], j[3]-jt/tau)
        m1, m2 = -tau*w1-F(3, 4)*trace, -tau*w2
        a = -(m1+F(3, 4)*trace)/tau
        require(lhs == (F(3, 5)*a, a, -m2/tau, F(3, 5)*a),
                "D-110 tilted mixed spatial flux")
    # D = delta / (kappa+X). Decay powers of D after division by h*delta.
    cut = F(1, 8)
    moment = min(2-cut, F(1, 2)-cut, 1-cut)
    require(moment == F(3, 8) and 1-cut-F(1, 4) == F(5, 8),
            "D-110 moment and local radius")
    cap = F(1, 16)
    energy = min(moment-2*cap, cap)
    outside = F(1, 4)-cut
    require(min(energy/2, outside, cut/2, cut) == F(1, 32),
            "D-110 averaged annular decay")
    # The two audits balance both contributions to the local squared norm.
    cap = F(1, 8)
    require(moment-2*cap == cap and min(cap/2, outside, cut/2, cut) == F(1, 16),
            "D-112 localized test with the balanced angular cutoff")
    require(F(1, 4) < F(1, 2) and 3-F(1, 4) == F(11, 4),
            "D-110 kappa, beta0 and angular cutoff")
    print("PASS  D-110 tilted transverse flux and moment, cap and averaging powers")


def m0_b2_angular():
    # B2-90 (8)-(9). The axial reduction has a stationary latitude with
    # a triple zero, obtained by tuning the radius and the observation point.
    tau = F(1, 2)
    a = tau/18
    c0 = -a*a*tau/2-a*tau**2/3-2*tau**3/27
    c2, c4 = a*tau**2+4*tau**3/9, 2*tau**3/3
    mu2 = c2/(6*c4)
    z_over_mu = 2*c2-4*c4*mu2
    d = c0+c2*mu2-c4*mu2**2-z_over_mu*mu2
    require(mu2 == F(1, 8) and z_over_mu == 2*tau**3/3 and -24*c4 < 0
            and d == -325*tau**3/2592, "B2-90 cubic latitude")
    power = F(3, 2)+1+1+F(1, 3)
    require(4-power == F(1, 6) and 2*F(5, 6)-F(2, 3) == 1, "B2-90 signal and weight")
    require(F(11, 2)-F(13, 4)-2 == F(1, 4) and F(1, 3)-F(1, 4) == F(1, 12),
            "B2-90 support and squared envelope gaps")
    for child in (9, 16, 29, 400, 4095):
        parent = (3*child+1)//2
        require(F(1, 2) <= F(child, parent) <= F(4, 5)
                and abs(child-F(2*parent, 3)) <= F(2, 3), "B2-90 significant indices")
    print("PASS  B2-90 cubic latitude, face exponents, support gap and chain indices")


def m0_d_matched():
    # D-106. Restore the centered multipliers and test the sign of the drift.
    for q, u, a, b in product((F(1, 5), F(-1, 4)), (0, F(1, 7)), (F(1, 8), 1), (F(1, 4), 1)):
        c1, c2 = -u*q, 2*u*q
        omega = F(2, 3), F(-1, 2)
        x, y = (omega[0]-c1)/a, (omega[1]-c2)/b
        den = 1+x*x+y*y
        faces = (c1-omega[0])*x/(a*den)+(c2-omega[1])*y/(b*den)
        require(1/den-faces == 1, "D-106 angular weights and terminal signs")
        require(1/den**2+(x/den)**2+(y/den)**2 == 1/den, "D-106 angular integral")
    # Two constant covectors with variable amplitudes on the D-98 family.
    for bp, bm, c, s in product((F(-1), F(-3, 2)), (F(0), F(-1, 2)), (0, 1), (-2, 1)):
        dc, ds, hp, hm = F(-1, 2), F(1, 4), F(3, 5), F(4, 5)
        raw = (hp*c+hm*s)*(bp*dc+bm*ds)-(bp*c+bm*s)*(hp*dc+hm*ds)
        require(raw == (hp*bm-hm*bp)*(c*ds-s*dc), "D-106 two directions")
    # Exponents of nu and m. Positive log m powers are harmless in strict gaps.
    delta = -F(1, 3)
    require(-1-1-3*delta/2 == -F(3, 2) < -1, "D-106 moving the launch multiplier")
    alpha, kappa, duration, beta = -F(1, 2), F(1, 4), F(1), F(1, 2)
    require((alpha+duration)/2 == kappa < beta < duration and
            beta+duration == F(3, 2), "D-106 averaged width powers")
    print("PASS  D-106 terminal signs, two directions, modulation and width powers")


def m0_b2_radial():
    # B2-87. Scalar radial multiplier, the center errors and (14)-(16).
    for r, radius in product((F(1, 16), F(1, 2), F(2)), repeat=2):
        g = 1/(r+radius)
        fp = radius*g*g
        require(g >= fp and -2*g**3+2*g*g/r == 2*radius*g**3/r
                and (r > radius or fp >= 1/(4*radius)), "B2-87 radial multiplier")
    s, weight = F(5, 3), F(5, 6)
    require(weight == F(5, 2)-s < 1 and 0 < 2-s == 2*s-3 == F(1, 3),
            "B2-87 Hardy, dyadic sum and trace power")
    radius = -F(10, 17)
    length = -1-radius/6
    outer = -1-2*weight*radius
    inner = 3-2*s+radius-length
    source = 3-2*s+length+weight
    require(length <= radius and outer == inner == -F(1, 51) and source < inner,
            "B2-87 cutoff, restart and outer observation powers")
    require(F(3, 2)**3 > 2 and F(3, 2)/4 == F(3, 8),
            "B2-87 terminal chain and relative squared amplitudes")
    print("PASS  M0.B2-87 multiplier, trace powers and conditional comparison scales")


def m0_d102_separation():
    # D-102 (10) on a spatial slice. D=partial_1, Z=partial_2.
    # Test an arbitrary coefficient on Fourier pairs, also at coincident s.
    for xi, eta, transverse in product((-7, -2, 3, 6), repeat=3):
        lam = 8
        s, t = F(xi, lam), F(eta, lam)
        lhs = (t-s)*xi*transverse
        # Each derivative of w costs -i(eta-xi) in the longitudinal direction.
        rhs = s*(eta-xi)*transverse
        require(lhs == rhs, "D-102 signed spatial Jacobian")
    # Exponents of nu, allowing fixed powers of m. Keep the auxiliary truncation
    # distinct from the acceleration frequency. Check the two error placements.
    length, cutoff, fine, wave = F(-1), F(9, 4), F(7, 2), F(3)
    derivative = max(cutoff, (fine+cutoff+length)/2, cutoff+length)
    freeze, separation = F(-1, 2), F(1, 16)
    tail = (cutoff+length-fine)/2
    require(derivative == F(19, 8) and tail == F(-9, 8), "D-102 regularization")
    mixed = length+max(tail, derivative+freeze-wave,
                       cutoff+length-wave, freeze+length, 2*length)
    require(mixed+separation == -2-F(1, 16) and
            mixed+separation+2 < -F(1, 32), "D-102 separated work")
    full = 2*length+max(freeze, derivative-wave)
    require(max(full+separation, mixed+separation, length-1-F(1, 100))
            < -2-F(1, 200), "D-102 mixed primitive and weighted full product")
    # In (14) the Green bound is used at the logarithmic scale only.
    require(max(F(3, 2)-1, 3*F(3, 2)-4) == F(1, 2),
            "D-102 partial Green cost")
    # D-103 section 5, original work only. The cylindrical launch gains
    # sqrt(D_c). Use different tails on LB^2 and on A sqrt(H_1) B.
    fine = F(4)
    sharper = max((cutoff+length-fine)/2, -1+(fine+cutoff+length)/2-wave,
                  cutoff-fine/6-wave)
    require(sharper == -F(11, 8) and length+sharper+F(1, 3)+2 == -F(1, 24) < -F(1, 32),
            "D-103 narrower strip")
    print("PASS  M0.D-102 to D-104 spatial Jacobian, both separation powers and partial Green cost")


def m0_b2_selection():
    # B2-84. Exact arithmetic on the scale identities, independent of
    # existence of a graph supplying a prescribed coarse mass.
    for nu, b, root, z in product((2**8, 2**13), (1, 2, 8), (2, 5), (F(1, 8), F(1), F(2))):
        nu = F(nu)
        s, kappa, a = b**3, b**2, root**2
        prime_nu = b*nu
        lam, M = nu**3, nu**2*z
        period = s/prime_nu
        R = s*root/prime_nu**2
        eps2 = root/prime_nu
        v = kappa*z**2
        require(prime_nu**3 == s*lam and period == kappa/nu, "B2-84 period")
        require(lam*R*eps2 == a and lam*R**2 == a*period, "B2-84 pulse scales")
        require(M**2*R**2 == a*v and M**2*period/lam == v, "B2-84 length")
        require(a/max(1, M**2*R**2) == min(a, 1/v), "B2-84 two difference bounds")
        require(nu*(period+eps2) == kappa+F(root, b), "B2-84 restart")
        require(F(1, s**2)*prime_nu**6 == lam**2, "B2-84 scalar pairing")
    for l, power in product(range(15, 35), range(10)):
        Y = F(1, 2**power)
        j = (3*l+power+1)//2
        ratio = F(2**(3*l), 2**(2*j))/Y
        require(l < j and F(1, 4) < ratio <= 1 < 4*ratio, "B2-84 last crossing")
    # h = 1, Y = z^3, a = t^4. Both branches of (9) at their thresholds.
    for t in (2, 4, 8):
        a = t**4
        for z, kappa in ((F(1, t), 1), (F(1, t**2), t**4)):
            v = kappa*z**2
            require(z**2*min(v, 1/v) == F(1, a), "B2-84 insertion scale")
    print("PASS  M0.B2-84 dilation, selected crossing and period charges")


def m0_d98_growth():
    # cos(1/4) >= 1-1/32. Check only the algebraic time window and scaling.
    c, theta = F(31, 32), F(9, 8)
    require(theta*c > 1 and theta*(2-c) < F(3, 2), "D-98 growth and moment error")
    require(F(2**12, 2**9) > theta, "D-98 time prefix")
    for a, b, s, t in product(range(-2, 3), repeat=4):
        qL, q3 = -(a+b), F(a-b, 2)
        LqL, Lq3 = -(s+t), F(s-t, 2)
        require(q3*LqL-qL*Lq3 == b*s-a*t, "D-98 transverse determinant")
    for power in range(1, 13):
        nu, m = 2**power, 3*power+1
        lam, r = nu**3, F(m, 256*nu)
        D, sigma = F(2*nu**2*power**2, m**2), F(1, 64)
        alpha2, H2 = 1/(lam*r), sigma*D/2
        width2 = D**2*r**2*alpha2
        require(H2*width2/D**2 == H2*r**2*alpha2 == sigma**2*width2/(4*H2),
                "D-98 velocity and integrated force")
        require(D**4/(lam**2*H2) == width2**2/(H2*r**2), "D-98 signed Planck square")
    print("PASS  M0.D-98 transverse determinant, growth window and force scales")


def m0_graph_pulses():
    for s, y2, y3 in product((F(-2), F(-1), F(1), F(2)), range(-3, 4), range(-2, 3)):
        norm = y2*y2+y3*y3
        xi, omega = (s*s-norm)/(2*s), (s*s+norm)/(2*s)
        require(omega*omega == xi*xi+norm and omega+xi == s, "B2-81 null trace")
    for nu, a0, sign in product((16, 64, 1024), (2, 5, 8), (-1, 1)):
        wave, h, a = nu**3, F(1, nu**2), a0**2
        R, eps2 = a0*h, F(a0, nu)
        require(wave*R*eps2 == a and wave*h*h == F(1, nu), "B2-81 pulse scales")
        for tau in (F(2, 3), F(1), F(3, 2)):
            y, eta, f = F(-5, 7), F(11, 3), F(1, 4)
            x, k = y, eta
            for _ in range(2):
                x += sign*f*k/tau
                k -= sign*tau*x/f
                x += sign*f*k/tau
            require((x, k) == (-y, -eta), "B2-81 transverse parity")
    print("PASS  B2-81 null trace, pulse strength and signed transverse drift")


def m0_adjacent_force():
    # D-94 (3): strip A from each row and D from the differentiated row.
    for cp, cm, sp, sm in product((F(-1), F(0), F(3, 5), F(4, 5)), repeat=4):
        qL, q3 = -cp-cm, (cp-cm)/2
        LqL, Lq3 = -sp-sm, (sp-sm)/2
        require(q3*LqL-qL*Lq3 == cm*sp-cp*sm, "D-94 carrier determinant")
    # The relative offset is pi. At zero transverse displacement the
    # phase difference has derivative +1 in units of D and cosine -1.
    for c, s in ((F(3, 5), F(4, 5)), (F(0), F(-1))):
        cp, cm, sp, sm = -c, c, -s, s
        slope = (sm*sp+cm*cp+sp*sm+cp*cm)/2
        require(cm*sp-cp*sm == 0 and slope == -1, "D-94 center and unstable sign")
    # Powers of m, ignoring p_m powers and fixed nu factors.
    time, carrier, aperture = 1, -2, -F(1, 2)
    good = aperture+F(1, 8)
    width = carrier+time+good
    require(width == -F(11, 8) and time+width-F(1, 2) == -F(7, 8),
            "D-94 localized first wave and centered average")
    require(2*time+width == time+good == F(5, 8) and 2*time+width-1 == -F(3, 8),
            "D-94 mixed work after both faces")
    print("PASS  M0.D2 adjacent carrier sign, weighted average and mixed powers")


def m0_b2_refocusing():
    # B2-78: the transverse phase space action of one quarter pulse.
    for sign, tau in product((-1, 1), (F(2, 3), F(5, 4))):
        f = F(1, 4)
        def quarter(y, eta):
            y = y+sign*f*eta/tau
            eta = eta-sign*tau*y/f
            return y+sign*f*eta/tau, eta
        for z in ((1, 0), (0, 1), (F(5, 3), F(1, 2))):
            require(quarter(*quarter(*z)) == (-z[0], -z[1]), "B2-78 period parity")
    for alpha in (F(1, 10), F(1, 2), F(15, 16)):
        power = (1+alpha)/4
        require(2*power-alpha == 1-2*power > 0, "B2-78 window and oscillator gaps")
    # B2-78b: track the m power after the nu factors in B_* sqrt(w/lambda)
    # cancel, then track nu powers in the charge example at the central cut.
    for A in (1, 2, 11, 40):
        p = 8*A+14
        radius = -F(p, 2)
        require(A+1+(3*A+5)+radius == -1 and A+(3*A+5)+radius == -2,
                "B2-78b plateau margin and commuted first moment")
        require(1+p-p == 1, "B2-78b central charge in m")
    amp, d, r, lam, M = -1, -1, -1, 3, 2
    require(d+amp-3*F(r, 2) < 0 and amp-F(r, 6) < 0 and M+r > 0 and
            d+2*amp-r < d and lam+r+2*amp == 0,
            "B2-78b lifespan, slope norm, smoothing, mass and charge")
    print("PASS  B2-78 transverse parity and central packet scales")


def m0_adjacent_momentum():
    # D-90 (2): kernel moments in the linearized spatial coordinates.
    # Each Taylor remainder has net derivative cost mu^2 / U^2.
    for power, moment in ((0, 2), (1, 3), (2, 4)):
        require(power-moment == -2, "D2 adjacent multiplier remainder")
    for ratio in (4, 16, 1024):
        for mass in (F(0), F(1, 100), F(1)):
            # mass = mu d X. Compare the two conditional gains of D-90 §5.
            udx = ratio*mass
            remainder = udx/ratio**2
            require(udx/ratio+remainder <= 2 and
                    (udx/isqrt(ratio)+remainder)**2 <= 4*udx,
                    "D2 linear oscillation thresholds")
    # Check the scalar components of the two current differences, without
    # zeroing either time face or identifying the two velocities.
    for x, b, e in product((F(-1, 7), F(1, 3)), (0, F(1, 5)), (1, -2)):
        y = x+b
        mom, f, tail = 3, -7, 5
        require((y*mom-y*y*e/2)-(x*mom-x*x*e/2) == b*(mom-x*e)-b*b*e/2,
                "D2 adjacent face")
        require(-(tail+f)*(mom-x*e)+tail*(mom-y*e) == -f*(mom-x*e)-b*tail*e,
                "D2 adjacent tail")
        dx, db, domega = 3, 2, -4
        jm, je, gap = F(-1, 3), F(5, 7), F(1, 9)
        jmc, jec = jm+gap*mom, je+gap*e
        delta = ((dx+db)*(jmc-y*jec)-dx*(jmc-x*jec)+b*domega*je)
        require(delta == db*(jm-y*je+gap*(mom-y*e))
                + b*((domega-dx)*je-gap*dx*e), "D2 two fluxes and velocity differences")
    print("PASS  D-90 adjacent frequency powers, partial face, mixed fluxes and tail sign")


def m0_transported_momentum():
    # D-88 (1), powers of nu, m and R0 for the two faces and the bulk.
    for nu, m, ratio in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
        lam, d, X = 3*nu, m-nu, m-nu
        mu = 2*nu-2*m
        U = mu+ratio
        require(U+X-lam == -2*nu-m+ratio, "D2 first trace face")
        require(2*U+X-2*lam == -3*nu-3*m+2*ratio, "D2 second trace face")
        require(3*U+d+X-2*lam == -2*nu-4*m+3*ratio, "D2 trace bulk")
    for rho in (F(0), F(1), F(3, 2)):
        require(max(rho-1, 3*rho-4) <= F(1, 2), "D2 trace at the cutoff edge")
    for saving, cost in [(F(0), 1), (F(3, 4), F(1, 2)), (F(3, 2), 0)]:
        require(1-2*saving/3 == cost, "D2 conditional oscillation improvement")
    # A common real impulse leaves a signed partial face even after centering
    # has removed its spatial variation from the diagonal.
    impulse = (0, F(1, 4), 0)
    work = [(a-b)*(a+b)/2 for a, b in zip(impulse, impulse[1:])]
    require(work[0] == F(-1, 32) and sum(work) == 0, "D2 partial momentum faces")
    print("PASS  M0.D transported band, signed trace, partial faces and conditional powers")


def m0_displaced_cones():
    # B2-75 (5)-(6) on a quadratic momentum matrix, including the null direction.
    axes = [(1, 0, 0), (0, -1, 0), (F(3, 5), 0, F(4, 5))]

    def dot(x, y):
        return sum(a*b for a, b in zip(x, y))

    for z, v in [(-F(1, 8), (F(1, 8), 0, 0)), (F(1, 9), (0, F(1, 11), -F(1, 13)))]:
        for a, c in product(axes, repeat=2):
            h = 1-F(1, 2)*(z+dot(a, v))**2
            velocity = [h*x-(z+dot(a, v))*(y-x*dot(a, v)) for x, y in zip(a, v)]
            defect = 1-F(1, 2)*(z+dot(c, v))**2-dot(velocity, c)
            gap = 1-dot(a, c)
            require(defect == gap*(1+F(1, 2)*(dot(a, v)**2-z**2))
                    - F(1, 2)*(dot(c, v)-dot(a, v))**2, "B2-75 displaced cone")
            require(F(9, 10)*gap <= defect <= F(11, 10)*gap,
                    "B2-75 signed quadratic separation")
            if z+dot(a, v) == 0:
                require(tuple(velocity) == a, "B2-75 parallel propagation")
    for power in (1, 2, 5, 13):
        cut, orders, p = 3*power+5, power+1, 8*power+14
        width = 2*(orders+cut)
        require(F(power+1-cut, 2) == -power-2, "B2-75 discard")
        require(1+width == p-1 and width-p == -2, "B2-75 two packet scales")
        require(p-1+(p+1)-5*p == -3*p and 1+6*p < 8*p,
                "B2-75 sampling loss and second label")
    print("PASS  B2-75 displaced cones, packet scales and discarded products")


def m0_opposite_rows():
    # Signed null chords for B2-72 and B2-73. Include both time orders.
    directions = ((1, 0, 0), (0, -1, 0), (F(3, 5), 0, F(4, 5)))
    dot = lambda a, b: sum(x*y for x, y in zip(a, b))
    for a, b in product(directions, repeat=2):
        for t, tau in product((-3, 2), repeat=2):
            z = [tau*(x-y) for x, y in zip(a, b)]
            if dot(z, z):
                require(tuple(x-2*dot(b, z)*y/dot(z, z) for x, y in zip(b, z)) == a,
                        "B2-72 reflected velocity")
            w = [t*x+tau*y for x, y in zip(b, a)]
            require(dot(w, w)-(t+tau)**2 == -t*tau*sum((x-y)**2 for x, y in zip(a, b)),
                    "B2-73 two signed time gaps")
    # Powers of m in terminal angular radius, missed samples and long gaps.
    require(1 + 2*5 == 11 and 2*6 + 11 == 23 and 1 + 2*30 == 61,
            "B2-73 packet and chord tolerances")
    require(11 + 13 - 40 == -16 and 80 > max(61, 13 + 23),
            "B2-73 integrated losses and long separations")
    for i in range(1, 11):
        for j in range(11):
            r = F(j, 10)
            require(r*(1-r)**i <= F(1, 1+i), "opposite event sampling")
    print("PASS  B2-72/73 signed chord tests, powers and finite sampling costs")


def m0_centered():
    # D-82 impulse primitive on a partial interval, with variable remainder.
    def dot(x, y):
        return sum(a*b for a, b in zip(x, y))

    def add(x, y, scale=1):
        return tuple(a+scale*b for a, b in zip(x, y))

    impulse = ((2, -1), (1, 3), (4, -2), (2, -1))
    err = ((1, 0), (2, 1), (-3, 5), (4, -1))
    for energy in (0, 1, F(-2, 3)):
        moment = [add(add((3, 7), e), i, energy) for e, i in zip(err, impulse)]
        for end in range(1, len(impulse)):
            dm = [add(impulse[k+1], impulse[k], -1) for k in range(end)]
            work = sum(dot(v, add(moment[k], moment[k+1])) for k, v in enumerate(dm))
            faces = dot(add(impulse[end], impulse[0], -1), add(moment[0], moment[end]))
            rem = sum(dot(v, add(add(err[k], err[k+1]), add(err[0], err[end]), -1))
                      for k, v in enumerate(dm))
            require(work == faces+rem, "D-82 two faces and residual on partial impulses")
    # Powers of m and p_m for the first width and comparable shells.
    kappa_m = F(1, 4)
    require(2*kappa_m-1 == -F(1, 2) and 1+kappa_m > 1 and
            F(1, 2)+kappa_m == F(3, 4) and F(1, 2)-F(5, 2) == -2,
            "D-82 first moment, mixed majorant and centered target")
    print("PASS  D-84 partial vector impulses and centered scales")


def m0_exterior():
    # B2-69. Compare with M = nu^2 m^5 at the longest interval.
    cut = 5
    thick = 1+2*cut
    require(F(1-cut, 2) == -2 and thick == 11 and -12+2*cut == -2,
            "B2-69 projected charge, front width and central cutoff")
    require(1+2*20 == 41 and -12*6+2*thick+F(1, 2) == -F(99, 2),
            "B2-70f free angular logarithm and complementary Gram")
    centers = F(1, 8)
    require(centers/2-F(1, 2)+F(2, 6) == -F(5, 48) and
            2*centers-F(1, 4) == 0 and centers-1 == -F(7, 8),
            "B2-70c circular Sobolev exponent and uncovered charge")
    # A_00 = sqrt(1+|q_sp|^2-q_0^2)/(1+|q_sp|^2).
    for time, space in ((1, 0), (0, 1), (3, 4), (1, 1)):
        numerator = F(space**2-time**2, 2)
        require(numerator-space**2 == -F(space**2+time**2, 2),
                "B2-70c momentum coefficient oscillation")
    # Powers in Gamma. Width W_0, integrated charge, stationary term
    # after both spatial masks, and absolute second insertion error.
    width, eps = F(5, 4), -8
    charge = eps+3*width
    first = 1+eps+width-F(3, 2)
    require(charge == -F(17, 4) and first == -F(29, 4) and
            1+2*charge == -F(15, 2) and
            max(1+2*charge, 1+eps-2*width, -8) < first,
            "B2-70d two-mask scale separation")
    for rho, w in ((F(7, 8), F(1, 12)), (F(1), F(0)), (F(9, 8), F(-1, 10))):
        require(rho+(1+w*w)/rho == 2+((rho-1)**2+w*w)/rho,
                "B2-70e stationary quadratic change")
    print("PASS  B2-71 and D-81 angular powers, circular charge and two-mask test")


def m0_restricted_variations():
    # B1-10. The first input to the descent is the interval count.
    a = F(3, 2)
    depth_power = 0
    for i in range(1, 12):
        depth_power = a*(1+depth_power)
        p_i = (1+depth_power)/2
        require(depth_power == 3*(a**i-1) and
                1-depth_power*F(2, 3) == -3*(a**(i-1)-1) and
                2*p_i-1 == depth_power, "B1-10 crossing and trace powers")
    require(2*(F(1, 2)-F(2, 3)) == -F(1, 3), "B1-10 free squared cost")
    require(F(9, 2)*F(2, 9) == 1 and 4*F(3, 4) == 6*F(1, 2),
            "B1-11 subinterval and sixth power")
    # Fourier projection for two compatible trace vectors with exact lengths.
    for x, y in product(((0, 0), (3, 4), (-5, 12), (0, -6)), repeat=2):
        xx, yy = sum(t*t for t in x), sum(t*t for t in y)
        ratio = F(1) if xx <= yy else F(isqrt(yy), isqrt(xx))
        z = tuple(ratio*t for t in x)
        require(sum(t*t for t in z) == min(xx, yy) and
                sum((a-c)**2+(b-c)**2 for a, b, c in zip(x, y, z))
                <= sum((a-b)**2 for a, b in zip(x, y)),
                "B1-11 separate trace lengths")
    print("PASS  B1-10/12 partition, variation frequencies and two segments")


def m0_screen_momentum():
    # D-78 (4) and (13) for a transverse impulse with arbitrary sign.
    for energy, initial in product((F(5, 7), F(-2, 3)), (0, F(1, 3))):
        impulse, momentum, signed = F(0), initial, F(0)
        for step in (F(2, 7), F(-3, 5), F(11, 35)):
            signed -= (momentum+energy*step/2)*step
            impulse += step
            momentum += energy*step
            require(signed == -initial*impulse-energy*impulse**2/2,
                    "D-78 signed square and the two time faces")
        require(impulse == 0 and signed == 0, "D-78 zero net impulse")
    # Powers of (nu, m, p_m). Divide GG, DD and GD by the proposed inner budget.
    def shift(u, v):
        return tuple(x+y for x, y in zip(u, v))

    d, alpha, inverse = (-1, 1, 0), (-1, -F(1, 2), 0), (2, -1, 5)
    gg = shift(shift(d, d), inverse)
    dd = shift(gg, (0, 0, -2))
    gd = shift(shift(shift(d, alpha), (0, 0, -F(1, 2))), inverse)
    require(gg == (0, 1, 5) and dd == (0, 1, 3) and gd == (0, -F(1, 2), F(9, 2)),
            "D-78 two diagonal and one mixed ratio")
    # D-79. X p_m sqrt(d D_c), the allowance and the direct work multiplier.
    root = tuple(F(x, 2) for x in shift(d, (-1, 3, 0)))
    outer = shift(shift(d, root), (0, 0, 1))
    require(outer == (-2, 3, 1) and
            shift(outer, (2, -F(7, 2), 2)) == (0, -F(1, 2), 3) and
            shift(outer, (2, -F(5, 2), 0)) == (0, F(1, 2), 1),
            "D-79 outer allowance and normalized work")
    print("PASS  D-78/80 signed impulse, diagonal, mixed and outer powers")


def m0_moving_primitive():
    # D-75 (8)-(10) in a T frame, with tangential and longitudinal boosts.
    def dot(v, w):
        return sum(a*b for a, b in zip(v, w))

    def sharp(v):
        return (-v[0], *v[1:])

    def add(u, v, cu=1, cv=1):
        return tuple(cu*a+cv*b for a, b in zip(u, v))

    def current(g, d, e):
        return add(add(sharp(g), sharp(d), -dot(d, e), -dot(g, e)),
                   e, 1, dot(g, sharp(d)))

    rows = [(F(2), F(-3), F(1), F(4)), (F(-2), F(2), F(0), F(0)),
            (F(1, 3), F(1, 5), F(-2, 7), F(4, 9))]
    for e in ((F(1), 0, 0, 0), (F(5, 4), 0, F(3, 4), 0), (F(5, 3), F(4, 3), 0, 0)):
        tau = 1/(e[0]-e[1])
        y = (tau, tau, 0, 0)
        require(dot(sharp(e), e) == dot(sharp(y), e) == -1, "D-75 tilted time axis")
        for g, d, phi in product(rows, repeat=3):
            cg, cd = -g[0]/tau, -d[0]/tau
            good_g, good_d = add(g, sharp(y), 1, -cg), add(d, sharp(y), 1, -cd)
            q = add(good_d, good_g, cg, cd)
            require(q[0] == 0 and dot(q, y) == dot(g, sharp(d))-dot(good_g, sharp(good_d)),
                    "D-75 mixed covector")
            rhs = ((2*cg*cd-dot(q, e))*dot(phi, y) + dot(q[2:], phi[2:])
                   + (dot(phi, e)+phi[1]/tau)*dot(q, y)
                   + dot(phi, current(good_g, good_d, e)))
            require(dot(phi, current(g, d, e)) == rhs, "D-75 moving screen and parallel signs")
            require(current(g, g, y)[0] == dot(g, y)**2/tau + tau*dot(g[2:], g[2:]),
                    "D-75 null face")

    # Powers of nu before logarithms, in the order of D-75 §§2 and 3.
    low, high, a, window, k0, x, lam = 2, F(9, 4), -F(31, 16), -F(63, 32), F(19, 8), -1, 3
    costs = (5*high/6-low, a+5*high/6, -low-window, 2*(window-a), high-k0)
    require(max(costs) == -F(1, 32) and x+max(costs) < -1-F(1, 100),
            "D-75 averaged gradient error")
    green = (high+x-7*F(lam, 6), k0+high+x-2*lam, 2*(high+x-lam),
             2*k0+x-2*lam, 2*(low-lam), 2*high+max(0, high+a)+x-2*lam)
    require(max(green) == -2 and green[4] == -2 and all(z < -2 for i, z in enumerate(green) if i != 4),
            "D-75 Green terms, with log gain at the low shell")
    require(F(1, 2) + F(1, 4) == F(3, 4) and
            F(1, 2) - F(5, 2) == -2 and -F(5, 2) + F(7, 2) == 1,
            "D-75 inner and outer powers")
    print("PASS  D-75 polarized current, faces, averaging and Green powers")
    # D-76c and D-77. Keep powers of nu, m, p_m in that order.
    def powers(*terms):
        return tuple(sum(column) for column in zip(*terms))

    def scale(a, t):
        return tuple(a*z for z in t)

    inner, outer = (low, -2, 0), (low, 2, 0)
    duration, average = (x, 1, 0), (window, 0, 0)
    shifted = powers(duration, scale(-1, outer), scale(-1, average))
    require(shifted == (-F(33, 32), -1, 0) and
            powers(duration, scale(-1, inner), scale(-1, average)) == (-F(33, 32), 3, 0),
            "D-76c shifted longitudinal derivative")
    require(powers(scale(F(1, 2), shifted), (1, -F(1, 2), F(5, 2))) == (F(31, 64), -1, F(5, 2)) and
            powers(shifted, (2, -F(7, 2), 2)) == (F(31, 32), -F(9, 2), 2),
            "D-76c absolute ratios on the same graph")
    face, gap, cut = (1, F(1, 2), 0), (-1, F(1, 2), -3), (-1, 3, 0)
    budget = (0, 1, -2)
    require(powers(face, (0, 0, 1), gap) == budget and
            powers(face, scale(-1, gap), (-2, 1, -5)) == budget and
            powers(face, scale(-1, cut), (-2, F(7, 2), -2)) == budget,
            "D-77 fixed gap, quotient and exterior")
    print("PASS  D-76c shifted pair and D-77 signed criterion powers")


def l36_composition():
    card = read(ROOT / "work/L36.md")
    rows = re.findall(r"(?m)^\| \[L(\d+)\]\(\.\./tex/(\w+\.tex)\) \| [^|\n]+ \| ([0-9A-F]{12}) \|$", card)
    order = [str(i) for i in range(13, 36)]
    require([j for j, _, _ in rows] == order, "L36 input order")
    guide = ROOT / "review/2026-12-26-composition.html"
    html = read(guide)
    entries = re.findall(r'<article id="l(\d+)">(.*?)</article>', html, re.S)
    require([j for j, _ in entries] == order, "L36 review order")
    seen, ancestors = {}, {}
    pairs = lemmas = 0
    for (j, name, prefix), (_, block) in zip(rows, entries):
        src = ROOT / "tex" / name
        require(name not in seen and sha256(src.read_bytes()).hexdigest()[:12].upper() == prefix,
                f"L36 source version {name}")
        require(f'href="../tex/{name}"' in block and f"<code>{prefix}</code>" in block,
                f"L36 guide version {name}")
        code = read(src)
        refs = set(re.findall(r"\\href\{([^}]+)\}", code))
        if j == "13":
            # Motivation only. This graph records citations, not logical necessity.
            refs.discard("../work/L12-05-result.md")
        require(refs <= seen.keys(), f"L36 forward or foreign link in {name}")
        targets = {seen[ref] for ref in refs}
        require(targets == set(re.findall(r'href="#l(\d+)"', block)), f"L36 guide citations L{j}")
        ancestors[j] = targets.union(*(ancestors[v] for v in targets))
        labels = re.findall(r"\\label\{(lem:[^}]+)\}", code)
        anchors = re.findall(r'href="([^"]+\.html)#(lem:[^"]+)"', block)
        require(labels and [k for _, k in anchors] == labels and
                all(path.endswith("-" + src.stem + ".html") for path, _ in anchors),
                f"L36 guide lemmas L{j}")
        pairs += len(targets)
        lemmas += len(labels)
        seen[name] = j
    require(ancestors["35"] == set(order[:-1]) and (pairs, lemmas) == (79, 67), "L36 coverage")
    pages = {"": html}
    for href in re.findall(r'href="([^"]+)"', html):
        name, _, anchor = href.partition("#")
        if name not in pages:
            pages[name] = read(guide.parent / name)
        if anchor:
            require(pages[name].count(f'id="{anchor}"') == 1, f"L36 guide target {href}")

    # Uniform mass threshold versus the larger existence threshold on short slabs.
    for gap in (F(1, 12), F(1, 48), F(1, 4096)):
        r = F(5, 3) + gap
        extra = 1 + 6*gap - (2*r - 3)
        require(extra == F(2, 3) + 4*gap and extra*3/(2+12*gap) == 1,
                "L36 relative slab length")
    require(-3 + 4*F(3, 4) == -3 + 6*F(1, 2) == 0 and -3 + 4*F(1, 2) == -1,
            "L36 gap powers")
    exponents = set()
    for base in ((8, 8, 12), (8, 12, 8), (12, 8, 8)):
        for shift in ((0, 0, 0), (1, 0, -1), (1, -1, 0), (0, 1, -1)):
            p = [F(x+y, 28) for x, y in zip(base, shift)]
            require(sum(p) == 1 and min(p) > 0 and max(p) < F(1, 2), "L36 Jacobi time sum")
            exponents.update(p)
    require(exponents == {F(i, 28) for i in (7, 8, 9, 11, 12, 13)}, "L36 finite Jacobi menu")
    theta, a0, a1, b = F(29, 16), F(43, 64), F(27, 40), F(257, 256)
    require(F(2, 3) < a0 < a1 < 3*theta/8 and 1 < b < 3*a0/2 and
            theta - 8*a1/3 == F(1, 80) and F(11, 6) - theta == F(1, 48),
            "L36 two uniqueness gaps")
    print(f"PASS  L36 composition guide, {lemmas} lemmas, {pairs} citation pairs, restart powers")


def m0_ball_incidence():
    # Powers of (nu, m, h, alpha, A) in B2-66. Constants such as c_2 are suppressed.
    def powers(*terms):
        return tuple(sum(n * v[i] for n, v in terms) for i in range(5))

    lam, d, radius = (3, 0, 0, 0, 0), (-1, 1, 0, 0, 0), (-2, 3, -1, 1, 0)
    t0, area = (-1, -4, -2, 0, 0), (0, 0, 0, 0, 1)
    theta = (-1, 10, 0, 1, F(1, 8))
    osc = powers((1, lam), (1, t0), (2, theta))
    require(osc == (0, 16, -2, 2, F(1, 4)) and
            powers((1, lam), (1, d), (1, area), (2, theta)) == (0, 21, 0, 2, F(5, 4)),
            "B2-66 cap and shell count")
    require(powers((2, lam), (F(1, 2), area), (1, radius), (1, d),
                   (3, theta), (-6, osc)) == (0, -62, 11, -8, F(-5, 8)),
            "B2-66 angular complement")
    require(powers((1, lam), (2, radius), (-1, t0)) == (0, 10, 0, 2, 0) and
            powers((1, lam), (1, d), (1, area), (2, radius), (-2, t0)) == (0, 15, 2, 2, 1),
            "B2-66 moving cap and physical shell diagonal")
    require(F(1, 16) - F(1, 2) + F(1, 3) == -F(5, 48) and F(7, 2) - 4 == -F(1, 2),
            "B2-66 exact family energy and exterior powers")
    print("PASS  B2-66 simultaneous ball exponents")


def l35_flow():
    manuscript_tex("flow", "L35",
                   {"sec:fl-statement", "eq:fl-graph", "eq:fl-geometry", "eq:fl-norms", "eq:fl-mass",
                    "eq:fl-data", "lem:fl-main", "eq:fl-flow", "eq:fl-equality", "eq:fl-balls",
                    "eq:fl-restart", "sec:fl-planes", "eq:fl-chart", "eq:fl-room", "eq:fl-envelope",
                    "eq:fl-one", "lem:fl-planes", "eq:fl-change", "eq:fl-solved", "eq:fl-defect",
                    "eq:fl-increment", "sec:fl-tail", "lem:fl-tail", "eq:fl-cell", "eq:fl-time",
                    "eq:fl-weight", "eq:fl-higher", "eq:fl-count", "sec:fl-lattice", "eq:fl-scale",
                    "eq:fl-sum", "eq:fl-lists", "eq:fl-spatial", "eq:fl-space-time", "eq:fl-height",
                    "sec:fl-balls", "eq:fl-small", "eq:fl-cut", "eq:fl-thin", "sec:fl-tests",
                    "sec:fl-pulse", "sec:fl-tilt", "eq:fl-tilt", "eq:fl-tilt-data", "eq:fl-shift",
                    "eq:fl-split", "sec:fl-maximal", "sec:fl-scope"},
                   date="2026-12-26")
    # Recover H^1 at the fixed lower threshold and check the upper-order count.
    for r in (F(5, 3), F(17, 10), F(7, 4)):
        require(2*(2-r)+2*(r-1) == 2 and 2*(1+r)-2*(r-1) == 4,
                "L35 H1 envelope at any lower order")
        for b in (r, F(15, 8), F(2), F(5, 2)):
            require(-(2*r-3)+2*(r-1) == -(2*b-3)+2*(b-1) == 1,
                    "L35 reweight the entire envelope")
            if b < 2:
                require(F(1, 3) <= 2*b-3 < 1 and 2-b > 0 and b-1 > 0,
                        "L35 strict interval exponent and high-to-low decay")
            else:
                require(4-2*b <= 0, "L35 Bernstein tail above order two")

    # Integral of (1-theta)^(-3) from zero to 1/2. No inradius appears.
    require(F(1, 2)*(2**2-1)*F(13, 2)**2 == F(507, 8), "L35 convex variance")
    for slope in (F(0), F(1, 9), F(4, 5)):
        eta2 = slope**2/(1+slope**2)
        for fp in (F(-1, 5), F(0), F(2, 7)):
            q = 1+slope**2+2*slope*fp+fp**2*eta2
            require(q == (1+slope**2)*(1+slope*fp/(1+slope**2))**2
                    and q*eta2 == (slope+fp*eta2)**2,
                    "L35 timelike tilted wave and signed null contraction")
    # L35-03d (R3). The normalized radial pulse has power zero at both
    # boundary orders. At equality w_j^2 cancels the interval logarithm.
    for a in (F(5, 3), F(7, 4), F(15, 8), F(2)):
        amp = F(3, 2)-a
        require(amp < 0 and 2*amp+(2*a-3) == 0,
                "L35 radial observation and projected error powers")
        require(1-(2*a-3) == 4-2*a >= 0, "L35 pulse window factor")
    for j in (1, 20, 200):
        k = 4  # Window size 2^(-k-j).
        require(1 <= F(1+j+k, 1+j) <= 1+k, "L35 radial pulse logarithm")
    # L35-03d (R4)-(R5). Recover the lower observation at positive order gap.
    r = F(7, 4)
    for b in (F(29, 16), F(15, 8), F(31, 16)):
        gap = b-r
        require(0 < gap < F(1, 4) and -2*gap-(2*r-3)+(2*b-3) == 0,
                "L35 additional observation weight cancels cell dilation")
    print("PASS  L35 lower thresholds, observation powers, clipped balls, tilt and focus")


def m0_transverse_component():
    # D-71 (3), (7), (8). Check powers of m and log(2+m).
    eps = F(-3, 2)
    loss = -eps/2
    require(F(1, 2)+1+eps/2 == F(1, 2)+loss-F(1, 2) == F(3, 4),
            "D-71 strip and complement in the event norm")
    require(F(1, 2)+loss-F(1, 4) == 1 and F(1, 2)-F(5, 2) == -2,
            "D-71 sufficient variation and face rate")
    require(-(eps+F(1, 2))/2 == F(1, 2) and F(9, 4)-F(31, 16) == F(5, 16),
            "D-71 frozen face and directional smoothing scales")
    require(-2+F(7, 2) == F(3, 2) and 1-F(3, 2) == -F(1, 2),
            "D-71 carrier relative to M and derivative relative to carrier")
    # The entries are transverse. Write u = 1 + sqrt(3)/2 symbolically.
    # Each difference is (x*u, y). Check both diagonal entries and the cross term.
    carriers = [(1, F(1, 2)), (1, F(-1, 2)), (0, F(0))]
    for n in (2, 3):
        gaps = [(x-a, y-b) for j, (x, y) in enumerate(carriers[:n])
                for a, b in carriers[:j]]
        require(sum(x*y for x, y in gaps) == 0 and
                sum(x*x for x, y in gaps) == (0 if n == 2 else 2) and
                sum(y*y for x, y in gaps) == (1 if n == 2 else F(3, 2)),
                "D-71 transverse variance before division by eight")
    print("PASS  D-71 transverse component powers, strip balance and carrier variance")


def l34_assembly():
    manuscript_tex("assembly", "L34",
                   {"sec:asm-data", "eq:asm-graph", "eq:asm-metric", "eq:asm-norms", "eq:asm-data",
                    "lem:asm-main", "eq:asm-solution", "eq:asm-mass", "eq:asm-log",
                    "sec:asm-cells", "eq:asm-height", "lem:asm-cells", "eq:asm-square",
                    "eq:asm-shift", "eq:asm-sampling", "eq:asm-in", "eq:asm-kernel",
                    "eq:asm-center", "sec:asm-tests", "eq:asm-price", "eq:asm-disjoint",
                    "sec:asm-patch", "eq:asm-chart", "eq:asm-small", "eq:asm-pull",
                    "lem:asm-overlap", "sec:asm-sum", "lem:asm-sum", "eq:asm-out",
                    "sec:asm-energy", "eq:asm-diff", "eq:asm-tail", "eq:asm-primitive",
                    "eq:asm-envelope", "eq:asm-z", "sec:asm-time", "eq:asm-interval",
                    "eq:asm-subset", "sec:asm-weight", "eq:asm-young", "eq:asm-logcell",
                    "eq:asm-logfull", "sec:asm-sharp", "sec:asm-next", "eq:asm-next"},
                   date="2026-12-26")
    # In eq:asm-center the output index counts cells in dimension three.
    # At the weighted exponent the cube of the square sum bounds sixth powers.
    for r in (F(5, 3), F(17, 10), F(7, 4)):
        rho, gap = r-F(3, 2), r-F(5, 3)
        require((-2*(1-rho)+(r-1))/3 == r-2 < 0,
                "L34 interpolated lattice estimate")
        require(1+6*gap-2*rho == F(2, 3)+4*gap and 2*rho == 2*r-3,
                "L34 strict mass absorption and physical interval power")
    require(6*(F(5, 3)-F(3, 2)) == 1 and 3*F(2, 9) == F(2, 3),
            "L34 sixth powers and logarithmic estimate")
    require(F(3, 4)*(F(5, 3)-1) == F(1, 2), "L34 low price without planes")
    for b in (F(5, 3), F(7, 4), F(2), F(15, 4)):
        order = 2*(int(b/2)+1)
        for l, n in product(range(22), repeat=2):
            m = min(order-b, b-F(3, 2))
            measured = b*(l-n)+max(-order*max(0, l-n), -order*l+F(3, 2)*n)
            require(measured <= -(order-b)*max(l-n, 0)-(b-F(3, 2))*max(n-l, 0)
                    <= -m*abs(n-l), "L34 samples, upper output and annular primitive")
    for k, j, l in product(range(19), repeat=3):
        require(1+j <= (1+k+l)*(1+abs(j-k-l)), "L34 shifted output weight")
        require(1+k+j <= (1+k+l)*(1+abs(j-l)), "L34 short interval shift")
    print("PASS  L34 lattice samples, weight shifts, interval and sixth-power exponents")


def l33_local():
    manuscript_tex("local", "L33",
                   {"eq:loc-graph", "eq:loc-metric", "eq:loc-norm", "eq:loc-target",
                    "lem:loc-trace", "eq:loc-solved", "eq:loc-momentum",
                    "lem:loc-ext", "eq:loc-block", "eq:loc-shift", "eq:loc-height",
                    "eq:loc-product", "lem:loc-error", "eq:loc-error", "eq:loc-return",
                    "lem:loc-target", "eq:loc-chart", "eq:loc-size", "eq:loc-step",
                    "eq:loc-path", "eq:loc-distance", "eq:loc-restrict",
                    "lem:loc-reflect", "eq:loc-reflect", "eq:loc-seam", "eq:loc-moments",
                    "lem:loc-short", "eq:loc-short", "eq:loc-gap", "eq:loc-window",
                    "eq:loc-rwindow", "lem:loc-unique", "eq:loc-small", "eq:loc-smoothed",
                    "eq:loc-recover", "eq:loc-dualstep", "eq:loc-dualiter",
                    "eq:loc-close", "sec:loc-next"}, date="2026-12-26")
    collar = (-10, 40, -45, 16)
    for k in (-1, 0, 1, 2):
        moment = sum(c*F(-i)**k for i, c in enumerate(collar, 1))
        require(moment == 1, f"L33 reflection moment {k}, including adjoint trace")
    for r in (F(5, 3), F(17, 10), F(7, 4)):
        rho = r-F(3, 2)
        require(min(rho, 1-rho, 2-r) >= F(1, 6) and
                rho+r-1 == 2*r-F(5, 2) <= 1, "L33 centered blocks and compact smoothing")
    require(F(1, 2)-F(2, 3) == -F(1, 6) and F(1, 6)-F(2, 3)+F(1, 2) == 0,
            "L33 sharp shifted Sobolev and sixth power weights")
    # Six times the log2 of the factor in eq:loc-return after division by eta^(11/6).
    for j, k, l in product(range(26), repeat=3):
        if k > l:
            continue
        log6 = 11*j-4*k-7*l-6*max(0, j-k)-6*max(0, j-l)
        if l <= j:
            require(log6 == -(j-l)-2*(l-k), "L33 low inputs in the compact covariance")
        else:
            require(log6 <= -2*abs(j-k)-7*(l-j), "L33 large input in negative order")
    print("PASS  L33 shifted weights, compact covariance and four reflection moments")


def l32_uniqueness():
    manuscript_tex("uniqueness", "L32",
                   {"eq:path-chart", "eq:path-flux", "eq:path-system", "eq:path-data",
                    "eq:path-input", "lem:path-trace", "eq:path-time", "eq:path-inverse",
                    "lem:path-residual", "eq:path-residual", "eq:path-two", "eq:path-covariance",
                    "eq:path-negative", "eq:path-sharp", "eq:path-symbol", "eq:path-central",
                    "eq:path-gap", "eq:path-window", "lem:path-short", "eq:path-flow",
                    "eq:path-count", "eq:path-low", "eq:path-improve", "eq:path-symplectic",
                    "lem:path-target", "eq:path-fixed", "eq:path-direct", "lem:path-unique",
                    "eq:path-weak", "eq:path-recover", "eq:path-admit", "eq:path-step",
                    "eq:path-close", "sec:path-next"}, date="2026-12-26")
    for r in (F(5, 3), F(17, 10), F(7, 4)):
        sigma = 2*(r-1)-F(1, 2)
        require(r-(F(5, 2)-r) == sigma <= 1 and r-F(3, 2) > F(1, 8),
                "L32 residual from two input blocks")
        require(r-F(1, 2)+r-1 == 2*(r-F(3, 4)) == 1+sigma >= F(11, 6),
                "L32 low return and cubic remainder in negative order")
    upper, lower = F(11, 6), F(16, 9)
    theta = (upper+lower)/2
    a, a_prime = F(2, 3)+F(1, 288), F(2, 3)+F(1, 144)
    b = (1+3*a/2)/2
    require(upper-lower == F(1, 18) and 1 < b and 2*b/3 < a < a_prime < 3*theta/8,
            "L32 recovery and count have a common frequency window")
    print("PASS  L32 cutoff powers, low output and strict restart gap")


def m0_hessian_pulses():
    # B2-63 (9) in powers of (nu, m, h). The affine-slope amplitude
    # has powers (-1, 1, 0) when present. h is the final frequency factor.
    u0 = (F(17, 9), F(1, 3), F(0))
    amplitude = (-F(1, 2), F(1, 2), F(0))
    for freq, delta, duration, trace, mixed, square in (
            (u0, amplitude, (-1, 1, 0), (-F(10, 3), 0, 0),
             (F(1, 18), F(11, 6), 0), (F(1, 9), F(2, 3), 0)),
            ((2, 0, 0), (-F(1, 2), -1, 0), (-1, 0, 0), (-F(7, 2), -1, 0),
             (0, 0, 0), (0, -2, 0)),
            ((2, 1, 1), amplitude, (-1, 1, 0), (-F(7, 2), -1, -F(3, 2)),
             None, (0, 0, -1))):
        require(tuple(a-F(3, 2)*u for a, u in zip(delta, freq)) == trace,
                "B2-63 compatible trace")
        require(tuple(l+2*a-u for l, a, u in zip((3, 0, 0), delta, freq)) == square,
                "B2-63 Hessian square")
        if mixed is not None:
            cost = tuple(z+a+F(d-u)/2 for z, a, d, u in
                         zip((2, 1, 0), delta, duration, freq))
            require(cost == mixed and 2*freq[0]+duration[0] <= 3,
                    "B2-63 transverse mixed term and aperture")
            projected = tuple(r+F(u+d)/2-u-a for r, u, d, a in
                              zip((-1, 1), freq, duration, delta))
            expected = (-F(35, 18), F(5, 6)) if freq == u0 else (-2, 2)
            require(projected == expected, "B2-63 annular reference error")
    print("PASS  B2-63 trace, mixed term and square costs")
    # B2-64b (1), rows one and two. Powers of (nu, m).
    travel = (u0[0]-1, u0[1]+1)
    bend = (travel[0]-1, travel[1]+1)
    aspect = (2*u0[0]-4, 2*u0[1]+1)
    error = (3-u0[0]-2, -u0[1]+F(5, 2))
    require(bend == (-F(1, 9), F(7, 3))
            and aspect == (-F(2, 9), F(5, 3))
            and error == (-F(8, 9), F(13, 6)),
            "B2-64b integrated derivatives and scaled model error")
    print("PASS  B2-64b integrated metric criterion on the first two rows")
    # B2-64c (R5) and the shorter central interval, powers of (nu, m, h).
    wave, pulse, length = (3, 0, 0), (2, 1, 1), (-1, 1, 0)
    core = tuple(k-u for k, u in zip((0, 4, 0), pulse))
    window = tuple(l-2*u-k for l, u, k in zip(wave, pulse, (0, 2, 0)))
    require(core[0] < window[0] and window[0] == length[0]
            and window[1] < length[1], "B2-64c nested windows")
    require(tuple(d-l-2*r for d, l, r in zip(length, wave, core)) == (0, -5, 2)
            and tuple(l+2*r+d-2*t for l, r, d, t in
                      zip(wave, core, length, window)) == (0, 15, 2),
            "B2-64c radial cutoff error and localized logarithm")
    require(tuple(u+t+2*a for u, t, a in
                  zip(pulse, window, amplitude)) == (0, -2, -1),
            "B2-64c central metric budget")
    print("PASS  B2-64c localized observation and metric powers")


def m0_directional_average():
    # D-67 (5)-(14). Powers of nu precede powers of m.
    ell, window, strip, lam = F(9, 4), -F(31, 16), F(63, 32), F(3)
    travel = ell+window
    speed = (travel-1)/2
    require(travel == F(5, 16) and speed == -F(11, 32)
            and travel+speed == strip-2 == -F(1, 32)
            and travel-ell/6 == -F(1, 16), "D-67 flow error and retained strip")
    require(2*ell+travel-1-2*lam == -F(35, 16)
            and (window+1)/2 == -F(15, 32), "D-67 added trace bulk and endpoint weights")
    # Logarithmic powers in the growing beat example, D-67 (16).
    high, output = -2+F(7, 16), -2+F(1, 16)
    amp = 1+output-high
    error = 1+output+amp
    require(2+output == F(1, 16) and amp == F(5, 8)
            and error == -F(5, 16) and error+amp == F(5, 16),
            "D-67 two derivative budgets on the narrower tube")
    require(amp-F(1, 2) == F(1, 8) and F(1, 2)+error+amp == F(13, 16)
            and high+F(1, 3) == -F(59, 48),
            "D-67 absolute loss, signed cost and crossing weight")
    print("PASS  D-67 directional average, growing output and crossing powers")
    # D-68b, powers of nu. The term X/mu is smaller than kappa^2.
    mu, outer = F(2), F(2)
    require(outer+window-ell/6 == -F(5, 16)
            and max(-7*mu/6, -1-mu, window-1) < -2
            and -7*mu/6+outer-1 < -1-F(1, 100),
            "D-68b averaged force error and corrected moment")
    require(output+2+output-high == -F(5, 16),
            "D-68b derivative contribution to Gamma squared")
    print("PASS  D-68b moment and derivative costs")


def m0_stationary_tail():
    # D-63 (10) and (12). Compare powers of nu before fixed powers of m.
    mu, out, ell, k = F(2), F(2), F(9, 4), F(19, 8)
    f = max(ell, 1)-1
    require(ell-1 < mu and ell < 2*mu-1 and ell-mu/6-out == -F(1, 12),
            "D-63 spatial transport and outer wedge")
    require(max(f-F(7, 2), k+f-6, 2*k-1-6, 2*mu-6) == -F(2),
            "D-63 two faces and integrated second derivatives")
    for gamma in (F(1, 16), F(1, 4), F(15, 32)):
        require(1-gamma-F(1, 2) > 0, "D-63 (14) stationary example")
    # B2-60 (1), (4), (7), (11) in powers of nu, m and sigma_*.
    trace = (-F(7, 2), F(-6), F(-3))
    split = (F(2), F(4), F(2))
    duration = (F(-1), F(1), F(0))
    beta = tuple((d-l)/2 for d, l in zip(duration, split))
    low = tuple(t+l+c for t, l, c in zip(trace, split, (0, F(1, 2), 0)))
    require(beta == low == (-F(3, 2), -F(3, 2), -1), "B2-60 balanced split")
    mixed = tuple(a+d+d/2+b for a, d, b in zip((3, 0, 0), duration, beta))
    require(mixed == (0, 0, -1) and 3+2*beta[0] == 0 and 3-1-F(7, 3) == -F(1, 3),
            "B2-60 mixed forcing, square and argument change")
    require(tuple(-3*t/5 for t in trace) == (F(21, 10), F(18, 5), F(9, 5)),
            "B2-60 sufficient global input frequency")
    volume = tuple(2*(t-u)/3-d for t, u, d in zip(trace, (-F(10, 3), 0, 0), duration))
    require(volume == (F(8, 9), -5, -2), "B2-60 support volume at nu squared")
    split_power = 2*(F(10, 3)-F(1, 2))/3
    require(split_power == F(17, 9) and 3-1-split_power == F(1, 9),
            "B2-60 loss from the two scalar bounds at larger input")
    print("PASS  D-63 stationary powers and B2-60 local trace thresholds")


def m0_signed_cut():
    # D-59 (7) and (8) use powers of nu, ignoring fixed powers of m.
    smooth = F(7, 4)
    error = -smooth/6
    for mu in (F(2), F(9, 4)):
        mixed = max(1-mu, smooth-mu, error, -1, 2*mu-5)
        skew = max(error, -1, smooth-2, mu-3, mu-2+error, 2*mu-5)
        require(mixed <= -F(1, 4) and skew <= -F(1, 24),
                "D-59 mixed and exterior terms with separated modes")
    for s, t in ((F(2, 5), -F(4, 5)), (F(1), F(-1))):
        require((1-s)**2+t*t == 1 and (s-t)/2 == (F(3, 5) if s != 1 else 1),
                "D-59 and D-60 signed determinant at the center")
    for m in (3, 8, 33):
        lam, nu = 2**(3*m), 2**m
        for scale in (F(nu**2, m*m), F(nu**2, 2*m*m)):
            require(F(1, 8*m**6) <= scale**3/lam**2 <= F(1, m**6),
                    "B2-57 squared integrated transport error")
    print("PASS  D-59 signed powers, stationary test and B2-57 transport scale")


def l31_completion():
    manuscript_tex("completion", "L31",
                   {"eq:lim-chart", "eq:lim-flux", "eq:lim-blocks", "eq:lim-orders",
                    "eq:lim-small", "lem:lim-flow", "eq:lim-regularity", "eq:lim-mass",
                    "eq:lim-topology", "eq:lim-height", "eq:lim-time", "eq:lim-count",
                    "eq:lim-weight", "eq:lim-block", "eq:lim-tail", "eq:lim-low",
                    "eq:lim-primitive", "lem:lim-compare", "eq:lim-comparison",
                    "eq:lim-balls", "eq:lim-neg", "lem:lim-short", "eq:lim-rate",
                    "eq:lim-top", "eq:lim-pulse", "eq:lim-lower", "eq:lim-array",
                    "sec:lim-next"}, date="2026-12-26")
    for a in (F(5, 3), F(17, 10), F(7, 4), F(9, 5), F(11, 6), F(15, 8), F(2)):
        r = min(a, F(7, 4))
        gap, theta, beta = r-F(5, 3), 2*r-3, 2*a-3
        require(F(1, 3)-theta == -2*gap and F(1, 4)-2*gap >= F(1, 12)
                and (1-theta)/3 == F(1, 3)-theta+2*theta/3 > 0,
                "L31 interval normalization and weighted envelope")
        require(1+2*(F(3, 2)-a)-1 == -beta and (beta == 1) == (a == 2),
                "L31 exact pulse on one wavelength")
        require(((1-theta)/3 < 2*(a-r)) == (a > F(11, 6)) and
                (theta*(1-theta) <= 2*(a-r)) == (a >= F(15, 8)),
                "L31 two whole-half thresholds")
    print("PASS  L31 normalized tails and short-interval powers")


def m0_selected_cut():
    # B1-08 (R1) charges a rounding unit per full group, with no lower
    # bound on the mass of its last fragment.
    for g, count, burst in product((2, 5, 11), (0, 1, 7, 35, 81), (0, 1, 27)):
        # Charge in sevenths of the fragment threshold.
        spans = [g + (burst if k == 0 else 0) for k in range(count//g)]
        fragments = sum((value+6)//7 for value in spans)
        require(fragments <= count//g + F(sum(spans), 7), "B1-07 rounding per full group")
    # B2-54, powers of R with m and Gamma kept logarithmic.
    eps, width, length = F(1, 100), F(1, 16), 1-F(1, 100)
    cap = -1+eps
    require(F(1, 3)-1+F(5, 8) == -F(1, 24) and 2*eps < width,
            "B2-54 graph threshold and outside tube loss")
    require(1+length+2*cap == eps and (length+1)/2+cap+1-2+length == -eps/2,
            "B2-54 cap logarithm and delay freezing")
    gamma = F(1, 2)
    require((1-gamma)**2+2*gamma*(1-gamma) == 1-gamma**2 == F(3, 4),
            "D1 mean of the two signed terms at the transition")
    print("PASS  M0.B1 rounding and M0.B2 projected test powers")


def m0_input_cutoff():
    # D-55 (4) with R=nu^-2 m^-7, u0=m^4/nu and P=2m.
    scale = F(9, 4)
    middle = lambda freq: -F(3, 2)-freq/2-freq/6+2
    require(middle(scale) == -1 and middle(F(2)) == -F(5, 6)
            and -1-scale/2+5*scale/6-6*(scale-2) == -F(7, 4),
            "D-55 powers of nu, including failed test at two")
    require(1+4-7 == 1+F(14-20, 2) == -2 and
            F(1, 2)-10-F(14, 6)+1+7+1 == -F(17, 6),
            "D-55 logarithmic costs including growing transverse exponent")
    for j in range(1, 1000):
        m = 1+j
        require(F(j, 3*m) <= 1, "D-55 transverse factor after rescaling")
    print("PASS  M0.D-55 cutoff and logarithmic powers")


def l30_balls():
    manuscript_tex("balls", "L30",
                   {"eq:ball-norm", "eq:ball-target", "lem:ball-cone", "eq:ball-metric",
                    "eq:ball-difference", "eq:ball-div", "eq:ball-face", "eq:ball-moving",
                    "eq:ball-speed", "eq:ball-side", "lem:ball-ext", "eq:ball-ext",
                    "eq:ball-mean", "eq:ball-collar", "eq:ball-room", "lem:ball-uniform",
                    "eq:ball-segment", "eq:ball-mesh", "eq:ball-step", "sec:ball-next"},
                   date="2026-12-26")
    # The tested expression is n^2 times the difference of squares in (2).
    for a, b, c, eps in product((0, F(2, 3), 1, -1), (-2, 0, 1), (0, 1), (-1, 1)):
        det_g = 1+b*b+c*c
        q = det_g-a*a
        if q <= 0:
            continue
        shift = F(a*b, det_g)
        n2, grad2 = F(q, det_g), 1-F(b*b, det_g)
        side = (1-eps*shift)**2-n2*grad2
        require(1-eps*shift > 0 and side == F((a-eps*b)**2, det_g) and
                (side == 0) == (a == eps*b), "L30 shift, speed and null side")
    for degree in range(1, 41):
        price = 1+F(degree+1, degree)
        require(price <= 3 and (price == 3) == (degree == 1),
                "L30 sharp squared cost of harmonic continuation")
    for gamma in (F(2, 3), F(7, 10), F(3, 4)):
        require(gamma+(F(1, 2)-gamma)-F(1, 2) == 0 and gamma < 1 and
                (1-(2*gamma-1))/3 > 0, "L30 pulses and L31 proposed tail power")
    print("PASS  L30 physical face, extension and pulse powers")


def m0_prefix_tail():
    beta, iota = F(3, 5), F(1, 128)
    require(beta-F(1, 2)-F(15, 128)+iota == -F(3, 320) and
            F(3, 32)+beta-1+3*iota == -F(181, 640) and
            beta-2+1+F(15, 32) == F(11, 160), "B2-53 time, projection and aligned input")
    require(F(49, 20)-1-F(5, 2) == -F(21, 20) and
            2*F(2, 3)-F(5, 2) == -F(7, 6), "D-49 two bounds for the jumps")
    # D-50 outer gaps. Compare m and p_m powers in nu sqrt(m) X^2 / D.
    for m, p in ((1, 0), (0, 1)):
        outer, inner = F(3, 2)*m+2*p, F(1, 2)*m-2*p
        require(F(5, 2)*m-outer == m-2*p and F(5, 2)*m-inner == 2*m+2*p,
                "D-50 outer and inner majorants")
    require(F(5, 2)/6-F(1, 2) == -F(1, 12), "D-51b beam slope power")
    # D-49b (12) and D-51f (3), with p=256. All values are powers of nu.
    upper, lower, radius = F(49, 20), F(12, 5), -F(41, 20)
    middle = -F(3, 2)-upper/2-lower/6-radius+(3+radius)/128
    tail = -1-upper/2+5*lower/6-6*(lower+radius)
    require(middle == -F(2733, 2560) and max(middle, tail, -1+(lower-upper)/2,
            -1-F(1, 80), upper-F(7, 2)) < -1-F(1, 200), "D-49b high input powers")
    gap = -F(11, 20)
    require(3+gap == upper and 1+upper/3-3-gap == -F(19, 30) and
            -(3+3*gap)/2 == -F(27, 40), "D-51f bulk, faces and exceptional events")
    print("PASS  B2-53, D-49 through D-51f powers")


def l29_comparison():
    manuscript_tex("comparison", "L29",
                   {"eq:cmp-chart", "eq:cmp-flux", "eq:cmp-small", "lem:cmp-energy",
                    "eq:cmp-pre", "eq:cmp-source", "eq:cmp-remainder", "eq:cmp-mesh",
                    "lem:cmp-dual", "eq:cmp-momentum", "eq:cmp-weight", "eq:cmp-pair",
                    "eq:cmp-dualstep", "lem:cmp-orders", "eq:cmp-high", "eq:cmp-low",
                    "eq:cmp-tail", "eq:cmp-uniform", "eq:cmp-concentration", "sec:cmp-next"},
                   date="2026-12-25")
    require(F(1, 3)+F(1, 2) == F(5, 6) and F(1, 3)+F(1, 6) == F(1, 2),
            "L29 divergence pairing and momentum multiplier")
    for a in (-1, F(-9, 10), 0, F(5, 3), F(7, 4), 2, F(29, 5)):
        k = max(1, int(a)+1)
        for j, l in product(range(13), repeat=2):
            power = 2*a*(j-l)+2*(j-l if j < l else k*(l-j))
            require(power == -2*(k-a)*max(0, j-l)-2*(1+a)*max(0, l-j),
                    "L29 squared input and output powers")
            require((power == 0) == (j == l or (a == -1 and j < l)) and power <= 0
                    and 1+j <= (1+l)*(1+abs(j-l)), "L29 summability edge and restart")
    for gamma in (F(2, 3), F(7, 10), F(3, 4)):
        amplitude = F(1, 2)-gamma
        require(amplitude+1+gamma-F(3, 2) == 0 and
                (2*amplitude-F(3, 2))-(2*amplitude-3) == F(3, 2),
                "L29 concentrated tilt")
        rho = (3+gamma)/2
        b = (2-rho)/4
        require(1+gamma < rho < 2 and 2-rho-2*b > 0, "L29 coherent tilt step")
    print("PASS  L29 finite increments, tilt scalings and real orders through zero")


def m0_asymmetric():
    # Log scale exponents in nu, m and p_m.  D-44 uses the base radius beta0,
    # D-46 uses the wider m^2/nu after the exact cap estimate of D-45.
    for nu, m, p in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
        lam, r = 3*nu, m-nu
        packet = -(lam+r)*F(1, 2)
        beta0, wide = m*F(1, 2)-nu-2*p, 2*m-nu
        kappa = -(lam+packet)*F(1, 2)
        require(lam+r+packet+beta0 == m-2*p and kappa == m*F(1, 4)-nu,
                "D-44 near volume and first moment")
        require(lam+r+packet+r-(lam+3*beta0)*F(1, 2) == F(3, 4)*m+3*p and
                lam+r+packet-(lam+(m*F(1, 2)-nu))*F(1, 2)+m*F(1, 2)+2*p ==
                F(3, 4)*m+2*p, "D-44 two face errors")
        require(lam+r+2*wide == 5*m and lam+r+2*packet == 0,
                "D-45 observation apertures")
        require(m+r-wide == 0 and m+kappa-wide == -F(3, 4)*m and
                (m+p+m-5*p)*F(1, 2) == m-2*p, "D-46 far terms and cube count")
        # D-47e.  The bulk reaches the target. Both original time faces remain.
        K = F(5, 2)*nu-2*p
        scale = lam+r+packet-beta0+r
        require(scale+2*(K-lam) == m-2*p and
                scale+(K-r)*F(1, 2)-lam == -nu*F(1, 4)+m*F(1, 2)+p,
                "D-47e spacetime smoothing and oriented faces")
    print("PASS  D-44 face powers, D-45 apertures, D-46 chord sums and D-47e scalar cutoff")


def l28_jacobi():
    manuscript_tex("jacobi", "L28",
                   {"eq:jac-sizes", "eq:jac-prop", "lem:jac-product", "eq:jac-block",
                    "eq:jac-kernel", "lem:jac-vertical", "eq:jac-vertical",
                    "eq:jac-convert", "lem:jac-energy", "eq:jac-forced",
                    "eq:jac-absorb", "eq:jac-increment", "eq:jac-sharp", "sec:jac-next"},
                   date="2026-12-25")
    for indices in product(range(9), repeat=3):
        order = sorted(range(3), key=indices.__getitem__)
        a = [F(2, 7), F(2, 7), F(3, 7)]
        a[order[0]] += F(1, 28)
        a[order[2]] -= F(1, 28)
        require(sum(a) == 1 and sum(F(1, 2)-x for x in a) == F(1, 2) and
                min(a) >= F(1, 4) and F(1, 3) < a[2] < F(1, 2), "L28 ball and Holder")
        for gamma in (F(2, 3), F(7, 10), F(3, 4)):
            gain = gamma-F(2, 3)
            require(0 <= gain <= min(a[:2])*F(2, 3) and
                    sum(a)/3+2*gain == 2*gamma-1, "L28 time gain")
            powers = [7*x/3-y for x, y in zip(a, (gamma-gain, gamma-gain, 1))]
            require(sum(x*y for x, y in zip(indices, powers)) ==
                    F(min(indices)-max(indices), 12), "L28 three-input kernel")
    # (Theta_00, Theta_11, Theta_01)=(1,1,1/2) in the small amplitude limit.
    require(2-2*F(1, 2)**2 == F(3, 2) and
            2+F(1, 2)-F(3, 2)-1 == 2+F(1, 2)+F(3, 2)-3-1 == 0,
            "L28 signed square and rescaled integrals")
    print("PASS  L28 mixed exponents, input orders and translation test")


def m0_matched_sectors():
    # Growth of the localized averaging errors in powers of nu, D-40 (7).
    R, L = F(1, 80), F(1, 5)
    require(max(7*R+(L-1)/6, 7*R-L, 7*R-F(1, 2), -R) <= -R and
            R > F(1, 100), "D-40 localized observation and Gram comparison")
    require(F(13, 6)*F(12, 13) == 2 and F(13, 6)*F(6, 13) == 1,
            "D-40 short-time threshold")
    # Exponents of nu, m and p=log(2+m). Here r is the smallest guaranteed
    # adaptive radius and P and A are the angular thresholds of D-41c.
    for lam, d, x, radius, M, m, p in [
        (3, -1, -1, -1, 2, 0, 0),
        (0, 1, 1, -2, -2, 1, 0),
        (0, 0, 0, -4, 0, 0, 1)
    ]:
        gap = M-lam
        require(lam+gap+d+x == 0, "D-40 disjoint shell budgets")
        require(lam+radius+2*x == -4*p, "D-41b central window")
        area = m-lam-radius-2*p
        angle = gap+F(1, 2)*m-p
        require(area-2*angle == 6*m+4*p and
                area+p+lam+radius == m-p, "D-41c product levels")
    print("PASS  D-40 observation tails, D-41b central time and D-41c angular thresholds")


def m0_distance():
    # The zeroth and half moments of the projected frozen source on a 3D annulus.
    for order in range(2, 7):
        require(3-F(3, 2)-F(1, 2) == 1 and
                F(3, 2)*2-order == 2+(1-order), "D-41 source and output tails")
    require(28-12 > 14 and F(1, 7)-F(29, 224) == F(3, 224) and
            F(1, 2)-F(29, 64) == F(3, 64), "D-41 joint displacement mask")
    print("PASS  D-41 frozen input, distant tails and two displacement powers")


def l27_construction():
    manuscript_tex("construction", "L27",
                   {"eq:sm-data", "eq:sm-local", "eq:sm-symmetric", "eq:sm-kernel",
                    "lem:sm-flow", "eq:sm-energy", "eq:sm-identity", "eq:sm-res",
                    "lem:sm-rates", "eq:sm-low", "eq:sm-rate", "lem:sm-exact",
                    "eq:sm-sharp", "eq:sm-fail", "lem:sm-common", "eq:sm-common"},
                   date="2026-12-25")
    for k in range(2, 32):
        for j in range(1, k+1):
            theta = F(j-1, k-1)
            other = F(k-j, k-1)
            require(theta+other == 1 and min(theta, other) >= 0, "L27 commutator")
    # Dilate the transition example w(Rx) with amplitude R^b.
    for gamma in (F(2, 3), F(7, 10), F(3, 4)):
        for b in (F(-3, 2), F(1, 2)-gamma):
            for a in (F(1, 3), F(1), 1+gamma, F(3), F(9, 2)):
                k = -(-a.numerator//a.denominator)
                trace = b+a-F(3, 2)
                require(-k+(k-a)+trace == b-F(3, 2), "L27 real cutoff rate")
                if a >= 1:
                    require(1-a+trace == b-F(1, 2), "L27 mixed residual")
            require(b+F(3, 2) >= 0 and b+gamma-F(1, 2) <= 0, "L27 restart scales")
    print("PASS  L27 interpolation, real cutoff rates and restart powers")


def m0_oriented_cut():
    # For Hdt = -T/n the two spatial moment fluxes have opposite signs.
    for lapse, shift, sign in product((F(2, 3), F(1), F(5, 4)),
                                      (F(-1, 4), F(0), F(1, 3)), (-1, 1)):
        # One spatial unit covector, inverse slice metric one, both time roots.
        tau = shift-sign*lapse
        h0 = (-tau+shift)/lapse**2
        h1 = tau*shift/lapse**2+1-shift**2/lapse**2
        normal = (tau-shift)/lapse
        require(h0 == -normal/lapse and h1/h0 == sign*lapse-shift == -lapse*h1/normal,
                "D-37 physical velocity and shift")
    for r, r2, k, k2 in product((F(3, 4), F(5, 4)), (F(1), F(7, 8)),
                                 (F(-1), F(2, 3)), (F(0), F(1, 3))):
        x, y, t, u = F(1, 2), F(-1, 4), F(1, 3), F(-2, 5)
        moment = (x*r+t*k)-(y*r2+u*k2)
        require((moment-y*(r-r2)-u*(k-k2))/r == x-y+(t-u)*k/r,
                "D-37 elimination of the two unweighted stresses")
    power = F(1, 7)
    require((1-power)/6 == power and 28-12 > 14 and
            power-F(29, 224) == F(3, 224), "D-37 moment and joint mask exponents")
    require(F(5, 6) > 0 and F(1, 6) > 0 and F(1, 3)/2 == F(1, 6),
            "D-38 radial sum and low returns")
    print("PASS  D-37 moment, physical velocity, direction sum and D-38 radial powers")


def l26_higher():
    manuscript_tex("higher", "L26",
                   {"lem:hi-commute", "eq:hi-slot", "lem:hi-compare", "eq:hi-descent",
                    "lem:hi-current", "eq:hi-slice", "lem:hi-project", "eq:hi-error",
                    "lem:hi-sum", "eq:hi-geometric", "eq:hi-failure", "eq:hi-sharp"},
                   date="2026-12-25")
    for m in range(2, 32):
        a = 1-F(3, 2*m)
        for r in range(1, m):
            d = 3*(F(1, 3 if r == 1 else 2)-F(r, 2*m))
            rho = 1+F(r, 2*m)-F(r+1, 2*m)
            require(0 < d/(d+a) < 1 and 3*rho-2 == a > 0, "L26 ray descent")
    # Time reciprocals, spatial Holder and the ordered dyadic sums.
    for ts, gaps in (((F(1, 3),)*3, (F(1, 9), F(1, 9))),
                     ((F(11, 28), F(8, 28), F(9, 28)), (0, F(1, 12)))):
        require(sum(ts) == 1 and sum(F(1, 2)-t for t in ts) == F(1, 2),
                "L26 triple Holder")
        powers = [7*t/3-(1 if i == 0 else F(2, 3)) for i, t in enumerate(ts)]
        require(sum(powers) == 0 and tuple(powers[1:]) == gaps and
                min(ts[1:])*2/3 >= F(1, 12), "L26 ordered frequency powers")
        for x, y in product(range(7), repeat=2):
            require(gaps[0]*x+gaps[1]*(x+y) >= F(x+y, 12), "L26 double sum")
    require(30-18-28-6 == -22, "L26 order-four divergence")
    print("PASS  L26 ray exponents, both spacetime sums and order-four coefficient")


def m0_joint_energy():
    # A rational parametrization of the rotation in the plane time-time kernel.
    def rotation(x):
        return (1-x*x)/(1+x*x), 2*x/(1+x*x)

    for r, x, y in product((F(3, 4), F(1), F(5, 4)), (F(2, 3), F(1)), (F(-1), F(1, 5))):
        c, s = rotation(x)
        b, u = rotation(y)
        for cov in (F(1), 1/r**2):
            w = cov*r*r
            direct = c*b+w*s*u
            require(2*direct == (1+w)*(c*b+s*u)+(1-w)*(c*b-s*u),
                    "D-32 direct and reflected time phases")
            require((w == 1) == (r == 1 or cov != 1), "D-32 gradient covariance")
    # Balanced partitions by count with both orientations and uneven last children.
    for n in range(1, 66):
        ranges, depth, seen = [(0, n)], 0, set()
        while any(b-a > 1 for a, b in ranges):
            children = []
            for a, b in ranges:
                if b-a < 2:
                    continue
                k = (a+b)//2
                children.extend([(a, k), (k, b)])
                for i, l in product(range(a, k), range(k, b)):
                    require((i, l) not in seen, "D-32 disjoint pairs")
                    seen.update(((i, l), (l, i)))
            depth += 1
            ranges = children
        require(len(seen) == n*(n-1) and depth == (n-1).bit_length(),
                "D-32 joint kernel tree")
    beta, iota = F(7, 12), F(1, 128)
    require(2*beta-F(3, 2)+7*iota < -F(1, 11) and
            (1-beta-6*iota)/4 == F(71, 768) > F(1, 11), "B2-49b cubic and interpolation")
    require(beta-F(17, 32) == F(5, 96) and (5*beta-3+6*iota)/4 < 0 and
            (5*F(3, 5)-3+6*iota)/4 > 0, "B2-49b instantaneous and averaged powers")
    print("PASS  D-32 flat reflection, split depth and pairs, B2-49b scale tests")


def l25_counting():
    manuscript_tex("counting", "L25",
                   {"lem:cnt-number", "eq:cnt-opt", "eq:cnt-cross", "lem:cnt-sum",
                    "eq:cnt-times", "eq:cnt-positive", "eq:cnt-finite", "lem:cnt-trace",
                    "eq:cnt-prop", "eq:cnt-gap", "lem:cnt-chain", "eq:cnt-shift",
                    "eq:cnt-chain", "eq:cnt-sparse", "eq:cnt-numeric-test"},
                   date="2026-12-25")
    # Open lower boundary at 1/16 matters when the ratio jumps by 16.
    for start in (F(1, 16), F(1, 4), F(1), F(15, 16), F(4), F(64)):
        hits = [j for j in range(10) if F(1, 16) < start/4**j <= 1]
        require(len(hits) <= 2, "L25 crossing multiplicity")
    for sig in (F(1, 2), F(4, 7), F(5, 8), F(16, 25)):
        beta = 1/(1+sig)
        alpha = 2*beta-1
        gamma = sig+alpha/2
        r = 2/(1-beta)
        require(gamma <= F(3, 4) and 1-beta >= alpha and
                beta+2/r == 1 and 2*(1-beta) == 2*sig*beta, "L25 count weights")
        loss = 1/(1-beta)
        require(loss/r == F(1, 2) and loss/(r-2) == 1/(2*beta), "L25 gap thresholds")
        require(1+beta-8*(1-beta)*(1-alpha) <= 0 and (1-beta)*r == 2,
                "L25 short lengths and trace powers")
        require(F(1, 4)-2*(F(3, 4)-gamma) >= F(1, 12), "L25 squared weights")
    require(F(11, 240)-F(1, 64) > 0, "B1 off-strip tail")
    # Invert F ~ h^(2/3) R^3 a^4 at fixed F. Check on exact cubes.
    for radius, a, t in ((9, F(1, 8), F(1, 2)), (39, F(1, 3), F(1, 7))):
        h, ratio = t**3, t**2*radius**3*a**4
        require(ratio**3 == h**2*a**12*radius**9, "B1 length powers")
    print("PASS  L25 crossing, gap and trace powers, B1 predecessor scales")


def m0_mixed_work():
    # Both roots at one common face. Test the two pure rows and a single sign.
    for beta in (F(1, 2), F(1), F(3, 2)):
        for pos, neg in ((F(1, 2), F(1, 2)), (1/(2*beta), -1/(2*beta)), (F(1), F(0))):
            height, velocity = pos+neg, beta*(pos-neg)
            norm = height**2+velocity**2
            diff_energy = ((2*beta*height)**2+(2*velocity)**2)/2
            ratio = diff_energy/norm
            require(ratio <= 2*max(1, beta**2), "D-28 sharp upper constant")
            target = 2*beta**2 if not velocity else (F(2) if not height else 4*beta**2/(1+beta**2))
            require(ratio == target, "D-28 phase change at the terminal face")
    # D-29 short restrictions. Fresh length and forcing counts times m/nu.
    for nu, m in ((64, 19), (1024, 31)):
        lam, cutoff = nu**3, nu**2*m
        require(cutoff <= lam and F(cutoff**2, lam)*F(m, nu) == m**3
                and F(lam, cutoff)*F(m, nu) == 1, "D-29 short count")
        require(F(m, nu)**2*m**3 == F(m**5, nu**2), "D-29 length crossover")
    print("PASS  D2 mixed work ratios and D3 short restriction count")


def m0_signed_work():
    # Exact algebra of the two stress decompositions in D-24 and D-25.
    for d, r, a, b, screen in product((F(3, 4), F(1), F(5, 4)), repeat=5):
        twice = d*(a*a+b*b+screen) + 2*r*a*b
        null = (d+r)*(a+b)**2 + (d-r)*(a-b)**2 + 2*d*screen
        require(2*twice == null and d*twice == (d*a+r*b)**2+d*d*screen+(d*d-r*r)*b*b,
                "D2 stress formulas with either sign of the deficit")
    # Radius R=sqrt(M), Gamma=lambda/R^3. Track both powers without rounding.
    for R, gamma in ((F(32), F(3)), (F(4096), F(59))):
        M, lam, a, length = R**2, gamma*R**3, 1/R, 1/R
        require(lam*length*a*a == gamma and lam*a*a/M == gamma/R,
                "D-24 piece versus one period")
        require(R*gamma/(lam/M) == 1, "D-24 transverse Laplacian")
    # Powers in nu, ignoring fixed logarithms, for terms multiplied by V.
    M, lam = F(2), F(3)
    L = (M+lam)/2
    require((-M/6, M-lam, L-lam, (M-L)/2) ==
            (-F(1, 3), -1, -F(1, 2), -F(1, 4)), "D-25 intermediate cutoff")
    require(24-11 > 3, "D-25 translated amplitude kernel integrability")
    print("PASS  D2 signed flux, resonant piece costs and work margins")


def m0_full_width():
    # D3 record (nu exponent, m exponent) on the grid at lambda=nu^3.
    for i, expected in enumerate(((-F(1, 3), F(10, 3)), (-F(2, 3), F(11, 3))), 1):
        actual = []
        for lam, coarse, mass in ((3, 2, -1), (0, -2, 1)):
            v = lam-coarse+mass
            actual.append(v-i*F(coarse, 6))
        require(tuple(actual) == expected, "M0.D grid lower error terms")
    # Full width in z variables. Velocity, volume and relative errors
    # are powers of nu with logarithms suppressed.
    iota, cost = F(1, 128), -F(15, 32)
    require(-2-2*F(3, 2) == -5, "M0.D full-width physical L2")
    require(iota+cost/4 < -F(1, 16), "M0.D two shifted derivatives")
    require(iota+cost/32 < 0, "M0.D vertical interpolation through order 31")
    require(-F(1, 2)+5*iota < -F(1, 16), "M0.D full-width remainder")
    # Weighted divergence of Z_alpha for a closed increment r.
    u = [0, F(3, 5), -F(1, 3), F(1, 8)]
    for i, k in product(range(4), repeat=2):
        dr = [[int((x, y) in ((i, k), (k, i))) for y in range(4)] for x in range(4)]
        dj = [sum(u[mu]*dr[a][mu] for mu in range(4)) for a in range(4)]
        for a in range(4):
            div = sum((a == mu)*dj[mu] - u[mu]*dr[mu][a] for mu in range(4))
            require(div == 0, "M0.D weighted shear divergence")
    for loss in (F(1, 128), F(1, 256), F(1, 1024)):
        beta = F(1, 2) - 6*loss
        require(beta - F(1, 2)+5*loss < 0 and beta-1+3*loss < 0,
                "M0.D terminal margins for many inputs")
        require(beta - F(17, 32)+2*loss < 0 and 2*beta-1 < 0,
                "M0.D matched operator and squared observation margins")
    # Fresnel spreading in two variables, s=tau/nu.
    for n in (1, 4, 8, 12):
        area = sum(F(1, 1+k) for k in range(1, 2**n))
        require(F(n, 2) <= area <= n, "M0.B2 logarithmic integral")
    print("PASS  M0.D grid powers and M0.B2 full-width packet costs")


def m0_transverse_energy():
    # The frozen inverse is anisotropic. Use a normal orthogonal
    # to G omega, which need not be orthogonal to omega itself.
    w = [F(3, 5), F(4, 5), F(0)]
    metric = [F(1), F(5, 4), F(9, 10)]
    normal = [metric[1]*w[1], -metric[0]*w[0], 0]

    def transverse(v):
        return sum(x*g*y for x, g, y in zip(normal, metric, v))

    require(transverse(w) == 0 and sum(x*y for x, y in zip(normal, w)) != 0,
            "D1 common transverse normal")
    for v in product((-1, 0, 3), repeat=3):
        curl = [sum(w[i]*(w[i]*v[j]-w[j]*v[i]) for i in range(3))
                for j in range(3)]
        require(transverse(v) == transverse(curl), "D1 curl error in side flux")
    for eta in (F(1, 64), F(1, 128), F(1, 512)):
        for alpha in (0, F(1, 4), F(1, 2)-4*eta):
            t = 1+eta
            loc = -2+alpha+eta
            h = loc-F(1, 2)
            p = F(3, 2)+t+loc
            require(t+2*loc < h < -2 and p+t-2 < 0 and h+2+2*eta < 0,
                    "D-16 pair and remainder margins")
            require(1+loc+F(15, 32) < 0 and 2+t+h < 1, "D-16 phase comparison")
        for sigma in (F(1), F(2, 3), F(1, 3)):
            for beta in (0, sigma/4-5*eta):
                margin = sigma/4-beta-4*eta
                L = -2+eta+beta
                H = -2-2*eta-margin
                P = F(1, 2)+2*eta
                require(0 < margin and sigma/2-sigma == -sigma/2,
                        "B2-45 transverse Plancherel balance")
                require(max(L-sigma/4, t+2*L, P+t+2*L) < H and
                        H+2+2*eta < 0 and 1+L+F(15, 32) < 0,
                        "B2-45 sum over pieces, vertical and signed errors")
            # Combined proof. D_Sigma <= nu^(-3*eta-eps) and every
            # s_i is at least nu^(-1/2). The two sums have different powers.
            for beta in (0, sigma/2-4*eta):
                eps = sigma/2-beta-3*eta
                Dsum = beta-sigma/2
                global_energy = -2+eta
                unweighted = global_energy+Dsum+F(1, 2)
                hom = global_energy+Dsum
                P = F(3, 2)+t+global_energy
                require(eps > 0 and Dsum == -3*eta-eps,
                        "D-17 cap summation margin")
                require(t+2*unweighted-hom == -eta-eps and P+t-2 < 0,
                        "D-17 pair and cubic bootstraps")
                require(2+2*eta+hom == -eps and 2+t+hom < 1 and
                        1+unweighted+F(15, 32) == -F(1, 32)-2*eta-eps,
                        "D-17 vertical, height and signed transfer")
        require(-2 > -2-2*eta and 2+2*eta+max(-3+3*eta, F(-5, 2)+5*eta) < 0,
                "D-17 initial obstruction and integrated remainder at full width")
    print("PASS  M0.D and B2 transverse flux, two energy sizes and absorption powers")


def m0_cap_products():
    # Nu powers apart from logarithms. Include the two D-13 shifts and
    # the output near zero without any divisor in the sum of carriers.
    for d, b in product(range(3), range(20)):
        if d+b == 0:
            continue
        require(max(0, d+b-2)-b <= 0, "D1 shifted coefficient")
        if d+b >= 18:
            require(21-(d+b)+1 <= 4, "D1 high order field term")
    for z, w in product((-1, F(-1, 2), 0, 1), repeat=2):
        x, y = F(4, 7)-z, F(-1, 3)-w
        require((F(4, 7)-F(1, 3)-(z+w))**2 == x*x+2*x*y+y*y,
                "D1 paired derivative at all carriers")
    for eta in (F(1, 64), F(1, 128), F(1, 1024)):
        for alpha in (0, F(1, 14)-2*eta, F(1, 14), F(1, 2)-4*eta):
            local = F(-5, 2)+alpha+eta
            t = 1+eta
            p = F(3, 2)+t+local
            require(local < -2 and p == alpha+2*eta >= 0,
                    "D1 new bootstrap and old absorption gap")
            require(p+t-2 < 0 and 2+2*eta+local < 0,
                    "D1 quadratic remainder and vertical linearization")
            require(2+t+local < 1 and 1+local+F(15, 32) < 0,
                    "D1 height and relative signed bound")
            require(local+F(3, 7)+2 == -F(1, 14)+alpha+eta,
                    "D1 original interpolation")
            require(4+2*local < 0 and 2+local < 0, "D1 output ratio and persistence")
    print("PASS  M0.D and M0.B2 paired carriers, field orders, absorption, height and output")


def m0_output_shears():
    eta = F(1, 64)
    for p, size in ((F(0), F(1, 3)), (F(1, 4), F(1, 2)), (F(1, 2), F(1, 16))):
        # Logarithmic factors are not included. The last pair uses
        # the two global shears instead of the local frozen shear.
        low = F(-7, 2)+F(3, 2)*p+size+eta
        high = -2+size+eta
        split = 1+(high-low)/30
        require(split == 1+(1-p)/20 > 1, "D1 interpolation frequency")
        for s in range(31):
            cost = low+s*(split-1)
            require(cost == high+(s-30)*(split-1), "D1 two derivative placements")
            if s == 2:
                limit = F(-13, 5) if p == F(1, 2) else -3+2*p
                require(cost < limit, "D1 curvature bootstrap")
            if s == 16:
                require(cost < -2, "D1 slope bootstrap")
        require(2+low < F(-15, 32) and F(-11, 4)+size+eta < -2,
                "D1 transport and localized subtraction")
    need = F(2, 3)+eta
    require((need-F(2, 5))*F(5, 3) > (F(7, 10)-need)*F(10, 7),
            "D1 incompatible interpolation powers at size 2/3")
    print("PASS  M0.D and M0.B2 spatial shears, carrier removal and interpolation")


def m0_variation():
    # Exponents in nu, leaving polynomial factors in m separate.
    for eta in (F(1, 64), F(1, 128), F(1, 512)):
        for alpha in (F(0), F(1, 2), F(2, 3), F(3, 4), 1-2*eta):
            local = F(-7, 2)+eta+alpha
            contraction = F(3, 2)+eta+1+local
            require(contraction == -1+2*eta+alpha <= 0, "D1 moving fields")
            # At equality require d_0 <= c m^{-5/2} nu^{1-2 eta}.
            if contraction == 0:
                require(F(1, 2)+1+1-F(5, 2) == 0, "D1 marginal coefficient")
            ratio = F(3, 28)
            require(2*ratio == F(3, 2)-12*ratio and
                    local+2*ratio < -2, "D1 normalized order 18")
            require(local+2 < F(-15, 32) and 2*eta+2+local < 0,
                    "D1 signed error and vertical approximation")
            if alpha == F(2, 3) and eta == F(1, 64):
                require(contraction == F(-29, 96) and
                        F(-11, 4)+eta+alpha+2 == F(-13, 192), "D1 enlarged data")
        # ν fine caps. Outside the enlarged angular neighborhood the
        # second shifted derivative pays two inverse powers of varpi.
        leak = -1+eta+F(1, 2)+2*F(1, 16)
        require(leak < 0 and max(eta-2, leak) < 0, "D1 vertical energy leakage")
    for width in (F(0), F(4, 9), F(1, 2)):
        actual = -5+F(3, 2)*width+F(3, 2)*(2-F(1, 2))
        require((actual == -2) == (width == F(1, 2)), "D1 free comparison limit")
        require((actual+32 == F(117, 4)) == (width == 0), "D1 ordinary width")
    print("PASS  M0.D moving fields, vertical energy, normalized and ordinary width tests")


def m0_output():
    # Output insertion. Track the exponent in base nu without powers of m.
    eta = F(1, 64)
    for i in range(34):
        require(i-65+33-i-2 == -34, "B2 output self-interaction")
    residual = max(-65+3, -64+3, -64-2)
    weighted = residual+1+eta
    require(weighted+32 == -28+eta and weighted+32 < -24, "B2 output graph")
    require(2*(-65+2) == -126 > 7-2*67, "B2 old separated estimate")
    for width in (F(-40), F(-5, 2)):
        norm = width*F(3, 2)+eta
        require(norm < F(-7, 2) and norm+F(3, 2)+2 < 0, "B2 weighted bootstrap")
    for size in (F(-60), F(-1), F(-1, 2)):
        # size = exponent of d_0, the normalized Fourier integral.
        local = -5+size+F(3, 2)+eta+F(3, 2)
        require(local == -2+size+eta and local < -2, "D1 local slope")
        require(2+local < F(-15, 32), "D1 perturbed phase")
        cost = max(-4+size+F(7, 4), -1+min(size, -30))
        remainder = cost+1+eta
        require(remainder == eta+max(size-F(5, 4), min(size, -30)), "D1 global slope")
        require((remainder < -2) == (size <= -1), "D1 unlocalized comparison")
        # Radius m M delta in z, separate the Gaussian from the exterior.
        interior = F(3, 2)*F(3, 2)-5+size
        exterior = max(-3+size, min(size, -30))
        require(interior == size-F(11, 4) and
                max(interior, exterior)+eta < -2, "D1 localized relative error")
    require(-1+F(19, 32)+eta < 0, "D1 exterior train")
    # Tilted Gaussian test. Interval and logarithmic factors are separate.
    peak = 32+F(3, 2)*(2-F(1, 2))-5
    require(peak == F(117, 4) and peak-F(1, 2) == F(115, 4),
            "D1 two carrier times")
    require(peak+F(3, 2)*F(-71, 2) == -24, "D1 necessary width power")
    for i in (1, 3):
        speed = -1 if i == 1 else F(-1, 2)
        require(8-5-1+speed == (1 if i == 1 else F(3, 2)), "D1 axial test")
    print("PASS  M0.B2 output derivative split and M0.D shrinking balls and global residual")
    print("PASS  M0.D exterior localization and two tilted speed tests")


def m0_geometric():
    # D1 powers in base nu. The factor on the squared trace precedes the root.
    length, width, log_lambda, log_M = -1, F(1, 16), 3, 2
    strip_gain = (width-log_M-length)/2
    require(strip_gain == F(-15, 32) and log_lambda+length-1+length == 0,
            "D1 strip and absolute powers")
    require(-2*strip_gain == F(15, 16) and (log_lambda+length)/2+2*length == -1,
            "D1 squared loss and grazing cap")
    area, jacobian, good, time, transverse = 2, 0, 2, -2, -1
    schur = area+jacobian+2*good+time+2*transverse
    require(schur == 2 and -F(1, 2)-strip_gain == -F(1, 32),
            "D1 leaf Schur and remainder")
    # S(T,Z) with Z=d T+s N in an orthonormal frame.
    vals = (F(-2, 3), F(0), F(1, 2))
    for d, s in ((F(1), F(1)), (F(5, 4), F(3, 4)), (F(1), F(9, 8))):
        for a, b, c, e in product(vals, repeat=4):
            twice = d*(a*a+b*b+c*c+e*e)+2*s*a*b
            require(d*twice == (d*a+s*b)**2+(d*d-s*s)*b*b+d*d*(c*c+e*e),
                    "D2 signed flux decomposition")
    # Null direction for the metric at v on a tilted plane with Q_p=1.
    tilt, v = F(3, 5), F(1, 10)
    t, x = F(113, 100), F(87, 100)

    def metric(tau, y):
        return -1+2*tilt*tau+tau*tau, tilt*(tau+y)+tau*y, 1+2*tilt*y+y*y

    g00, g01, g11 = metric(v, v)
    z0, z1 = g00*t+g01*x, g01*t+g11*x
    require(z0*t+z1*x == 0, "D2 frozen null direction")
    for a, b in product((F(-1, 16), F(0), F(1, 32)), repeat=2):
        g00, g01, g11 = metric(a, b)
        Q = g01*g01-g00*g11
        r = (a-v)*t+(b-v)*x
        c = (tilt+v)*(t+x)
        u, w = z0+c*(a-v), z1+c*(b-v)
        require(Q > 0 and -g11*u*u+2*g01*u*w-g00*w*w == -r*r,
                "D2 exact conormal defect")
        require(-g11*u+g01*w == Q*t-r*(-g11*(tilt+a)+g01*(tilt+b)) and
                g01*u-g00*w == Q*x-r*(g01*(tilt+a)-g00*(tilt+b)),
                "D2 corrected generator")
    # D3 test both dyadic roundings and the original output.
    for j in range(42, 451, 3):
        nu, m = 2**(j//3), 1+j
        lam = nu**3
        M = 1 << ((nu**2//m**2).bit_length()-1)
        auxiliary = 1 << ((lam-1)//m**3).bit_length()
        require(M*m*m <= nu**2 < 2*M*m*m and lam <= auxiliary*m**3 < 2*lam,
                "D3 dyadic roundings")
        d = F(m, nu)
        U, V = M*M*d/lam, lam*(3*d)/M
        require(U*m**3 <= 1 and V <= 6*m**3 and U*V <= 3,
                "D3 ray and forcing budgets")
        require(M <= auxiliary and M*M*d <= auxiliary and auxiliary*(3*d)/M <= 12,
                "D3 auxiliary application of L3")
    print("PASS  M0.D angular powers, signed flux, tilted conormal and auxiliary grid")


def m0_chain():
    # B1 (1) and B2-32 (9). Count disjoint blocks, measuring exponent in base nu.
    for j in (96, 300, 3000, 3*2**18):
        chain = [2*j//3]
        while 2*chain[-1]//3 >= 10:
            chain.append(2*chain[-1]//3)
        for a, b in zip(chain, chain[1:]):
            require(a-b >= 5 and 0 <= 2*a-3*b <= 2 and a <= 2*b and 5*b <= 4*a,
                    "B2 significant chain gaps")
        for power in (1, 2, 3):
            total = sum(F(1, (1+n)**power) for n in chain)
            require(total <= F(4, (1+chain[-1])**power), "B2 trace tail")
        for i, n in enumerate(chain, 1):
            power = (3*(F(3, 2)**i-1)+1)/2
            require(power >= F(5, 4) and (i != 1 or power == F(5, 4))
                    and 2*F(3, 2)**i*(1+n) >= 3*(1+n), "B2 individual thresholds")
    pointwise = -20*F(3, 2)
    scaled_l2 = 2*F(3, 2)
    require(pointwise == -30 and pointwise+scaled_l2 == -27, "B2 free trace powers")
    require(pointwise+scaled_l2+1+F(1, 16) < -24 and 3-1-24 < -15*F(1, 32),
            "B2 graph error and phase margins")
    interpolation = F(3, 4)*F(-3, 8)+F(1, 4)*F(19, 32)
    residual = (pointwise+F(1, 4), pointwise-2+F(7, 4), pointwise-2+scaled_l2)
    require(interpolation == F(-17, 128) and
            residual == (F(-119, 4), F(-121, 4), -29) and
            max(residual)+1+F(1, 64) < -27, "B2 global perturbation")
    for order in (2, 4, 6, 32):
        spectral = 3*(5-2*order)+2*(2*order-4)
        require(spectral == 7-2*order, "B2 slope output power")
    width, radius = F(1, 16), F(1, 4)
    trace = (width-1)/2
    require(trace == F(-15, 32) and -F(1, 2)-trace == -F(1, 32) and
            2-2*(1+radius) < 0, "B2 transverse packet and forcing margins")
    print("PASS  M0.B2 significant chain, weighted trace sums and scaled margins")


def m0_mixed():
    # Logarithms in base nu, ignoring fixed constants and powers of m.
    width, angle, amplitude, scale = F(1, 16), F(-9, 16), F(-1), F(2)
    volume_root = width/2-angle
    data = scale*(F(5, 3)-F(3, 2))+amplitude+volume_root
    require(volume_root == F(19, 32) and data == F(-7, 96)
            and 3*(F(5, 3)-8)+8*scale == -3, "B2 mixed initial trace")
    residual = volume_root+max(-2, amplitude+3*angle)
    require(residual == F(-45, 32) and residual+1+F(1, 16) < -F(1, 4),
            "B2 mixed accuracy")
    length, target = -1, 3
    require(target+length+2*amplitude == 0 and 2*scale+length == target,
            "B2 length and forcing constraints")
    require(2*(-4-(scale-target-scale/2)) == -4, "B2 slope gain")
    split = -F(1, 128)
    far = (width-scale-length)/2-8*split
    require(far == -F(13, 32) and 2*split == -F(1, 64), "B2 mixed trace split")
    require(residual+1+2*F(1, 64) == -F(3, 8), "B2 scaled energy improvement")
    trace_gain = (width-scale-length)/2
    require(trace_gain == -F(15, 32) and max(angle, -F(1, 2)) < trace_gain,
            "B2 sharp isolated trace and pointwise error")
    require(target+length+4*length == -2 and target+3*length == 0,
            "B2 polar disk area and uncorrected phase")
    for a, rho, u in product((F(1, 4), F(1, 8)), (F(1, 32), F(1, 4), F(1), F(4)),
                             (F(1, 32), F(1, 2), F(4), F(64))):
        ray = a*u*min(1, rho)
        forcing = a*a*u*min(1, rho**-2)
        require(ray*ray == rho*rho*u*forcing and ray+forcing >= a*a*u,
                "B2 positive subdivision costs")
        if rho*rho*u <= 1:
            require(forcing >= a*a*u*u/(1+u), "B2 subdivision lower bound")
    print("PASS  M0.B2 mixed graph, residual, subdivision, sharp trace and joint powers")


def m0_cascade():
    # M0.B1-04 (3)-(4). Powers of lambda and 1+j in the two scaled costs.
    scale = F(2, 3)
    for shift in (F(1, 4), F(1, 2), F(5, 4), F(19, 8), F(4)):
        free, transfer = 1-2*shift, 1+shift
        require(2*scale-1-F(1, 3) == 1-scale-F(1, 3) == 0, "B1 balanced costs")
        require(2*transfer+free == 3, "B1 fixed shift after two steps")
        # Three numerical entries, with c_j^2 of order R^(-1/2).
        mass = [-i*(shift+F(1, 2)) for i in range(3)]
        require(all(mass[i] == -F(1, 2)+transfer+mass[i+1] for i in (0, 1))
                and mass[2] <= -F(1, 2)+free, "B1 fixed-shift sequence")
    a = F(3, 2)
    exponent = displacement = 0
    for i in range(1, 31):
        shift = (exponent+1)/2
        successor = a*(exponent+1)
        require(1-2*shift == -exponent and exponent+1+shift == successor,
                "B1 depth-dependent shift")
        require(successor == 3*(a**i-1), "B1 optimized descent")
        threshold = (successor+1)/2
        require(2*threshold-1 == successor and 16*threshold/8 == 2*threshold,
                "B1 envelope threshold and trace tail")
        displacement = displacement/a+a**i
        require(displacement <= a**i/(1-a**-2), "B1 accumulated displacement")
        exponent = successor
    require(F(5, 3)-8*F(2, 9) < 0, "B1 short interval gain")
    print("PASS  M0.B1 shifted count, three-entry test and 30 descent levels")


def l10_limits():
    # L10-01 (F6)-(F10), logarithms base two of coefficient costs.
    for gamma in (F(2, 3), F(7, 10), F(3, 4)):
        r, nu = 1+gamma, 2*gamma-F(1, 2)
        rho, time = r-F(3, 2), 2*gamma-1
        require(0 < nu <= 1 and nu-gamma == rho > 0, "L10 derivative tails")
        require(-2*rho+1-F(3, 2) == -nu, "L10 tilted trace")
        require(F(1, 3)+2*time/3 >= time, "L10 localized mass continuity")
        if gamma > F(2, 3):
            eta = (gamma-F(2, 3))/2
            sigma = F(1, 2)+eta
            require(gamma-sigma-(1-sigma)/(2*(1+sigma)) >= eta, "L10 mass gap")
        for j, k, l in product(range(9), repeat=3):
            cost = min(0, k-j)+F(3, 2)*min(k, l)+l-r*(k+l)
            gap = gamma*(l-k) if k <= l else (F(3, 2)-gamma)*(k-l)
            require(cost+gap == min(0, k-j)-nu*k <= -nu*j, "L10 all input orders")
            # Spatial radius 2^(-k), input 2^l, rescaled output 2^j.
            if l >= k:
                n = l-k
                cost = F(3, 2)*k-r*l+r*j+min(0, 2*(n-j))
                require(cost == -rho*k-(2-r)*max(0, j-n)-r*max(0, n-j),
                        "L10 rescaled cutoff tails")
                require(1+j <= (1+l)*(1+abs(j-n)), "L10 polynomial weight ratio")
            else:
                require(l-k-rho*l == -rho*k-(1-rho)*(k-l), "L10 centered low input")
    # L10-02 (2)-(3). Remove the common Q^{3/2} from the momentum identity.
    for v, w, dv, dw in product(range(-2, 3), repeat=4):
        d = 1+w*w
        q = d-v*v
        if q > 0:
            divergence = q*dw+v*w*dv-w*w*dw
            solved = F(2*v*w*dv+(q-w*w)*dw, d)
            require(d*solved-v*w*dv == divergence, "L10 flux and mixed curl")
    print("PASS  L10 cutoff powers, mass tails, centered extension and physical flux")


def l11_physical():
    # L11-04 (5)-(7) and L11-03 (R5)-(R8). Exponents use R=2^{-k}.
    for k, j, l in product((0, 1, 7, 19), range(13), range(12)):
        gap = j-l-k
        for b, m in ((F(1, 2), 2), (F(5, 3), 2), (F(7, 4), 4), (4, 6)):
            paid = b*j-b*l+min(0, -m*gap)
            tail = (m-b)*max(0, gap)+b*max(0, -gap)
            require(paid == b*k-tail and tail >= 0, "L11 physical synthesis")
        require(1+j <= (1+k+l)*(1+abs(gap)), "L11 shifted output weight")
        require(1+k+j <= (1+k+l)*(1+abs(j-l)), "L11 cell convolution")
    for r in (F(5, 3), F(67, 40), F(7, 4)):
        gamma, rho = r-1, r-F(3, 2)
        require(-2+3-2*gamma == 3-2*r, "L11 physical derivative")
        require(2*rho == 2*gamma-1 and 0 < 2*rho < 1, "L11 interval mass")
    r = F(5, 3)
    require(6*(r-F(3, 2)) == 1, "L11 sixth-power mass dilation")
    for n in (1, 2, 9):
        # Each row is a frequency, each column a cell. Unit diagonal packets
        # force a growing ratio of the swapped norm to the mixed norm.
        rows = [[int(i == j) for i in range(n)] for j in range(n)]
        sixth = sum(sum(x**6 for x in row) for row in rows)
        mixed = sum(sum(x*x for x in row)**3 for row in rows)
        swapped = sum(int(any(cell)) for cell in zip(*rows))**3
        require(sixth == mixed == n and swapped == n*n*mixed,
                "L11 sixth powers and exchanged sums")
    print("PASS  L11 patch dilation, frequency shifts and weighted mass")


def l12_composition():
    # L12-03 (2)-(4). Log2 of lambda, 1/h and 1/X for positive X.
    for j, duration, mass in product((1, 7, 23), (0, 1, 4, 39), (0, 3, 11, 80)):
        opt = F(2*j+duration-mass, 3)
        k = max(0, min(j, opt.numerator//opt.denominator))
        length, density = 2*k-duration-j, j-k-mass
        if opt <= 0:
            require(k == 0 and density <= length <= 0, "L12 bottom clip")
        elif opt >= j:
            require(k == j and length <= density <= 0, "L12 top clip")
        else:
            price = F(j-duration-2*mass, 3)
            require(length <= price <= density < price+1, "L12 dyadic rounding")
    for gap in (F(1, 240), F(1, 30), F(1, 12)):
        gamma = F(2, 3)+gap
        power = 2*gamma-1
        require(power-F(1, 3) == 2*gap, "L12 logarithmic weight")
        require(-power/2 == F(3, 2)-(1+gamma), "L12 supremum before summation")
        # X <= a + b X^(2/3) costs b^3. Compare Delta powers after e = c Delta^(3/4).
        trace = F(3, 4)
        require(3*(-1+2*trace) == 2*trace and F(2, 3)*2*trace == 1,
                "L12 strict threshold")
    for shift in (-1, 0, 1):
        times = (F(8+shift, 28), F(8, 28), F(12-shift, 28))
        require(sum(times) == 1 and sum(F(1, 2)-t for t in times) == F(1, 2),
                "L12 Jacobi time and space exponents")
        require(max(times[:2]) < F(1, 3) < times[2] < F(1, 2), "L12 interpolation")
    print("PASS  L12 clipped budgets, strict threshold, Jacobi exponents and mass order")


def manuscript_tex(name, card, required, date="2026-12-24"):
    # Check the source, label targets and the corresponding MathML review copy.
    path = ROOT / "tex" / (name + ".tex")
    source = read(path)
    require(r"\usepackage{../../tex/krs}" in source and
            (path.parent / "../../tex/krs.sty").is_file(), card + " shared style")
    groups = []
    for mark in re.findall(r"\\(?:begin|end)\{[^}]+\}|\\[][]|(?<!\\)[{}$]", source):
        if mark.startswith(r"\begin"):
            groups.append(mark.replace(r"\begin", r"\end"))
        elif mark in ("{", r"\["):
            groups.append("}" if mark == "{" else r"\]")
        elif mark == "$" and groups[-1:] != ["$"]:
            groups.append("$")
        else:
            require(groups and groups.pop() == mark, card + " nesting at " + mark)
    require(not groups, card + " missing " + repr(groups))
    labels = re.findall(r"\\label\{([^}]+)\}", source)
    require(len(labels) == len(set(labels)), card + " duplicate label")
    references = re.findall(r"\\(?:eqref|ref)\{([^}]+)\}", source)
    require(set(references) <= set(labels), card + " missing reference")
    for link in re.findall(r"\\href\{([^}]+)\}", source):
        require((path.parent / link).is_file(), card + " missing " + link)
    equations = re.findall(r"\\begin\{equation\}\\label\{(eq:[^}]+)\}", source)
    require(len(equations) == source.count(r"\begin{equation}") and
            required <= set(labels), card + " named displays")
    print(f"PASS  {card} TeX nesting, {len(equations)} equations, {len(references)} references")

    copy = ROOT / "review" / (date + "-" + name + ".html")
    data = read(copy)
    require(sha256(path.read_bytes()).hexdigest()[:12].upper() in data,
            card + " review version")
    ids = re.findall(r'\bid="([^"]+)"', data)
    require(sorted(ids) == sorted(labels), card + " review labels")
    for link in re.findall(r'href="([^"]+)"', data):
        valid = link[1:] in ids if link.startswith("#") else (copy.parent / link).is_file()
        require(valid, card + " review link " + link)
    blocks = re.findall(r"\$([^$]+)\$|\\\[([\s\S]*?)\\\]|"
                        r"\\begin\{equation\}\\label\{[^}]+\}([\s\S]*?)\\end\{equation\}", source)
    expected = [next(g for g in triple if g).strip() for triple in blocks]
    trees = re.findall(r"<math\b[\s\S]*?</math>", data)
    actual = [fromstring(eq).find(".//{*}annotation").text.strip() for eq in trees]
    require(actual == expected, card + " MathML source annotations")
    print(f"PASS  {card} review copy, {len(trees)} formulas and {len(ids)} labels")


def l13_frame():
    manuscript_tex("frame", "L13", {"lem:frame", "eq:frame-tail", "eq:frame-witness"})

    # Differentiate the vertical projection for a pure time tilt. Compute
    # H_v using the inverse of h = m - ell tensor ell, independently of R.
    def dot(x, y):
        return sum(a*b for a, b in zip(x, y))

    v, w = [F(i, 23) for i in (2, -1, 0, 3)], [F(i, 17) for i in (-1, 3, 2, 1)]
    dv, dw = (1, 3, -2, 0), (2, 1, 1, -1)
    z = [a-b for a, b in zip(v, w)]
    for tilt in (F(0), F(2, 3), F(-3, 4)):
        def sharp(x):
            return [-x[0]/(1+tilt**2), *x[1:]]

        def vertical(x):
            r = [x[0]+tilt, *x[1:]]
            a2 = 1/(1+dot(r, sharp(r)))
            return a2, [a2*t for t in sharp(r)]

        av, u = vertical(v)
        aw, prev = vertical(w)
        for a, b in product(range(4), repeat=2):
            ru = prev[a]-u[a]*dot(z, prev)
            du = av*sharp(dv)[a]-2*u[a]*dot(dv, u)
            raw = (u[a]-ru)*dw[b]-(du+u[a]*dot(dv, u))*z[b]
            hz = sharp(z)[a]-u[a]*dot(z, u)/av
            hdv = sharp(dv)[a]-u[a]*dot(dv, u)/av
            require(raw == aw*hz*dw[b]-av*hdv*z[b], "L13 normal factors")
    d = [F(i+1, 3**i) for i in range(10)]
    for l in range(-1, len(d)):
        total = sum(2**min(j,k)*d[j]*d[k] for j in range(l+1,len(d)) for k in range(len(d)))
        high = sum(2**min(j,k)*d[j]*d[k] for j, k in product(range(l+1,len(d)), repeat=2))
        mixed = sum(2**k*d[k] for k in range(l+1))*sum(d[l+1:])
        require(total == high+mixed, "L13 absolute tail split")
    print("PASS  L13 projection factors and mixed connection tail")


def l14_source():
    manuscript_tex("source", "L14", {"lem:src-time", "lem:src-increments", "eq:src-main",
                                     "eq:src-mixed", "eq:src-obstruction"})

    # At the plane the symmetric spatial jet W and z determine the
    # quadratic part of dA^i[dt q] d_i q - dA^i[d_i q] dt q.
    for ell0, h in product((F(-3, 7), F(0), F(1, 5)), ((0, 0, 0), (F(1, 4), 0, F(-1, 3)))):
        z = [2, -1, 3]
        w = [[1, 3, 2], [3, 0, -4], [2, -4, -2]]
        tr = sum(w[i][i] for i in range(3))

        def variation(i, v, r, u, t):
            return (2*(ell0*r[i]+h[i]*v)*u
                    - sum((2*ell0*v*int(i == k)+h[i]*r[k]+h[k]*r[i])*t[k]
                          for k in range(3)))

        actual = sum(variation(i,tr,z,z[i],w[i])-variation(i,z[i],w[i],tr,z)
                     for i in range(3))
        expected = 4*ell0*(sum(t*t for t in z)-tr*tr)
        expected += sum(h[i]*(tr*z[i]-sum(w[i][k]*z[k] for k in range(3))) for i in range(3))
        require(actual == expected, "L14 time and spatial tilt expansion")
    for gamma in (F(2,3), F(7,10), F(3,4)):
        delta = gamma-F(1,2)
        power = 1/(1-2*delta)
        require(power*(1-gamma) == F(1,2) and 1+2*delta*power == power,
                "L14 mixed derivative threshold")
        require(3-2*gamma*power <= 1 and (3-2*gamma)/(1+gamma) <= 1,
                "L14 two cubic bounds")
        # At carrier M^power compare the exact output and both upper terms.
        amplitude = F(3,2)-power*(1+gamma)
        require(2*(amplitude+power) == 2+amplitude ==
                F(3,2)-power*delta+amplitude+power/2, "L14 sharp powers")

    # L14-03b. Project the variation onto the m-skew part and trace both slots.
    metric = (-1, 1, 1, 1)
    rho, amplitude, a = F(-2,7), F(1,5), F(3,4)
    value = 0
    for i in range(4):
        x = [[0]*4 for _ in range(4)]
        if i == 0:
            x[0][0] = a*a*rho*rho
        if i == 1:
            x[0][1] = x[1][0] = -a*a*rho*amplitude

        def skew(row, col):
            return (x[row][col]-metric[row]*metric[col]*x[col][row])*F(1,2)

        if i < 2:
            value += metric[i]*a*amplitude*(skew(0,i)+skew(i,0))
    require(value == -2*a**3*amplitude**2*rho, "L14 signed trace of the source variation")
    print("PASS  L14 tilt, sharp cutoff powers and normalized source variation")


def l15_translations():
    manuscript_tex("translations", "L15",
                   {"lem:tr-differences", "lem:tr-weights", "eq:tr-average",
                    "eq:tr-output", "eq:tr-trace", "eq:tr-ratio"})
    # The two contributing steps in (4.3) have l=N,N+1.
    # Metric skew projection averages the 0i and i0 entries of D_t.
    for v, z, dv, dz in product((-2, 1, 3), repeat=4):
        d0i = -(v-z)*dz
        di0 = -z*dz-(v-z)*dv
        trace = -dv*(di0+d0i)
        require(trace == dv*(v*dv+v*dz-z*dv), "L15 trace with both slots")

    # Compare exponents in base two before summing. The positive kernel
    # uses first powers, the bound before output projection uses squares.
    for gamma, gap, shift in product((F(2,3), F(7,10), F(3,4)),
                                     (F(0), F(1,60), F(1,6)), (0, 4, 14)):
        plus, minus = 1-gamma-gap, gamma-gap
        for n in range(-20, 21):
            log2_entry = min(0,n-shift)-gamma*n+plus*max(-n,0)+minus*max(n,0)
            expected = -shift+gap*n if n <= 0 else min(n-shift,0)-gap*n
            require(log2_entry == expected, "L15 weighted translation exponent")
            if n == shift:
                require(log2_entry == -gap*shift, "L15 single column lower test")
            if gap == 0 and (n <= 0 or n >= shift):
                require(log2_entry == (-shift if n <= 0 else 0), "L15 zero gap")
    # Positive representation on a finite grid, with terminal slope zero.
    grid = [4**l for l in range(10)]
    for ratios in ((1,4,1,2,4,2,1,4,1), (4,)*9, (1,)*9):
        weight = [F(1)]
        for a in ratios:
            weight.append(weight[-1]*a)
        major = [min(w*(1+F(x,t)) for w,t in zip(weight,grid)) for x in grid]
        slopes = [(y-b)/(x-a) for x,y,a,b in zip(grid,major,[0]+grid,[0]+major)]
        parts = [x*(p-q) for x,p,q in zip(grid,slopes,slopes[1:]+[0])]
        require(min(parts) >= 0, "L15 positive combination")
        for x, w, y in zip(grid,weight,major):
            val = sum(c*min(1,F(x,t)) for c,t in zip(parts,grid))
            require(w <= y == val <= 2*w, "L15 slice weight representation")
    print("PASS  L15 signed trace, two gap exponents and positive slice weights")


def l16_current():
    manuscript_tex("current", "L16",
                   {"lem:cur-trace", "eq:cur-speed", "eq:cur-moving", "eq:cur-one",
                    "lem:cur-app", "eq:cur-codazzi", "eq:cur-positive", "eq:cur-sharp"},
                   date="2026-12-25")

    # For q = (0,r,0,0), choose r so rho = 1 + (ell_1+t) r is rational.
    # Check the future flux directly with the inverse 01 block of the metric.
    for u, v in ((0,0), (F(16,15),F(3,5)), (F(-3,4),0), (0,F(3,5))):
        c = 1+u*u-v*v
        for t in (F(1,48), F(1,24), F(1,18)):
            r = 2*t/(c-2*v*t-t*t)
            a, b = 1+v*r, 1+2*v*r+r*r
            rho = a+t*r
            require(rho*rho == b+(u*r)**2 == a*a+c*r*r, "L16 determinant")
            for h, x, y, z in product((-1,0,1), repeat=4):
                # Invert the normalized frame to recover the coordinate covector.
                g1 = rho*x-u*r*h
                gt = (-b*h+u*r*g1)/rho**2
                gx = (u*r*h+g1)/rho**2
                size = h*h+x*x+y*y+z*z
                signed = gt*h+gx*g1+y*y+z*z
                density = rho*(signed-2*gt*h)
                space2 = 4*(rho*h)**2*(gx*gx+y*y+z*z)
                require(signed == size-2*h*h, "L16 Lorentzian trace")
                require(density-size == (v*r+c*r*r/(rho+a))*size-2*u*r*h*x,
                        "L16 sharp face identity")
                require(density >= 0 and space2 <= 4*density**2, "L16 both traversals")
    # L16-03b (3). Under f^j / Z_j the three coordinates are independent
    # centered Gaussians of variance 1/j. Set s=|x|^2 and Y=x_1.
    for j in (3, 4):
        y2 = F(1,j)
        s = 3*y2
        sy2 = (3+2)*y2**2
        s2 = 3*sy2
        # Integral of f^(j-1) times the Laplacian of f, divided by Z_j.
        require(s-3 == -(j-1)*s, "L16 radial integration by parts")
        if j == 3:
            temporal = 3*(3-s+3*y2-sy2)
            spatial = s-sy2
            require((temporal,spatial) == (F(22,3),F(4,9)), "L16 cubic moments")
        else:
            quartic = F(5,3)*(3-s+3*(3*y2-sy2))-(s2-s)
            require(quartic == F(23,4), "L16 quartic moment")
    print("PASS  L16 sharp tilted faces, moving cutoff signs and slope moments")


def m0_phase():
    # Divide the launch velocity symbol by i, using real signed coefficients
    # for W and i times the input velocity. Verify both half-wave sums.
    for u, v, rho, q in product((-2,0,3), (F(-2,5),0,F(4,5)), (2,3), (1,3)):
        height = velocity = 0
        for sign in (-1,1):
            pt = sign*rho*(u+sign*v)**2 / F(2*q)
            require(2*sign*rho*pt*q == rho**2*(u+sign*v)**2,
                    "B2 transport at launch")
            height += pt/2
            velocity -= sign*pt/(2*rho)
        require(height == rho*u*v/F(q) and velocity == -(u*u+v*v)/F(2*q),
                "B2 velocity correction from two signs")

    # Isotropic and diagonal carrier tests at the end of the group.
    for t, s in product((F(7,8), F(15,16), F(1)), (0,F(1,3),1)):
        for cubic in (8, 10):
            test = 28*t*(t-s)+14*t*t+cubic*(t-s)**2
            require(test == (42+cubic)*t*t-(28+2*cubic)*t*s+cubic*s*s
                    and test > 0 and 4*t-s > 0, "B2 Gaussian Taylor jets")

    # Powers of nu. At zero corrected exponent the factor m^4 still grows.
    for amp, width, power in ((0,0,-1), (F(-1,2),F(1,2),F(-1,2)),
                              (F(-1,2),F(2,3),0)):
        alpha = width-1
        beta = amp+alpha
        require(2+2*beta+alpha == 3+2*amp-4+3*width == power and
                2*beta < power and 2+2*beta >= 0, "B2 phase and lower order powers")
    # Exponents of nu and kappa*m at the critical width and at delta=C_*h.
    for wave, amp, length, critical in ((3,F(-1,2),-1,F(-2,3)), (0,0,1,F(4,3))):
        gamma = wave+length
        require(gamma+2*amp+3*(length-critical) == 0, "B2 critical Gaussian width")
        for order in range(1,17):
            # At minimum width beta has the power of epsilon. The remainder
            # times Gamma^order is bounded by C_order (kappa*m)^order / nu.
            remainder = order*gamma+(2*order+1)*2*amp
            require(remainder == (-1 if wave else order), "B2 velocity iterations")
    print("PASS  M0.B2 signed launch velocity, Gaussian jets, width and corrected powers")


def m0_patches():
    # Normalized chart with spatial p_3=3/4, ell_3=3/5.
    qp = F(25,16)
    inv = (-1, 1, 1, qp)
    ell = (0,0,0,F(3,5))

    def pair(a, b):
        return sum(x*y*z for x,y,z in zip(inv,a,b))

    def add(a, b, c=1):
        return tuple(x+c*y for x,y in zip(a,b))

    def graph(v, a, b):
        z = add(ell,v)
        return pair(a,b)-pair(a,z)*pair(b,z)/(1+pair(z,z))

    for i,k,l in product(range(-2,3), repeat=3):
        v = (0,F(i,18),F(k,16),F(l,20))
        r = (F(l,50),F(i+k,36),F(l-i,48),F(k,44))
        q = add(v,r)
        Q = 1+pair(add(ell,q),add(ell,q))
        J = 1+graph(v,add(ell,v),r)
        require(Q == (1+pair(add(ell,v),add(ell,v)))*J**2+graph(v,r,r),
                "B2 frozen determinant")
        for z in ((1,1,0,0), (-1,0,1,0), (0,1,1,-2), (2,-1,3,1)):
            dz = add(z,r,graph(v,add(ell,v),z))
            require(graph(q,dz,dz) == graph(v,z,z)-graph(v,r,z)**2/Q,
                    "B2 frozen correction")
    wave, slope, radius = F(3), -F(1,2), F(-1)
    require(wave+2*slope+radius == 1 and wave+2*slope+3*radius == -1
            and -(wave+radius) < -1, "B2 Gaussian and cutoff powers")
    # At widths nu^(-d) the power of nu in the accumulated error
    # reaches zero at d=1/2. The factor (1+j)^3 remains there.
    for d in (F(0), F(1,3), F(1,2), F(3,4), F(9,10)):
        require(slope+d/6 < 0 and 2*slope+radius+d < 0,
                "B2 scaled Gaussian slope and mass")
        require(2*slope-2+2*d < 0, "B2 scaled optical cost")
        require(wave+2*slope+3*radius+2*d == 2*d-1, "B2 width test")
    for sign in (-1,1):
        for t in (0,F(1,2),1):
            for offset in (F(3,32),F(5,32)):
                # Remove the positive Gaussian factor in (11) of B2-21.
                contraction = sign*t*F(-9,2)+sign*offset*F(-5,2)
                require(sign*contraction <= -F(15,64), "B2 Gaussian core")
        for t,s in product((F(3,4),1), (0,F(1,2),1)):
            contraction = -6*sign*t-2*sign*(t-s)
            require(sign*contraction <= -4, "B2 scaled last quarter")
    print("PASS  M0.B2 frozen plane identity, Gaussian core and localization powers")


def m0_shear():
    # In scaled coordinates the free center is nu, the total width is m W.
    width, angle, slope = F(1,16), -F(9,16), F(-1)
    forcing = 2*slope+1+(1+width)/2
    require(forcing == -F(15,32) and 2*slope+2+angle < forcing, "B2 train flux")
    for transverse in (width, F(1,3)):
        height = -1-F(1,2)-transverse
        volume = width+2*transverse
        require(1+2*slope+2+height+volume/2 == forcing and 1+angle*2 < 0,
                "B2 pulse crossing power")
    for sign, x in product((-1,1), (F(-1), F(-3,5), F(0), F(3,5), F(1))):
        jac = 1-sign*x
        require((x-sign)**4 == jac*jac**3, "B2 signed plane restriction")
    print("PASS  M0.B2 single shear, both flux signs and matching lower powers")


def m0_adaptive():
    # B2-13. Logarithms to base two, dropping polynomial factors in r.
    for r in (20, 80, 1000, 5000):
        R, nu, mesh = r*r, 2*r*r-r, 4*r
        delta = R-nu
        phase = 3*R+delta-nu
        size = F(nu, 6)+F(delta, 2)+F(R, 20)
        require((mesh+10)*(r//1000) <= F(R, 20), "B2 tuple count power")
        require(size == -F(7*R, 60)+F(r, 3) < 0, "B2 slope cost on translates")
        require(phase == 2*r and phase-mesh == -2*r and delta+3*r < -2*r,
                "B2 carrier, integrated phase and opposite column")
    require(F(11, 9)**2 < 2, "B2 anchor criterion")
    # The mixed Hessian in transverse coordinates and all entry offsets.
    for offset in (F(0), F(1, 3), F(1)):
        entry, exit_time = -offset/16, (1-offset)/16
        def determinant(s):
            return (1+2*s)*(1+3*s)-s*s
        require(determinant(exit_time) > determinant(entry) > 0 and
                exit_time-entry == F(1, 16), "B2 two-face Jacobian")
    for n in (8, 20, 57):
        L = 1 << n.bit_length()
        require(n*n*L**2 <= L**6 and L**2*n/L**6 <= L**-3,
                "B2-14 mesh and scaled phase error")
    print("PASS  M0.B2 simultaneous anchors, slope exponent and two-face gain")


def m0_alternating():
    # B2-09 (12), (17), (19)-(20). Completing the square in one
    # frequency and testing the two rows before sharp compression.
    for mode, eta, radius in product(range(-4, 5), (F(-1, 3), F(5, 4)), (F(2, 3), F(3, 2))):
        frequency = (eta**2+2*eta*mode)/(2*radius)
        require(frequency == ((eta+mode)**2-mode**2)/(2*radius), "B2 change of mode")
        for sign in (-1, 1):
            require((1+sign*radius/radius)/2 == int(sign == 1), "B2 dual row")
        for period in (12, 54, 128):
            step_over_pi = 4*radius/period
            phase_turns = step_over_pi*period*mode**2/(4*radius)
            require(phase_turns.denominator == 1, "B2 periodic return")
    # Powers of N = lambda^(1/3), ignoring powers of log N.
    beta = F(1, 16)
    cap = -F(1, 2)-beta
    size = F(1, 3)-1+beta/2-cap
    residual = 1-2+beta/2-cap+3*cap
    require(size == -F(7, 96) and residual == -2-3*beta/2,
            "B2 tilted packets and integrated residual")
    box = F(1, 256)
    require(2*box-beta < -8*box and 4*box-1 < -box, "B2 tilted face errors")
    height, length, coarse, slope = 3, -1, 2, -1
    require(height+2*slope+length == 0, "B2 one-piece absolute error power")
    require(height+2*slope+(length-coarse)/2 == -F(1, 2), "B2 parallel flux gain")
    # B2-11 (R9)-(R13). Dimensionless phase grows but the phase error decays.
    pulse = F(19, 10)
    scale = 1-pulse
    phase = 3+scale-pulse
    require(pulse/6+scale/2 == -F(2, 15), "B2 pulse slope size")
    require(phase > 0 and phase+scale/2 < 0 and scale+3*phase/2 < 0,
            "B2 stationary phase and opposite sign scales")
    print("PASS  M0.B2 alternating phases, error powers, parallel flux and pulse scales")


def m0_transition():
    # B2-05 (10), (18)-(19). Powers in delta = lambda^{-1/3}.
    jacobian, amplitude, volume = -6, 3, 6
    require(jacobian+2*amplitude == 0, "B2 packet energy")
    test = -amplitude-F(1, 2)+volume+1
    require(test == F(7, 2) and 1-2*test == -6, "B2 aperture crossing")
    # B2-06 (2)-(5). The Taylor correction cancels both linear terms.
    for sign, x, t, tilt in product((-1, 1), (-2, 0, 1), (-1, 0, 3), (F(2, 3), -1)):
        # At the origin, q=(x,t), ell=(0,tilt) in the relevant two slots.
        # Vary the inverse metric by -m^{-1}(ell*q + q*ell)m^{-1}.
        null = (-sign, 1)
        raised = (-null[0], null[1])
        q, ell = (x, t), (0, tilt)
        inverse = -sum(raised[i]*raised[j]*(ell[i]*q[j]+q[i]*ell[j])
                       for i, j in product(range(2), repeat=2))
        correction = (tilt*x, tilt*t)  # d(tilt*t*x)
        phase = 2*sum(u*v for u, v in zip(raised, correction))
        require(inverse+phase == 0, "B2 two eikonal signs")
    c, coarse = -F(1, 3), F(2, 3)  # Powers of lambda.
    require(2*coarse+c == 1 and 1+3*c == 0, "B2 length and quadratic error")
    require(1+4*c < 0 and F(1, 2)+2*c < 0, "B2 cubic packet error")
    require(1+c > max(F(1, 2), 1+2*c) and -coarse/6 == -F(1, 9),
            "B2 radial drift and frequency gap")
    # B2-07b. Rotate by a rational sine and swap one band coordinate
    # into the exterior at each cut. The square loss telescopes.
    for width in (1, 2, 5):
        n, sine = width**2, F(20, 101)
        losses = [sine/width]*n
        require(F(99, 101)**2+sum(x*x for x in losses) == 1,
                "B2 discarded energy")
        require(sum(losses)**2 == n*sine**2, "B2 square-root jump factor")
    print("PASS  M0.B2 crossing normalization, two signs, spectral edge and jumps")


def m0_joint():
    # Binary time bisection in M0.B2-01 (F7), including unbalanced leaves.
    def cross_pairs(indices, depth, pairs):
        if len(indices) == 1:
            return depth
        left, right = indices[:len(indices)//2], indices[len(indices)//2:]
        for i, j in product(left, right):
            require((i, j) not in pairs, "B2 repeated crossing")
            pairs.add((i, j))
        return max(cross_pairs(left, depth+1, pairs), cross_pairs(right, depth+1, pairs))

    for j in range(1, 81):
        m, pairs = 1+j, set()
        depth = cross_pairs(range(m), 0, pairs)
        require(depth == (m-1).bit_length() and 2*len(pairs) == m*(m-1),
                "B2 crossing count")
        windows = isqrt(m)
        require(windows**2 <= m < (windows+1)**2, "B2 rotation windows")
        require(sum(F(1, windows)**2 for _ in range(windows**2)) == 1,
                "B2 square cost of ramps")
        for count in (1, m-1, m, m+1, 2*m*m+1):
            groups = (count+m-1)//m
            require(count <= m*groups < count+m, "B2 group normalization")
    require(1-2*F(2, 3) == -F(1, 3), "B2 observation to mass")
    # M0.B2-02 (4)-(5). Spatial curl recovers the transverse component.
    for xi, z in product(((1, 2, -1), (3, 1, 0), (0, 0, 2)), repeat=2):
        ginv = (F(2), F(3, 4), F(1, 3))
        b2 = sum(g*x*x for g, x in zip(ginv, xi))
        pairing = sum(g*x*y for g, x, y in zip(ginv, xi, z))
        for i in range(3):
            curl = sum(g*x*(x*z[i]-xi[i]*y) for g, x, y in zip(ginv, xi, z))
            require(curl == b2*z[i]-xi[i]*pairing, "B2 transverse modes")
    print("PASS  M0.B2 joint time blocks, grouped costs and anisotropic curl")


def m0_forcing():
    # M0-09 (2)-(3). Logarithms base two, with ball, short and long intervals.
    base = (F(2, 7), F(2, 7), F(3, 7))
    for indices in product((0, 1, 9, 17, 40), repeat=3):
        order = sorted(range(3), key=indices.__getitem__)
        span = max(indices)-min(indices)
        for shift in (F(1, 28), F(1, 84)):
            reciprocal = list(base)
            reciprocal[order[0]] += shift
            reciprocal[order[2]] -= shift
            spatial = [F(1, 2)-a for a in reciprocal]
            require(sum(reciprocal) == 1 and sum(spatial) == F(1, 2)
                    and 0 < spatial[2] < F(1, 6), "M0 Jacobi mixed norms")
            gain = sum((a-b)*j for a, b, j in zip(reciprocal, base, indices))*F(7, 3)
            require(gain == -F(7, 3)*shift*span, "M0 triple separation")
            for duration, gamma in product((0, -1, -12, -40), (F(2, 3), F(3, 4))):
                cost = sum(a*(2*j+min(j+duration, max(0, F(j+duration, 3))))-s*j
                           for j, a, s in zip(indices, reciprocal, (gamma, gamma, 1)))
                require(cost <= (2*gamma-1)*duration+gain, "M0 Jacobi time gain")
                if min(indices) == max(indices) == -duration:
                    require(cost == (2*gamma-1)*duration, "M0 time scaling equality")
    print("PASS  M0 Jacobi trilinear powers, separation, ball and time scaling")


def m0_products():
    # Reconstruct velocities from signed spatial frequencies in the two columns.
    a, b = F(3, 5), F(4, 5)
    for eps, sign in product((-1, 1), repeat=2):
        v, w = (eps*a, eps*b, 0), (-sign*a, sign*b, 0)
        dot = sum(x*y for x, y in zip(v, w))
        gap2 = sum((x-y)**2 for x, y in zip(v, w))
        symbol = (-1+dot)**2
        require(symbol == gap2**2/4, "M0 velocity multiplier")
        require(symbol**2/(1-dot) == (1-dot)**3, "M0 sheet change of variables")
    # Base-lambda logarithms of norms in M0-04 (3) and M0-05 (R5)-(R7).
    gamma, length = F(2, 3), -F(1, 3)
    for low in (F(0), F(1, 3), F(1, 2), F(2, 3), F(1)):
        weight = gamma*(1+low)
        require(F(1, 2)+low*F(5, 6)-weight == (low-1)/6, "M0 common evolution")
        if low+length >= 0 and 2*low <= 1-length:
            box = length-2
            high_peak = 1-length/2
            low_peak = 3*low/2-(low+length)/2
            cost = length + box/3 + high_peak + low_peak
            require(cost == F(1, 3)+low+length/3, "M0 beam and pulses")
            if low == F(2, 3):
                repeated = cost-weight-length
                own_grid = repeated+(length+low/3)/2
                require(cost-weight == -F(2, 9), "M0 separated exact limit")
                require(repeated == F(1, 9) and own_grid == F(1, 18),
                        "M0 independent grids")
    diagonal = 3-2*F(5, 3)
    require(diagonal == length and length/3+length-diagonal == -F(1, 9),
            "M0 signed potential and relative error")
    print("PASS  M0 signed multiplier, flux, common evolution and restart costs")


if __name__ == "__main__":
    documents()
    workflows()
    locators()
    powers()
    l0_powers()
    l1_current()
    l1_powers()
    l2_chord()
    l2_powers()
    l3_projection()
    l3_powers()
    l4_fixed()
    l4_trace()
    l5_observation()
    l6_recovery()
    l6_observation()
    l7_count()
    l8_commutation()
    l8_powers()
    l9_cutoff()
    l10_limits()
    l11_physical()
    l12_composition()
    l13_frame()
    l14_source()
    l15_translations()
    l16_current()
    l17_reconstruction()
    l18_chords()
    l19_propagation()
    l20_rays()
    l21_fixed()
    l22_error()
    l23_dispersion()
    l24_transfer()
    l25_counting()
    l26_higher()
    l27_construction()
    l28_jacobi()
    l29_comparison()
    l30_balls()
    l31_completion()
    l32_uniqueness()
    l33_local()
    l34_assembly()
    l35_flow()
    l36_composition()
    l37_overview()
    l38_stability()
    l39_physical()
    l40_tame()
    publication()
    l43_sources()
    l44_reconstruction()
    l45_propagation()
    l46_rays()
    l47_operators()
    l48_waves()
    l49_dispersion()
    l50_transfer()
    l51_partition()
    l52_integer()
    l53_comparison()
    l54_completion()
    l55_short()
    l56_cones()
    l57_assembly()
    l58_flow()
    l59_audit()
    publication_review()
    m0_b2_dilates()
    m0_d_cubes()
    m0_b2_overlap()
    m0_d_annuli()
    m0_b2_angular()
    m0_d_matched()
    m0_b2_radial()
    m0_b2_selection()
    m0_d102_separation()
    m0_d98_growth()
    m0_graph_pulses()
    m0_adjacent_force()
    m0_b2_refocusing()
    m0_adjacent_momentum()
    m0_transported_momentum()
    m0_displaced_cones()
    m0_opposite_rows()
    m0_centered()
    m0_exterior()
    m0_restricted_variations()
    m0_screen_momentum()
    m0_moving_primitive()
    m0_ball_incidence()
    m0_transverse_component()
    m0_signed_cut()
    m0_stationary_tail()
    m0_directional_average()
    m0_hessian_pulses()
    m0_input_cutoff()
    m0_selected_cut()
    m0_prefix_tail()
    m0_asymmetric()
    m0_distance()
    m0_matched_sectors()
    m0_oriented_cut()
    m0_joint_energy()
    m0_mixed_work()
    m0_signed_work()
    m0_full_width()
    m0_transverse_energy()
    m0_cap_products()
    m0_output_shears()
    m0_variation()
    m0_chain()
    m0_output()
    m0_geometric()
    m0_mixed()
    m0_cascade()
    m0_joint()
    m0_transition()
    m0_alternating()
    m0_adaptive()
    m0_shear()
    m0_patches()
    m0_phase()
    m0_slope()
    m0_products()
    m0_forcing()
    print("Only local consistency and arithmetic were tested.")
