#!/usr/bin/env python3
"""Audit 3+1 graph-wave exponents with exact arithmetic.

Assume O(λ^α) windows, |I| and X_I=∫_I B_σ² at most λ^(−α), M=λ^β.
Use the local Strichartz powers and matching frequency envelopes when
summing windows. These counts omit logarithmic factors.
"""
import argparse
from fractions import Fraction as F
from itertools import product
from math import ceil, comb


def rational(value):
    try:
        return F(value)
    except (ValueError, ZeroDivisionError) as err:
        raise argparse.ArgumentTypeError("expected a finite rational, e.g. 1/3") from err


def cost(p, q, alpha):
    """Derivative cost on the wave-admissible boundary after interval summation."""
    if p < 2 or q < 2 or 1/p + 1/q != F(1, 2):
        raise ValueError("expected 1/p + 1/q = 1/2 with p,q ≥ 2")
    return F(3, 2) - 1/p - 3/q + alpha/p


def balanced(sigma):
    """S1-01 (A2), returning the window and cutoff exponents."""
    return (1-sigma)/(1+sigma), 1/(1+sigma)


def powers(s, alpha, beta, sigma=F(1, 2)):
    return {
        "Θ concentration in L∞": F(7, 2) - s,
        "curvature in L² on a slice or a null sheet": F(11, 2) - 2*s,
        "Ric_LL integrated on a single ray": 6 - 2*s,
        "M^(2−2σ) |I| X_I (low frequency geometry)": (2-2*sigma)*beta - 2*alpha,
        "λ M^(−2σ) X_I (phase defect)": 1 - 2*sigma*beta - alpha,
        "packet width (|I|/λ)^(1/2) in units of M⁻¹": beta - (1 + alpha)/2,
        "B via near (2,∞), before positive losses": F(5, 2) + alpha/2 - s,
        "Θ in L_t^(10/3) L_x^5": cost(F(10, 3), F(5), alpha) - (s - 2),
        "Jacobi field in L_t^5 L_x^(10/3)": cost(F(5), F(10, 3), alpha) - F(1, 2),
    }


def endpoint_powers(alpha, beta, sigma):
    """S1-01. All powers here, including the eighth-order error, use λ."""
    return {
        "A7 transport M^(1−2σ) X_I": (1-2*sigma)*beta - alpha,
        "I2 remainder (λ/M)³ M⁻²": 3-5*beta,
        "S5 old angular bound relative to √(τ/λ)": F(1, 2) - F(3, 4)*beta,
        "A9 segment bound relative to √(τ/λ)": (1-2*sigma*beta-alpha)/2,
        "A12 Θ in L³_t L⁶_x": cost(F(3), F(6), alpha) - F(3, 4),
    }


def verify_lattice(check):
    """A12-01. Fixed graph orders, independent of the selected slab exponents."""
    # D6–D8. Low and high terms, then interpolation between cell sums.
    slope, half_dim = F(7, 4), F(3, 2)
    for order in (slope, F(2), F(13, 4)):
        for width in (F(1), F(5, 4), F(3)):  # delta = R^width in E1
            height = width*(order-F(1, 2))-1
            check(height+(width-1)*(half_dim-order-1), order-half_dim)
            check(-F(1, 2)+width*(order-1), order-half_dim+(width-1)*(order-1))
    for cells in (2, 3, 4):
        weight = F(4, cells)-1
        check(-weight/2+(1-weight)*(slope-half_dim), 1-F(3, cells))
    # S1, S5. Low physical outputs use the smaller of the two spatial norms.
    for gamma in (F(0), F(1, 4), F(1, 2), F(1), half_dim):
        for a in (F(0), F(1, 696), F(11, 18), slope):
            for J, j, k in product((0, 5, 16), (0, 3, 9), (0, 3, 7, 19)):
                m = k-J
                power = a*(k-j-J)-4*abs(max(m, 0)-j)+gamma*min(m, 0)
                if m <= 0:
                    check(power, (a+gamma)*m-(4+a)*j)
                else:
                    check(power, a*(m-j)-4*abs(m-j))
                check(power <= min(a*(m-j), -(4-a)*(m-j)), True)
    # Z2. Equal-length bursts cost K^(-1/p) in each output, K = 1+J.
    for inv_p, inv_d, loss in ((F(0), F(1, 2), F(1, 2)), (F(1, 3), F(1), F(2, 3)),
                               (F(1, 2), F(1, 2), F(0)), (F(1, 2), F(0), F(0))):
        check(max(0, inv_d-inv_p), loss)
    # B5–B7. Decay after interpolation to time exponent 4 and crossover scales.
    decay_u, decay_v = F(73, 116), F(1, 348)
    slice_u, slice_v = slope-half_dim, slope-1-3*(F(1, 2)-F(1, 6))
    fourth_u = (decay_u+slice_u)/2
    fourth_v = (3*decay_v+slice_v)/4
    check((fourth_u, fourth_v), (F(51, 116), -F(7, 116)))
    scale = F(3, 4)/(decay_u-fourth_u)
    log_scale = F(1, 4)/(decay_u-fourth_u)
    check((scale, log_scale), (F(87, 22), F(29, 22)))
    check(F(1, 4)/(decay_v-fourth_v), scale)
    # Independent check from P2–P3. Each pulse has unit-chart length comparable to R³.
    check((2*(decay_u-slice_u), 3*(decay_v-slice_v)), (1/log_scale, 3/scale))
    sigma = F(11, 18)
    radius_u = -sigma+scale*(decay_u-sigma)
    log_u = F(1, 2)-log_scale*(decay_u-sigma)
    check((radius_u, log_u), (half_dim-sigma-scale*(sigma-slice_u),
                              log_scale*(sigma-slice_u)))
    check((radius_u, log_u), (-F(427, 792), F(377, 792)))
    for nu in (F(0), F(1, 696)):
        radius_v = -F(1, 6)-nu+scale*(decay_v-nu)
        check(radius_v, F(5, 6)-nu-scale*(nu-slice_v))
        check(radius_v, -F(41, 264)-(1+scale)*nu)


def verify_patching(check):
    """A13-01. Constants, common radius and summation at the two moduli."""
    # B5. The segment Jacobian is bounded on each half after exchange.
    half_integral = ((1-F(1, 2))**(-2)-1)/2
    check(6**2*half_integral, 54)
    # C2, E3. Unit charts, three space dimensions, one differentiated slope.
    s, half_dim = F(7, 4), F(3, 2)
    check(1/(s-half_dim), 4)
    for order in (s, F(2), F(13, 4)):
        factor = half_dim-order
        check(-1+half_dim-(order-1), factor)
        check((factor-F(1, 2), factor+order-half_dim), (1-order, 0))
    # M2–M5. Compare the powers of z and L_z on both sides of each split.
    alpha, gamma = F(73, 116), F(1, 348)
    for sigma in (F(1, 2), F(11, 18)):
        split = 1/(alpha+half_dim)  # 2^j ~ (sqrt(L_z)/z)^split
        theta = (alpha-sigma)*split
        low = (1-(sigma+half_dim)*split, (sigma+half_dim)*split/2)
        high = (theta, F(1, 2)-(alpha-sigma)*split/2)
        check(low, high)
        if sigma == F(11, 18):
            check(theta, F(1, 117))
    check(1-2*alpha/3, s/3-gamma)
    for nu in (F(0), F(1, 696)):
        low = F(1, 3)-(1-2*alpha/3+nu)/s  # 2^j ~ (z L_z)^(-1/s)
        check(low, (gamma-nu)/s)
    check((gamma/s, 1-(half_dim+F(1, 8))/s), (F(1, 609), F(1, 14)))
    # T3. Concentration of the slope of a rescaled compact height.
    amplitude = 1-F(5, 4)
    check((amplitude+s-half_dim, amplitude-half_dim, amplitude+F(1, 8)),
          (0, -s, -s/14))


def verify_physical_tail(check):
    """A14-01. Frame, scaled jets, two output kernels and concentration."""
    s, half_dim = F(7, 4), F(3, 2)
    sigma, gamma, omega = F(11, 18), F(1, 696), F(1, 8)
    # B3–B7 and V7. L^6 to L^infinity costs 1/2 derivative.
    check(half_dim/3-sigma, -F(1, 9))
    check(1-F(1, 2)-F(1, 3), F(1, 6))
    check(1+(2-s)/gamma, 175)
    for m in (1, 2, 3, 4, 9, 64):
        high = 200*(m+1)
        check(1-175*m/(high-s) > F(1, 8), True)
        check(2*(1-F(m+4, high))-1 >= F(1, 2), True)
        for a in range(m+1):
            theta = a/(high-s)
            check(a-gamma*(1-theta)+(2-high)*theta, -gamma*(1-175*theta))
            # C5. With R=2^-j and Lambda=R 2^i, the lattice cost cancels.
            for i, j in ((3, 0), (8, 7), (27, 3)):
                check(-j*(half_dim-a)+(i-j)*a+j*half_dim, i*a)
    # T2 and R3–R5. Compare the weighted powers before and after factoring.
    check((s-half_dim-omega, s+1-omega), (omega, F(21, 8)))
    for order in (s, F(2), F(33, 16), F(13, 4)):
        m, r = int(2*order)+2, order-1
        check(r > omega and F(m-1, 2) > r, True)
        for i, k in product((1, 6, 13), (0, 1, 6, 8, 15)):
            d = k-i
            for b in (0, 1):
                jet = b*i-(m-b)*max(d, 0)
                check(jet+k*(order-b)-order*i, min((order-b)*d, -(m-order)*d))
            error = i-omega*min(k, i)
            if d > 0:
                error = (error+i-(m-1)*d)/2
            power = error+r*k-(order-omega/2)*i
            check(power, (r-omega)*d-omega*i/2 if d <= 0 else (r-F(m-1, 2))*d)
            # E5. One time derivative of the second form before integration.
            time_jet = 2*i-(m-2)*max(d, 0)
            check(time_jet+r*k-(order+1)*i, min(r*d, -(m-order-1)*d))
    # E1–E2. Ratios to R^(-3/2) times the physical slope L^2.
    check((1-F(5, 4)+s, -F(5, 4)+s), (F(3, 2), F(1, 2)))


def verify_negative_energy(check):
    """A15-01. Check strict gains, both kernel powers and the low-output tests."""
    s, half_dim, ceiling = F(7, 4), F(3, 2), F(73, 116)
    check((1-half_dim/s, 2*(1-F(4, 16))-1), (F(1, 7), F(1, 2)))
    # F4–F6. At the limiting sigma, kappa_b - b vanishes at b=1/44.
    for b in (F(0), F(1, 88), F(1, 44), F(1, 30), F(1, 5)):
        theta = (1-2*b)/3
        inv_p, inv_r = (1+b)/3, (1-2*b)/6
        check(((1-theta)/2, inv_p+inv_r, (1+theta)/2 <= F(2, 3)),
              (inv_p, F(1, 2), True))
        high = 1-s+theta*(s-ceiling)
        gain = -(high+1-ceiling)
        check((gain, gain > b, gain == b),
              (F(1, 174)+F(65, 87)*b, b < F(1, 44), b == F(1, 44)))
    # T3–T5. Include the ball and verify the two distinct endpoint losses.
    e = F(1, 88)
    for a in (-1-e, -1, -F(3, 4), 0, e):
        check((1+e+a > 0, e-a > 0), (a != -1-e, a != e))
        for k, j in product((0, 1, 7), repeat=2):
            wave = (1+e)*k-j-e*j if k < j else e*(j-k)
            check(wave+a*(k-j), min((1+e+a)*(k-j), (a-e)*(k-j)))
    # G3. High-high at low output and a low input on a high coefficient.
    for a in (-F(3, 4), -F(1, 2), 0, F(5, 4)):
        check((s-1+a >= 0, half_dim-a >= F(1, 4)), (True, True))
        check(half_dim-(s-1+a)+a-1, -F(1, 4))
        check(a-1-s+F(5, 2)-a, -F(1, 4))
    # E2–E6. Powers for h, the tested initial acceleration and both ratios.
    amp = -F(1, 4)
    h = amp-half_dim
    acceleration = 2*amp+1-3
    check((h, acceleration, 2+h), (-s, 1+2*h, F(1, 4)))
    for a in (-s, -1-e, -1, -F(3, 4), F(3, 4)):
        check((acceleration-h-a, acceleration-1-h-a), (-F(3, 4)-a, -s-a))


def verify_normal_variation(check):
    """A16-01. Physical reconstruction, commutator gaps and terminal summation."""
    s, r, gamma, eps = F(7, 4), F(3, 4), F(25, 16), F(1, 128)
    sigma = F(11, 18)
    alpha, _ = balanced(sigma)
    omega, r0 = 1-sigma, r-eps
    # S1–S6. inv_v is the reciprocal spatial exponent.
    for p, inv_v, power in ((3, F(1, 6), F(65, 87)), (2, F(0), 1+F(7, 58))):
        gain = 3*(F(1, 2)-inv_v)
        check(gain-F(1, p)+alpha/p, power)
        for J, k in product((0, 4, 11), (0, 1, 4, 9, 15)):
            m = k-J
            synthesized = J*(gain-F(1, p))+gain*min(m, 0)+power*max(m, 0)
            claimed = power*k-J*alpha/p
            check(synthesized-claimed, (gain-power)*min(m, 0))
            check(synthesized <= claimed, True)
    check(F(65, 87)-1+3*(F(1, 6)-F(1, 10)), -F(23, 435))
    # F1 and F4. The time gap and the spare exponent for Z.
    check((1-F(3, 5)-F(1, 3), F(6, 5)*F(73, 116)-F(3, 5)), (F(1, 15), F(9, 58)))
    check(omega-(1+alpha/2-r0), F(19, 1044)-eps)
    check((F(3, 2)-sigma < 1+alpha/2, omega > 1+alpha/2-r0), (True, True))
    # P5 and N4–N7. The time coefficient of the scalar operator is constant.
    check((r0 > omega, r0+1 > gamma, r-s+1+omega), (True, True, omega))
    check((s-gamma, s-gamma+F(1, 4)), (F(3, 16), F(7, 16)))
    check((r+omega-s, r+omega-sigma, omega-sigma), (-sigma, F(19, 36), -F(2, 9)))
    check(r+omega-sigma < 2*omega, True)
    # E3–E5. Every input series needs strict decay before the time integral.
    check(s-gamma+F(1, 4)-omega-eps, F(47, 1152))
    powers = (2*omega+r-1-r0, 2*omega-1, omega-sigma+r-r0, omega-sigma)
    check(max(powers), -F(2, 9)+eps)
    # T4–T5. Weighted contributions for the low data and the free part.
    for j, k in product((0, 1, 4, 14), repeat=2):
        if j <= k:
            check(s*j-s*k, -s*(k-j))
        else:
            check(s*j-j-j+(1-r)*k, -(1-r)*(j-k))
        check((1+r0-s)*k, -eps*k)
    # Q1–Q2. Powers of the ratios for smooth tilted and concentrated data.
    for a in (-s-1, -s, r, r+eps, s, s+1):
        check((a-s+1-max(0, a-s) > 0, -s-a > 0), (a > r, a < -s))


def verify_vertical_tails(check):
    """A17-01. Output powers, negative energy and tests of differentiability."""
    s, r, gamma = F(7, 4), F(3, 4), F(25, 16)
    sigma, omega, half_dim = F(11, 18), F(7, 18), F(3, 2)
    # H2, H4–H5. High inputs, then the supported factors with high coefficients.
    high = (2*omega-1, omega-sigma, omega-sigma+gamma-s,
            gamma-s-F(1, 4), 2*(gamma-s))
    low = (r-s+half_dim-r, r-s+1+omega-sigma, r-s+2*omega, omega-sigma)
    check((max(high), max(low), r-s+omega), (-F(2, 9), -F(2, 9), -sigma))
    check((1-r, half_dim-s, 1-r > -max(high)), (F(1, 4), -F(1, 4), True))
    # C3, C6–C7. L^4 twice, negative multiplier and interpolation.
    check((2*(F(1, 2)-r/3), F(1, 3)+F(1, 2)), (F(1, 2), F(5, 6)))
    check((half_dim-1+1-s, half_dim+1-1-s), (-F(1, 4), -F(1, 4)))
    for a in (F(-1), -F(1, 4), F(0), F(1, 2), r):
        weight = (r-a)/(r+1)
        check((r*(1-weight)-weight, 0 <= weight <= 1), (a, True))
    # R1a and R4. Convolution of the two tails and the three commutator terms.
    for i, j in product((0, 1, 3, 17, 31), repeat=2):
        if i <= j:
            check((half_dim+1-s)*i-r*j, -r*(j-i))
            for k in (j, j+1, j+12):
                check(i-j-(1-r)*(k-j), -(1-r)*(k-i)-r*(j-i))
        else:
            check(((1-s)*i+(half_dim-r)*j, j+(half_dim-r-s)*i),
                  (-r*(i-j), j-i))
    # Q1–Q3. Each tilt derivative on the carrier costs one power.
    check((1-s, 2-s, 2*(half_dim-r)-half_dim), (-r, 1-r, 0))


def verify_second_variation(check):
    """A18-01. Waves, differentiated fields, source tails and tilted packets."""
    s, r, alpha = F(7, 4), F(3, 4), -F(1, 4)
    sigma, omega = F(11, 18), F(7, 18)
    # W1–W4 and V4–V7. The last two powers include one full derivative of E.
    theta = F(13, 21)
    check(((1-theta)/2, theta/2, -(1-theta)*r+theta*omega),
          (F(4, 21), F(13, 42), -F(17, 378)))
    check((omega-F(1, 2), r-omega, r-omega-1), (-F(1, 9), F(13, 36), -F(23, 36)))
    check((omega-sigma, 1-r-sigma, F(1, 3)+omega-r),
          (-F(2, 9), omega-r, -F(1, 36)))
    check((-s+r <= -r, -s+omega+r <= omega-r), (True, True))
    for order in (s, r):
        check((order > 0, order-2 < 0), (True, True))
    # E2, E5–E7 and L1. Sobolev exponents in space and the strict output gap.
    half = F(1, 2)
    inv_p = (1-theta)/2
    check((3*half+alpha, 3*half-s), (F(5, 4), -F(1, 4)))
    triple = 3*(half-3*inv_p)
    mixed = 3*(half-(half-F(1, 9)+inv_p))
    check((triple, mixed, mixed-alpha), (-F(3, 14), -F(5, 21), F(1, 84)))
    check(F(4, 3)-r-3*inv_p, F(1, 84))
    check(F(4, 3)-r-3*F(7, 36), 0)
    # P1–P4. Volume square root, residual interpolation and rescaled tilt error.
    amplitude = 1-s
    residual = 2*amplitude+1-1-1
    h4 = amplitude+4-1
    h1 = F(3, 4)*residual+h4/4
    sup = F(3, 5)*residual+F(2, 5)*h4
    check((residual, h4, h1, sup), (-F(5, 2), F(9, 4), -F(21, 16), -F(3, 5)))
    error = max(residual+1, 1+amplitude+h1, 2+amplitude+residual)
    check((error, error-amplitude, 2*(1+amplitude)-1),
          (-F(17, 16), -F(5, 16), -F(1, 2)))
    # L5–L6 and Q1–Q3. Order interpolation and the second tilt derivative.
    for order in (alpha, F(0), F(1, 2), r):
        weight = r-order
        check((weight*alpha+(1-weight)*r, 1+weight), (order, s-order))
    check(2-s+alpha, 0)


def verify():
    # Values in insertion order. A positive cost minus budget is a loss.
    def check(actual, expected):
        if actual != expected:
            raise AssertionError((actual, expected))
    s = F(11, 4)
    check(tuple(powers(s, F(1, 3), F(2, 3)).values()),
          (F(3, 4), 0, F(1, 2), 0, 0, 0, -F(1, 12), -F(1, 20), -F(1, 30)))
    check(tuple(powers(s, F(1, 2), F(2, 3)).values())[-3:], (0, 0, 0))
    check(2/F(10, 3) + 2/F(5), 1)  # Jacobi quartic Hölder in t
    check(2/F(5) + 2/F(10, 3), 1)  # and in x
    # O1-01, fixed scale M = λ^(2/3). The first three tests use powers of M.
    check(F(5, 2) - F(19, 20)*F(11, 4), -F(9, 80))  # P5, power of d/M
    check(3*F(1, 2) - 8*F(1, 4), -F(1, 2))  # I2, Schur remainder
    check(1 - F(5, 4), -F(1, 4))  # spatial size of M h
    check(F(3, 2) - F(5, 4), F(1, 4))  # E3, spatial output Bernstein
    check(2*(-F(1, 4) + F(1, 6)), -F(1, 6))  # E4, summable squared power
    check(9 - 4 - 3*F(3, 2), F(1, 2))  # R2, power of the profile dilation
    # S1-01. The profiles for a new step are used only below the preceding ceiling.
    ceiling = None
    for sigma, a, b, theta in (
        (F(1, 2), F(1, 3), F(2, 3), F(1, 36)),
        (F(4, 7), F(3, 11), F(7, 11), F(1, 132)),
        (F(11, 18), F(7, 29), F(18, 29), -F(1, 348)),
    ):
        check(balanced(sigma), (a, b))
        check(tuple(powers(s, a, b, sigma).values())[3:6], (0, 0, 0))
        transport, remainder, old, new, exponent = endpoint_powers(a, b, sigma).values()
        check((transport, remainder, old, new, exponent),
              (-sigma*b, (3*sigma-2)*b, (sigma/2-F(1, 4))*b, 0, theta))
        high_product = F(3, 2) + (1-F(7, 4)) + (1-sigma)  # A3 high inputs
        check(high_product - (2-sigma), -F(1, 4))
        if ceiling is not None:
            check(sigma < ceiling, True)
        ceiling = F(3, 4) - a/2
    check(ceiling, F(73, 116))
    check(F(2, 3)*F(1, 4) - F(1, 3)*F(3, 4), -F(1, 12))  # A11 errors
    # H1-01 (3), (6). Check both sides of the increment kernel and the Besov gap.
    r, top = s-1, 3
    for gap, expected in ((-4, -7), (0, 0), (4, -5)):
        check(min(r*gap, -(top-r)*gap), expected)
    check(ceiling - F(11, 18), F(19, 1044))
    # L3-01 (E1), (E4). These powers are in R, the physical patch radius.
    half_dim = F(3, 2)
    check((r-half_dim, 1-half_dim, s-half_dim), (F(1, 4), -F(1, 2), F(5, 4)))
    check((2+2-2*r, 2-2*r), (F(1, 2), -F(3, 2)))  # radial integrands at zero
    # (E5)-(E7). A block j in the chart corresponds to k=j+J for R=2^(-J).
    for weight in (r, r-1, F(11, 18), F(1, 696)):
        for J in (0, 3, 11):
            for j in (0, 2, 8):
                for k in (0, j+J, j+J+5):
                    gap = k-j-J
                    check(weight*(k-j) + min(0, -4*gap),
                          weight*J + min(weight*gap, -(4-weight)*gap))
    check(half_dim-r-F(1, 2), 1-r)  # slope increment, low input term
    check(-1+half_dim-(r-1), half_dim-r)  # one physical derivative
    check(F(1, 2)-F(11, 18), -F(1, 9))  # slope in L² L∞
    check(-1+F(1, 3)+F(3, 6)-F(1, 696), -F(1, 6)-F(1, 696))  # Θ in L³ L⁶
    check(F(1, 348)-F(1, 696), F(1, 696))  # remaining block decay in (12)
    # A0-01 (P5), (P6), (P10). The pair sum stops at d/M ≲ M^σ.
    gamma = F(1, 5)
    pair_growth = F(5, 2) - (1-gamma)*s
    check((3-16*gamma, pair_growth), (-F(1, 5), F(3, 10)))
    for sigma, pair, schur in (
        (F(1, 2), -F(1, 10), -F(1, 2)),
        (F(4, 7), -F(11, 140), -F(2, 7)),
        (F(11, 18), -F(1, 15), -F(1, 6)),
        (F(2, 3), -F(1, 20), 0),
    ):
        check((-F(1, 4)+sigma*pair_growth, 3*sigma-8*F(1, 4)), (pair, schur))
    # A0-01-tests. Powers in M for the band-edge packet and continuous cusp.
    lam, eps = F(3, 2), -F(1, 8)
    tau = eps-F(1, 4)
    phase = lam+tau-1
    radius = -1-F(3, 4)*phase
    check((phase, lam+tau+radius, lam+tau+1+2*radius),
          (F(1, 8), F(1, 32), -F(1, 16)))
    check((tau/8, eps/2), (-F(3, 64), -F(1, 16)))
    # A1-01 (G3)–(G8). For d=λ^(-time_power), compare γ² to (λd)^(-1).
    for sigma in (F(1, 2), F(4, 7), F(11, 18), F(2, 3)):
        alpha, beta = balanced(sigma)
        for time_power in (alpha, beta, F(1)):
            gamma_squared = -2*sigma*beta-alpha+time_power
            check(gamma_squared, time_power-1)
        # A1-01-tests. The area ratio for the value-only example is in M.
        check((1+sigma)-1-2*F(1, 4), sigma-F(1, 2))
        check(2*sigma-1-4*F(1, 4) < sigma-1, True)
    # (5)–(6) and (T1). Frequency and aperture powers on a single cap.
    mix = F(2, 3)
    check(((1-mix)/2+mix, (1-mix)/2), (F(5, 6), F(1, 6)))
    time_in = 1/F(3, 2)
    check((2*mix, time_in-(1-mix)), (F(4, 3), F(1, 3)))
    amplitude = (F(3, 2), F(1))
    volume = (-3, -2)
    packet = tuple(a+v/F(6) for a, v in zip(amplitude, volume))
    check(packet, (1, F(2, 3)))
    check((packet[0]-packet[1]/2, F(1, 3)-packet[1]/2), (F(2, 3), 0))
    # A2-01 (R8) output tails and (8)–(9) translation weights, gap = j-k.
    for gap in (-5, 0, 5):
        for b in (F(7, 4), F(5, 4), F(1)):
            check(b*gap+min(0, -2*gap), min(b*gap, -(2-b)*gap))
        check(F(3, 4)*gap+min(0, -gap),
              F(3, 4)*gap if gap <= 0 else -F(1, 4)*gap)
    # (T3)–(T4) on length μ⁻¹, slope amplitude a factored out.
    slope, besov, duration = F(7, 4), F(1, 2), -1
    source = 2
    check(source+duration+F(3, 4), slope+2*besov+duration)
    check(source+1-(slope+2*besov), F(1, 4))
    # (T6) high input, two spatial derivatives of a normalized height.
    check(2-F(11, 4)+F(3, 4), 0)
    # A3-01 (C9). For η=2^(-d), split the time translation sum at k-j=d.
    component = F(3, 4)
    for d in (5, 11, 23):
        for gap in (-2*d, -d-1, -d, -d+1, 0, d):
            offset = gap+d
            check(component*gap+min(0, -offset),
                  -component*d+min(component*offset, -(1-component)*offset))
    # (T7)–(T8) and (S1). Powers of r, with the source in H^(1/2).
    transfer = component+F(1, 2)
    check((transfer, 1+F(1, 2)-transfer), (F(5, 4), F(1, 4)))
    check(1+F(1, 2)-1, F(1, 2))  # r times the time average from L¹ to L²
    # (E3). The second height in f_M has amplitude M^(-3/2).
    high = -F(3, 2)
    check((high+1+F(1, 2), high+2), (0, F(1, 2)))  # B and the full frame derivative
    # A4-01 (W9), (W17), (G4)–(G5). Keep the forcing fraction separate from λ.
    for p, exponent, contraction in ((2, F(1, 4), F(1, 2)), (3, -F(1, 12), F(2, 3))):
        check(1-F(1, p), contraction)  # κ₀ times the 1/p power of the piece count
        check(F(3, p)-F(1, p)-component, exponent)  # short-time Bernstein
        check(F(2, p)-component, exponent)  # observed wave norm
    error_inf = F(3, 2)-transfer
    check((error_inf, mix*error_inf-(1-mix)*component), (F(1, 4), -F(1, 12)))
    product_inf = 3*(1-F(3, 4))-F(1, 2)  # half moment of the L^(4/3) kernel
    check((product_inf, mix*product_inf-(1-mix)), (F(1, 4), -F(1, 6)))
    # A5-01 (S2)–(S4). Cut piecewise constant densities by time plus mass.
    budget = F(1, 32)
    for count, mass, expected in ((17, budget, 2), (1, 31*budget, 32)):
        for width in (budget/128, budget/2**30):
            pulse = [(budget/(2*count)-width, F(0)), (width, mass/count)]
            pieces = []
            elapsed, used = F(0), F(0)
            for duration, charge in pulse*count:
                rate = charge/duration
                while duration:
                    step = min(duration, (budget-elapsed-used)/(1+rate))
                    elapsed += step
                    used += step*rate
                    duration -= step
                    if elapsed+used == budget:
                        pieces.append((elapsed, used))
                        elapsed, used = F(0), F(0)
            if elapsed+used:
                pieces.append((elapsed, used))
            length = budget/2
            check(tuple(map(sum, zip(*pieces))), (length, mass))
            check(max(max(piece) for piece in pieces) <= budget, True)
            check((len(pieces), ceil((length+mass)/budget)), (expected, expected))
    # (R8), (S4)–(S6), (E1)–(E3). Include both finite iteration gaps.
    check(component-1, -F(1, 4))
    check(1-2*component+F(1, 3), -F(1, 6))
    for sigma, target, expected in (
        (F(1, 2), F(4, 7), (F(7, 12), F(1, 84), F(1, 36))),
        (F(4, 7), F(11, 18), (F(27, 44), F(1, 396), F(1, 132))),
        (F(11, 18), F(11, 18), (F(73, 116), F(19, 1044), -F(1, 348))),
        (F(2, 3), F(2, 3), (F(13, 20), -F(1, 60), -F(1, 60))),
    ):
        alpha, _ = balanced(sigma)
        chi = component-alpha/2
        tau = F(1, 12)-alpha/3
        check((chi, chi-target, -tau), expected)
        check((component-chi >= F(1, 10), F(1, 6)-tau >= F(3, 20)), (True, True))
        check(tau, F(2, 3)*chi-F(5, 12))
        check(4*(1+sigma)*(sigma-chi), 4*sigma**2-sigma-1)
        for other in (F(1, 2), F(11, 18), F(2, 3)):
            other_chi = component-balanced(other)[0]/2
            check(chi-other_chi, (sigma-other)/((1+sigma)*(1+other)))
    # A6-01 (E2)–(E9). Interpolation and complementary high fractions.
    for order in range(2, 10):
        for low, high in product((0, F(1, 6)), (F(1, 2), F(1, 6))):
            inv_p = [low+(high-low)*F(j, order) for j in range(order+1)]
            for j in range(1, order):
                check(inv_p[j-1]+inv_p[j+1], 2*inv_p[j])
        for k in range(1, order+1):
            fractions = (F(k-1, order-1), F(order-k, order-1))
            check((sum(fractions), sum(fractions)/2), (1, F(1, 2)))
    # (T2)–(T4). Powers in lambda for the concentrated slope.
    amp = -F(1, 4)
    check((amp+r-half_dim, amp+3-half_dim), (0, F(5, 4)))
    for order in (1, 3, 7):
        energy = 2*amp+2*order-3
        signed = 3*amp+2*order-2
        check((signed-energy, signed-energy-(2*amp+1)), (F(3, 4), F(1, 4)))
    # (L5), (L8), (H2)–(H3). Powers in R, or in mu for the last two tails.
    check((1-3, 0-3, half_dim-3, 1-half_dim), (-2, -3, -F(3, 2), -F(1, 2)))
    # (T5). At time R^(-t), choose the multiplier value of order (1+sR)^(-1/2).
    for t in (F(0), F(1, 3), F(1), F(2)):
        multiplier = -max(F(0), 1-t)/2
        check(-t+1+multiplier-3, min(-t-2, -t/2-F(5, 2)))
    # A7-01 (J4)–(J8). Check both conversions, including m=2.
    for m in range(2, 13):
        for j in range(1, m):
            inv_p, inv_a = F(j, 2*m), F(j, 2*m-1)
            check(r <= j+half_dim-3*inv_p < m, True)
            check(half_dim <= j+half_dim-3*inv_a < m, True)
            check(3*(inv_a-inv_p), F(3*j, 2*m*(2*m-1)))
            inv_kernel = 1+inv_p-F(j+1, 2*m)
            check((2/inv_kernel < 3, 3*inv_kernel-2), (True, 1-F(3, 2*m)))
        for d in range(2, m+1):
            theta = (m+d*half_dim-half_dim-d*r)/(m-r)
            check((theta, (d-theta)/(1-theta)), (1-F(d-1, 4*m-7), 4*m-6))
        if m > 2:
            for i in range(m-1):
                for j in range(m-1-i):
                    orders = (i, j, m-2-i-j)
                    check(sum(F(a, m-2) for a in orders), 1)
        # (T4)–(T5) and (V2). Coefficients, L² concentration and flat flux.
        k = m-2
        check(2*(2**(k+2)-k-4)+k+3, 2**(k+3)-(k+1)-4)
        check(3*F(5*3**k-2*k-5, 4)+k+2, F(5*3**(k+1)-2*(k+1)-5, 4))
        check(3*amp+m+1-half_dim, 2*(amp+F(1, 2))+amp+m-half_dim)
        check(sum(F(comb(m, j), 2) for j in range(m+1)), 2**(m-1))
    # A8-01 (P3)–(P6). Sum on the actual short interval at lambda*d=1.
    sigma = F(11, 18)
    alpha, _ = balanced(sigma)
    theta = half_dim-2*sigma
    check((alpha, theta, theta-alpha), (F(7, 29), F(5, 18), F(19, 522)))
    for index in (F(1, 2), sigma):
        high = 2*index-half_dim
        check((1+high > 0, high+alpha < 0, 1-(1+high)), (True, True, -high))
        check(theta-high-alpha > -high, True)
    tail = F(1, 12)-alpha/3
    low = F(1, 3)-F(1, 4)
    check((low, tail, theta/3+tail-low), (F(1, 12), F(1, 348), F(19, 1566)))
    check((2*low+F(1, 3), 3*F(1, 6)), (F(1, 2), F(1, 2)))
    # (S1)–(S6). Lambda powers for the graph, Jacobi gradient, product and flux.
    form = 1+amp
    height = F(1, 2)
    check((form-F(1, 2)-F(1, 3), height+1-half_dim), (-low, 0))
    product_power = 2*form+height-half_dim-1
    flux_power = 2*form+height+(height+1)-4
    deformation_power = 1+2*amp+2*(height+1)-4
    check((product_power, flux_power, deformation_power), (2*amp, 2*amp, 2*amp))
    # A9-01 (B3), (L2), (L6). Radius powers on the ball and moving mean.
    check(half_dim-1, F(3, 6))  # gradient L² and mean-zero height L⁶
    check(-half_dim+1+F(3, 6), 0)  # time integral of the mean derivative
    check((2*F(1, 6)+F(1, 6)+F(1, 2), 1-2*F(1, 3)+2*low), (1, F(1, 2)))
    # (T3)–(T4). Ignore the common inverse logarithm.
    data_power = -F(7, 4)
    check((data_power-1+F(11, 4), data_power+F(7, 4)), (0, 0))
    for m in range(5):
        quotient = data_power+m+1
        check((quotient, quotient+1), (m-F(3, 4), m+F(1, 4)))
    # (S1). A scaled velocity with fixed L² tests the time-face error.
    check((height+1-half_dim, height+1+F(7, 4)-half_dim), (0, F(7, 4)))
    # A10-01 (B4)–(B6). Interpolation leaves a strictly negative block power.
    slope, beta, tau = F(7, 4), F(11, 18), F(1, 348)
    check((1-beta-slope, 1-2*beta), (-F(49, 36), -F(2, 9)))
    check(1+(2-slope)/tau, 88)
    for order in range(13):
        H = 100*(order+1)
        for a in range(order+1):
            weight = a/(H-slope)
            power = a-(1-weight)*tau+weight*(2-H)
            check((power, power < 0), (-tau*(1-88*weight), True))
    # (D6), (G7), (T1). Taylor summation, curvature and signed cutoff profiles.
    check(2*(1-F(1, 4))-1, F(1, 2))
    for l in (slope, F(2), F(9, 4), F(21, 4)):
        check(l-slope+half_dim, l-1+slope-1)
        for i in range(6):
            for j in range(i+1):
                check((l-slope)*i+half_dim*j-(l-1)*i-(slope-1)*j, -F(3, 4)*(i-j))
    for v in (F(-2), F(0), F(1, 2), F(1), F(5, 4)):
        pair = (v, 1-v)
        check(sum(pair), 1)
        check(sum(x*x for x in pair) >= F(1, 2), True)
    # (S1)–(S4), (E3). Slope and second form moduli and short time tests.
    check(F(73, 116)-beta, F(19, 1044))
    check(1-F(13, 8)/slope, F(1, 14))
    for sig in (F(73, 116), F(7, 11)):
        gamma = 2*sig/3-F(5, 12)
        check(1-2*sig/3-slope/3, -gamma)
        check(0 < gamma/slope < F(1, 14), True)
    check(((F(3, 4)-beta)/slope, F(1, 12)/slope), (F(5, 63), F(1, 21)))
    # A11-01 (M6)–(M7). Multiplier and interpolation for the energy tangent.
    lower = slope-1
    check((F(1, 5)+F(3, 10), half_dim-3*F(3, 10)), (F(1, 2), F(3, 5)))
    weight = (slope-1)/(slope-lower)
    check((weight*lower+(1-weight)*slope, 1+weight), (1, slope))
    # (T5), (T9), (S3). Spatial test radius, time split and Fourier scaling.
    gap = slope-half_dim
    check((1+(3+1)/gap, 1-(half_dim-lower)), (17, gap))
    check((1-(5-2*slope)/2, -(3-2*slope)/2), (gap, gap))
    # (E2)–(E3). Powers of wavelength and of t, respectively.
    check((-gap+slope-half_dim, -gap-half_dim), (0, -slope))
    exponent = F(13, 2)
    check((exponent-2*(slope+1), exponent-3-2*slope, exponent-6),
          (1, 0, F(1, 2)))
    verify_lattice(check)
    verify_patching(check)
    verify_physical_tail(check)
    verify_negative_energy(check)
    verify_normal_variation(check)
    verify_vertical_tails(check)
    verify_second_variation(check)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--s", type=rational, default=F(11, 4), help="height regularity, default 11/4")
    parser.add_argument("--sigma", type=rational, default=F(1, 2), help="known slope Besov index, default 1/2")
    parser.add_argument("--alpha", type=rational, help="window exponent, default (1−σ)/(1+σ)")
    parser.add_argument("--beta", type=rational, help="cutoff exponent, default 1/(1+σ)")
    args = parser.parse_args()
    s, sigma = args.s, args.sigma
    if not F(1, 2) <= sigma <= F(2, 3):
        parser.error("use σ between 1/2 and 2/3")
    a, b = balanced(sigma)
    if args.alpha is not None:
        a = args.alpha
    if args.beta is not None:
        b = args.beta
    if not (0 <= a <= 1 and 0 <= b <= 1):
        parser.error("use α and β between 0 and 1")
    verify()
    print(f"PASS  fixed reference cases. Selected s={s}, σ={sigma}, α={a}, β={b}.")
    print("Concentration powers use D. Window and estimate powers use λ.")
    print("Positive powers show growth. Zero leaves no room for log losses.")
    for label, power in powers(s, a, b, sigma).items():
        print(f" {str(power):>7}  {label}")
    if s == F(11, 4):
        for label, power in endpoint_powers(a, b, sigma).items():
            print(f" {str(power):>7}  {label}")
        print(f"A12 slope sum requires σ' < {F(3, 4)-a/2} if the slab estimates hold.")
    lo, hi = (1-a)/(2*sigma), min(a/(1-sigma), F(1))
    print(f"Simultaneous nonpositive geometry and defect powers require {lo} ≤ β ≤ {hi}."
          if lo <= hi else "No β gives both nonpositive geometry and defect powers.")
    if s < F(5, 2):
        print("At s < 5/2 the rescaled slopes can grow. Concentration powers are formal.")
    print("The 3D (2,∞) wave estimate fails. The B row is a limiting count only.")
    print("These tests check arithmetic, not the assumed estimates or summability.")


if __name__ == "__main__":
    main()
