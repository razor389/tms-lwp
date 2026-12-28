#!/usr/bin/env python3
"""Exercise local graph identities with exact rational jets. No PDE estimates are tested.

Signature -+++. The height is φ, the optical function is u, and Θ is the
graph second form. g in the code denotes the spacetime metric (bold g).
R(X,Y,U,V) pairs X with the curvature operator [D_U,D_V]Y in coordinates.
"""
import argparse
from fractions import Fraction as F
from itertools import permutations, product
from math import prod
from random import Random

I = range(4)
S = (-1, 1, 1, 1)


def check(label, actual, expected):
    if actual != expected:
        raise AssertionError(f"{label}: got {actual}, expected {expected}")


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def mv(A, x):
    return [dot(row, x) for row in A]


def pair(A, x, y):
    return dot(x, mv(A, y))


def trace(inv, A):
    return sum(inv[i][j] * A[i][j] for i, j in product(I, repeat=2))


def vec(f):
    return [f(i) for i in I]


def mat(f):
    return [vec(lambda j: f(i, j)) for i in I]


def graph(rng):
    # Rational parametrization of q² − m^{-1}(p,p) = 1, q = √Q, p = dφ.
    z = vec(lambda _: F(rng.randint(-3, 3), 11))
    t = sum(S[i] * z[i]**2 for i in I)
    q = (1 + t) / (1 - t)
    p = vec(lambda i: 2 * z[i] / (1 - t))
    r = vec(lambda i: S[i] * p[i])
    check("timelike", q > 0, True)
    check("Q", 1 + dot(p, r), q**2)
    g = mat(lambda i, j: S[i] * (i == j) + p[i] * p[j])
    inv = mat(lambda i, j: S[i] * (i == j) - r[i] * r[j] / q**2)
    frame = mat(lambda i, j: F(i == j) - p[i] * r[j] / (q * (1 + q)))
    for i, j in product(I, repeat=2):
        check("inverse", dot(g[i], inv[j]), int(i == j))
        check("orthonormal frame", pair(g, frame[i], frame[j]), S[i] * (i == j))
    L = vec(lambda i: frame[0][i] + frame[1][i])
    Lbar = vec(lambda i: frame[0][i] - frame[1][i])
    check("null normalization", pair(g, L, Lbar), -2)
    frame_time_equation(frame, inv)
    return p, q, g, inv, L, frame[2:]


def hessian(rng):
    A = mat(lambda i, j: F(rng.randint(-5, 5), 7))
    return mat(lambda i, j: A[min(i, j)][max(i, j)])


def frame_step(old_p, old_q, old_H, p, q, H, Y, dY):
    """F0-01 (5)–(6) for two slopes. Here q and old_q denote square roots of Q."""
    def ambient(v, w):
        return dot(v, w) - 2 * v[0] * w[0]

    def normal(s, root):
        return vec(lambda i: -S[i] * s[i] / root) + [1 / root]

    def diff_normal(s, root, ds, nu):
        dlog = sum(S[i] * s[i] * ds[i] for i in I) / root**2
        raw = vec(lambda i: -S[i] * ds[i] / root) + [F(0)]
        return [a - dlog*b for a, b in zip(raw, nu)]

    def project(v, nu):
        c = ambient(v, nu)
        return [a - c*b for a, b in zip(v, nu)]

    old_nu, nu = normal(old_p, old_q), normal(p, q)
    V = Y + [dot(old_p, Y)]
    V1 = project(V, nu)
    delta = dot(p, Y) - dot(old_p, Y)
    Y1 = vec(lambda i: Y[i] - S[i]*p[i]*delta/q**2)
    check("frame projection", V1, Y1 + [dot(p, Y1)])
    check("signed square", ambient(V1, V1), ambient(V, V) - (delta/q)**2)
    for i in I:
        dV = dY[i] + [dot(old_H[i], Y) + dot(old_p, dY[i])]
        dn = diff_normal(p, q, H[i], nu)
        old_dn = diff_normal(old_p, old_q, old_H[i], old_nu)
        dc = ambient(dV, nu) + ambient(V, dn)
        dV1 = [a - dc*b - ambient(V, nu)*c for a, b, c in zip(dV, nu, dn)]
        A1 = project(dV1, nu)
        propagated = project(project(dV, old_nu), nu)
        rhs = [a - ambient(V, old_dn)*b - ambient(V, nu)*c
               for a, b, c in zip(propagated, project(old_nu, nu), dn)]
        check("projected derivative", A1, rhs)
        horizontal = vec(lambda r: dV1[r] + S[r]*p[r]*dot(H[i], Y1)/q**2)
        check("horizontal connection", A1, horizontal + [dot(p, horizontal)])
        # A14-01 (B4). Compare the graph matrix recursion in every row
        # with the independent ambient derivative above.
        old_u = vec(lambda r: S[r]*old_p[r]/old_q**2)
        u = vec(lambda r: S[r]*p[r]/q**2)
        du = vec(lambda r: S[r]*H[i][r]/q**2 - 2*dot(H[i], u)*u[r])

        def apply_step(column):
            increment = dot(p, column) - dot(old_p, column)
            return vec(lambda r: column[r]-u[r]*increment)

        old_cov = vec(lambda r: dY[i][r]+old_u[r]*dot(old_H[i], Y))
        step_cov, step_u = apply_step(old_cov), apply_step(old_u)
        remainder = vec(lambda r: (u[r]-step_u[r])*dot(old_H[i], Y)
                        - (du[r]+dot(H[i], u)*u[r])*delta)
        check("graph frame recurrence", horizontal,
              vec(lambda r: step_cov[r]+remainder[r]))


def tilted_flux(form):
    """F1-01 (2), in an orthonormal (T, N, e_1, e_2) frame."""
    t, x, z1, z2 = form
    screen = z1*z1 + z2*z2
    signed = -t*t + x*x + screen
    for d in (F(-1, 3), F(1, 3)):
        # The future multiplier is 2T + d N + (2/3)(e_1 - e_2), with |V|=1.
        horizontal = F(2, 3)*(z1 - z2)
        fy = 2*t + d*x + horizontal
        plus = (2+d)*(t+x)**2/2 + (2-d)*screen/2 + (t+x)*horizontal
        minus = (2-d)*(t-x)**2/2 + (2+d)*screen/2 + (t-x)*horizontal
        for stress, good in ((plus, (t+x)**2+screen), (minus, (t-x)**2+screen)):
            check("tilted null coercivity", good <= 2*stress <= 3*good, True)
        check("radial variation", fy*x - d*signed/2, (plus-minus)/2)
        for sigma, r in ((F(5, 4), F(1)), (F(1), F(1)), (F(1), F(5, 4))):
            defect = r*r - sigma*sigma
            direct = fy*(sigma*t + r*x) - (-2*sigma + d*r)*signed/2
            check("tilted optical flux", direct,
                  (sigma+r)*plus/2 - defect*minus/(2*(sigma+r)))
            if t+x == 0 and screen == 0:
                check("pure transverse defect", direct, -(2-d)*defect*(t-x)**2/(4*(sigma+r)))


def weighted_current(g, inv, dg, dinv, dlogq, G, form, df, Y, dY, dv):
    """Compare the coordinate density derivative to F1-01 (3)–(4) at one jet."""
    up = mv(inv, form)
    signed = dot(form, up)
    stress = mat(lambda i, j: form[i]*form[j] - g[i][j]*signed/2)
    sy = mv(stress, Y)
    J = [-x for x in mv(inv, sy)]
    # At a point the values W(v), W'(v) can be chosen independently.
    weight, slope = F(3, 7), F(5, 4)
    density = slope*dot(dv, J) + weight*dot(dlogq, J)
    for a in I:
        dsigned = pair(dinv[a], form, form) + 2*dot(df[a], up)
        ds = mat(lambda i, j: df[a][i]*form[j] + form[i]*df[a][j]
                 - (dg[a][i][j]*signed + g[i][j]*dsigned)/2)
        density -= weight*(dot(dinv[a][a], sy) + pair(ds, inv[a], Y)
                           + pair(stress, inv[a], dY[a]))
    curl = mat(lambda i, j: df[i][j] - df[j][i])
    div = trace(inv, df)  # contracted Christoffel symbols vanish in graph coordinates
    DY = mat(lambda i, j: dY[i][j] + dot(G[j][i], Y))
    pi = mat(lambda i, j: dot(g[j], DY[i]) + dot(g[i], DY[j]))
    deformation = sum(stress[i][j]*pair(pi, inv[i], inv[j]) for i, j in product(I, repeat=2))
    div_current = -div*dot(form, Y) - pair(curl, up, Y) - deformation/2
    check("weighted current density", density,
          weight*div_current - slope*pair(stress, Y, mv(inv, dv)))
    check("time boundary per unit lapse", J[0], dot(sy, [-x for x in inv[0]]))
    source = (div - sum(inv[0][i]*curl[0][i] for i in range(1, 4)))/inv[0][0]
    spatial = sum(2*inv[0][i]*df[i][0] + sum(inv[i][j]*df[i][j] for j in range(1, 4))
                  for i in range(1, 4))
    check("solved divergence", df[0][0] + spatial/inv[0][0], source)


def det4(matrix):
    return sum((-1)**sum(i < j and perm[i] > perm[j] for i, j in product(I, repeat=2))
               * prod(matrix[i][perm[i]] for i in I) for perm in permutations(I))


def frozen_transfer(p, q, inv, second, chord, vertical):
    """F2-01 (T3), (T6). Rows store the four frozen frame vectors."""
    frame = mat(lambda a, i: F(a == i) - p[a]*S[i]*p[i]/(q*(1+q)))
    check("frozen density", abs(det4(frame))*q, 1)

    # Tangential coordinates of an arbitrary ambient chord, then its horizontal part.
    ambient = vec(lambda a: S[a]*(sum(S[i]*frame[a][i]*chord[i] for i in I)
                                   + dot(p, frame[a])*vertical))
    projected = vec(lambda i: sum(frame[a][i]*ambient[a] for a in I))
    residual = vertical - dot(p, chord)
    check("frozen chord", projected, vec(lambda i: chord[i] + mv(inv, p)[i]*residual))
    for a in I:
        # second[d] is the symmetric coordinate Hessian of a scalar component f_d.
        divergence = sum(S[d]*pair(second[d], frame[a], frame[d]) for d in I)
        curl = sum(S[d]*(pair(second[a], frame[d], frame[d])
                         - pair(second[d], frame[d], frame[a])) for d in I)
        check("frozen scalar wave", divergence + curl, trace(inv, second[a]))


def frame_frequency(g, inv, dinv, G, Y, dY, L):
    """Use both roots at one spatial frequency in the F2-01 symbol test."""
    xi = mv(g, L)
    other = -xi[0] - 2*sum(inv[0][i]*xi[i] for i in (1, 2, 3))/inv[0][0]
    check("simple roots", xi[0] != other, True)
    for tau in (xi[0], other):
        zeta = [tau, *xi[1:]]
        raised = mv(inv, zeta)
        dp = vec(lambda a: pair(dinv[a], zeta, zeta))
        check("wave characteristic", dot(raised, zeta), 0)
        bracket = 2*sum(raised[a]*dot(dY[a], zeta) for a in I) - dot(dp, Y)
        covariant = vec(lambda r: sum(raised[a]*(dY[a][r] + dot(G[r][a], Y)) for a in I))
        check("Hamilton frame derivative", bracket, 2*dot(zeta, covariant))
        # Test each component of the spatial symbol gradient separately.
        for a in (1, 2, 3):
            dtau = -dp[a]/(2*raised[0])
            normalized = mat(lambda i, j: (dinv[a][i][j] -
                                            inv[i][j]*dinv[a][0][0]/inv[0][0])/inv[0][0])
            commutator = -pair(normalized, zeta, zeta)
            current = -raised[0]*dot(Y, zeta)
            check("signed principal pairing", -inv[0][0]*dot(Y, zeta)*commutator,
                  2*current*dtau)


def optical_riccati(da, qa, ia, Ha, V, B, dV, dc):
    """O1-01 (5), (8) on the coarse graph, without imposing minimality."""
    raised_a = mv(ia, da)
    av = mv(Ha, V)
    check("coarse dc", dc, vec(lambda i: dot(B[i], raised_a) + av[i]/qa**2))
    # Differentiate V^k B_kj = 0, where B_ij = u_ij - c a_ij.
    # Symmetry cancels the third derivatives of a in V^k partial_k B_ij.
    along = mat(lambda i, j: -dot(dV[i], B[j]) + dc[i]*av[j] - dot(V, dc)*Ha[i][j])
    for i, j in product(I, repeat=2):
        covariant = (along[i][j] - av[i]*dot(B[j], raised_a)
                     - av[j]*dot(B[i], raised_a))
        curvature = (Ha[i][j]*dot(av, V) - av[i]*av[j])/qa**2
        check("full optical Riccati", covariant, -pair(ia, B[i], B[j]) - curvature)


def frozen_density(dlogq, G, Z, dZ, frozen, value, derivative):
    """W6 at a jet, after division by the graph volume factor."""
    divergence = sum(dZ[i][i] + dot(G[i][i], Z) for i in I)
    check("trace in the frozen density", divergence,
          sum(dZ[i][i] for i in I) + dot(dlogq, Z))
    density_diff = vec(lambda i: derivative[i] + dlogq[i]*value)
    correction = (dot(vec(lambda i: frozen[i] - Z[i]), density_diff)
                  - sum(dZ[i][i] for i in I)*value)
    check("frozen divergence transfer", dot(frozen, density_diff),
          dot(Z, derivative) + correction + divergence*value)


def commuted_divergence(inv, theta, Ric, curvature, potential):
    """S1-01 (4) at order one. Contract the two curvature slots separately."""
    raised = mat(lambda a, b: pair(theta, inv[a], inv[b]))
    for nu, delta in product(I, repeat=2):
        current = pair(inv, Ric[nu], theta[delta])
        other = sum(raised[rho][ell]*curvature[ell, delta, rho, nu]
                    for rho, ell in product(I, repeat=2))
        check("commuted Codazzi divergence", current - other, -potential*theta[nu][delta])


def jacobi_density(q, inv, dinv, dlogq, d2qinv, potential, dv, jet):
    """S1-01 (12)–(13). Here q is √Q and the vertical jet is arbitrary."""
    v = F(3, 8)
    d2v = mat(lambda a, b: (jet[a][b] + jet[b][a])/2)
    divergence = (trace(inv, d2v) + sum(dot(dinv[i][i], dv) for i in I)
                  - pair(inv, dlogq, dv))/q
    dz = vec(lambda i: (dv[i] - v*dlogq[i])/q)
    d2z = mat(lambda i, j: v*d2qinv[i][j] +
              (d2v[i][j] - dlogq[i]*dv[j] - dlogq[j]*dv[i])/q)
    check("inhomogeneous Jacobi density", divergence, trace(inv, d2z) + potential*v/q)
    pv = -dot(inv[0], dv)/q
    pz = -q*dot(inv[0], dz)
    check("normal momentum", pz, q*pv + v*dot(inv[0], dlogq))


def endpoint_tangent(p, root, H, dlogq):
    """H1-01 (9), including the shift. The input root is √Q."""
    v, w = p[0], p[1:]
    spatial = range(1, 4)
    den = 1 + dot(w, w)
    pi_t = (H[0][0] - v*dlogq[0])/root
    flux = sum(H[i][i] - p[i]*dlogq[i] for i in spatial)/root
    check("nonlinear momentum", pi_t, flux)
    mixed = v*dot(w, H[0][1:])
    check("inverse momentum differential", root**3*pi_t + mixed, den*H[0][0])
    solved = (root**2*sum(H[i][i] for i in spatial)
              - sum(p[i]*p[j]*H[i][j] for i, j in product(spatial, repeat=2))
              + 2*mixed)
    check("endpoint tangent", solved, den*H[0][0])
    # A11-01 (T6). D_W^(3/2) z_t uses only one mixed slot.
    scaled_z_t = den*H[0][0]-mixed
    check("normalized velocity", scaled_z_t, root**3*flux)
    check("restored velocity", scaled_z_t+mixed, solved)


def local_graph_chart(p, root, H):
    """L3-01 (6), (10) and A13-01 (C5)–(C7), in both time orientations."""
    def divergence(slope, hessian):
        raised = vec(lambda i: S[i]*slope[i])
        return (sum(S[i]*hessian[i][i] for i in I) -
                pair(hessian, raised, raised)/root**2)/root

    # Also test a nonminimal jet so the scaling of the divergence is visible.
    probe = mat(lambda i, j: H[i][j] + (i == j == 0))
    for radius, direction in product((F(1), F(1, 8)), (-1, 1)):
        signs = (direction, 1, 1, 1)
        slope = vec(lambda i: signs[i]*p[i])
        check("chart Q", 1+sum(S[i]*slope[i]**2 for i in I), root**2)
        # Each covariant slot uses the derivative of the coordinate dilation.
        jac = vec(lambda i: radius*signs[i])
        metric = mat(lambda i, j: S[i]*(i == j)+p[i]*p[j])
        local = mat(lambda i, j: S[i]*(i == j)+slope[i]*slope[j])
        check("metric pullback", mat(lambda i, j: jac[i]*jac[j]*metric[i][j]),
              mat(lambda i, j: radius**2*local[i][j]))
        # A test gradient transforms by the inverse Jacobian and the volume
        # by the absolute determinant, including for the reflected chart.
        current = vec(lambda i: S[i]*p[i]/root)
        check("weak graph current", vec(lambda i: abs(prod(jac))*current[i]/jac[i]),
              vec(lambda i: radius**3*S[i]*slope[i]/root))
        for jet in (H, probe):
            scaled = mat(lambda i, j: radius*signs[i]*signs[j]*jet[i][j])
            check("second form pullback", mat(lambda i, j: jac[i]*jac[j]*jet[i][j]/root),
                  mat(lambda i, j: radius*scaled[i][j]/root))
            check("chart divergence", divergence(slope, scaled),
                  radius*divergence(p, jet))
            if jet is H:
                dlog = mv(scaled, vec(lambda i: S[i]*slope[i]/root**2))
                endpoint_tangent(slope, root, scaled, dlog)


def cone_side(p, root, inv, dz):
    """A9-01 (C1)–(C4), with positive multiplier T/n to stay rational."""
    Y = [-x for x in inv[0]]
    spatial = 1 + dot(p[1:], p[1:])
    n2 = root**2/spatial
    for omega in ((1, 0, 0), (-1, 0, 0), (F(2, 3), F(-2, 3), F(1, 3))):
        radial = dot(p[1:], omega)
        r2 = 1 - radial**2/spatial
        gamma = spatial - radial**2  # determinant on a Euclidean tangent basis
        check("squared side coarea", n2*gamma/r2, root**2)
        for eps in (-1, 1):
            dv = [-eps] + [-x for x in omega]
            K = [eps*x for x in mv(inv, dv)]
            sigma_n = 1-eps*p[0]*radial/spatial
            defect = -(eps*p[0]-radial)**2/root**2
            check("shrinking side", eps*dot(dv, K), defect)
            check("future conormal", (K[0] > 0, n2*K[0]), (True, sigma_n))
            check("null decomposition", r2-sigma_n**2/n2, defect)
            stress = dot(dz, Y)*dot(dz, K) - eps*dot(dv, Y)*pair(inv, dz, dz)/2
            check("outward side flux", stress >= 0, True)


def smooth_comparison_tests():
    """A9-01. Null side, characteristic profiles, parameter average and data jets."""
    for eps in (-1, 1):
        a, c = F(5, 3), F(3, 4)
        p = [eps*a, a, c, F(0)]
        dual = vec(lambda i: S[i]*p[i])
        Q = 1+dot(p, dual)
        inv = mat(lambda i, j: S[i]*(i == j)-dual[i]*dual[j]/Q)
        dz = [0, 0, 1, 0]
        cone_side(p, F(5, 4), inv, dz)
        K = mv(inv, [-1, -eps, 0, 0])
        check("null side generator", K, [1, -eps, 0, 0])
        check("nonzero null stress against T/n", K[0]*pair(inv, dz, dz)/2, 1/(2*Q))
        # A time tilt gives a genuinely non-Minkowski characteristic covector.
        p, xi = [F(3, 5), 0, 0, 0], [eps*F(4, 5), 1, 0, 0]
        flat = mat(lambda i, j: S[i]*(i == j))
        Q, cross = 1+pair(flat, p, p), pair(flat, p, xi)
        for slope in (F(-1, 4), F(0), F(1, 3)):
            v = vec(lambda i: p[i]+slope*xi[i])
            current = 1+pair(flat, v, v)
            check("profile determinant", current, Q*(1+slope*cross/Q)**2)
            check("profile nullity", current*pair(flat, xi, xi), pair(flat, v, xi)**2)

    # P4–P6. Simpson integration is exact for these polynomials of degree ≤3.
    h, w, oscillation = [2, -1], [F(1, 5), F(1, 9)], [3, 2]
    D = [x+y for x, y in zip(h, w)]
    derivative = [[F(1, 5), F(1, 5)], [F(1, 5), F(0)]]
    lhs = remainder = face = cross_term = integrated = 0
    for t, weight in ((F(0), F(1, 6)), (F(1, 2), F(2, 3)), (F(1), F(1, 6))):
        raw = [[(1+t/3)*((i == j)+t*entry) for j, entry in enumerate(row)]
               for i, row in enumerate(derivative)]
        ratio = dot(h, h)/pair(raw, h, h)
        A = [[ratio*entry for entry in row] for row in raw]
        error = [[t*entry for entry in row] for row in derivative]
        check("scaled plane form", pair(A, h, h), dot(h, h))
        r = [t*x+t*(1-t)*y for x, y in zip(w, oscillation)]
        dr = [x+(1-2*t)*y for x, y in zip(w, oscillation)]
        V = [x+y for x, y in zip(h, dr)]
        diff = [x-y for x, y in zip(V, D)]
        lhs += weight*pair(A, V, V)
        remainder += weight*pair(A, diff, diff)
        face += weight*pair(error, w, w)
        cross_term += weight*pair(error, D, dr)
        integrated += weight*pair(derivative, D, r)
    check("parameter integration by parts", cross_term, pair(derivative, D, w)-integrated)
    check("positive square in parameter", lhs-remainder, dot(D, D)-face+2*cross_term)
    check("parameter variance", remainder > 0, True)

    kappa, d, h1, h2 = F(1, 32), F(1, 9), F(1, 3), F(1, 8)
    def acceleration(t):
        return 3*kappa*(1-(d*t)**2)
    check("velocity quotient jet", (acceleration(h1)-acceleration(0))/h1
          -(acceleration(h2)-acceleration(0))/h2, -3*kappa*d*d*(h1-h2))
    for tilt in (F(0), F(2, 3)):
        old, new = 1+tilt**2, 1+(tilt+kappa)**2
        check("energy correction", 1/old-1/new, kappa*(2*tilt+kappa)/(old*new))


def endpoint_limit_tests():
    """A10-01 (G2), (B6) and (V2) on exact graph jets."""
    # Tilt p=(4/3,4/3,0,0), plus a profile with gradient h' xi.
    for eps in (-1, 1):
        t, x = eps*F(7, 15), F(5, 3)
        first, second = F(1, 4), F(5, 7)
        v, W = eps*F(4, 3)+first*t, F(4, 3)+first*x
        Q = 1+W**2-v**2
        check("tilted profile density", Q, F(7, 5)**2)
        mixed = 2*v*W*t*x
        solved = second*((Q-W**2)*x**2+mixed)/(1+W**2)
        check("solved mixed slot", (solved, solved-second*t**2), (F(7, 45), 0))
        check("mixed slot nonzero", mixed != 0, True)

    # For p=P du, u=x¹−t, R=(m^{-1}du)⊗du is nilpotent.
    # The coefficient of R in the frame derivative is tracked directly.
    for P in (F(0), F(-4, 3), F(7, 4)):
        partial, derivative, dy, diagonal = (F(0),)*4
        for block, db in ((F(1, 9), F(4, 7)), (F(-1, 12), F(7, 5)),
                          (F(1, 25), F(-9, 4))):
            partial += block
            derivative += db
            dy -= derivative*block+(P+partial)*db
            diagonal += block*db
            check("tilt cancellation in full connection", dy+(P+partial)*derivative, -diagonal)

    # At zero slope choose only mixed Hessian entries. A time slot changes sign.
    H = mat(lambda i, j: F(i+j, 7) if (i == 0) != (j == 0) else F(0))
    potential = sum(S[i]*S[j]*H[i][j]**2 for i, j in product(I, repeat=2))
    ric00 = -sum(S[j]*H[0][j]**2 for j in I)
    check("signed potential and raised Ricci", (potential, -ric00), (-F(4, 7), F(2, 7)))


def tilted_plane():
    """Exact local family in H1-01 and the A11-01 momentum test (E1)."""
    for u in (F(1, 17), F(1, 3), F(1, 2)):
        tilt, c = 2*u/(1-u*u), (1-u*u)/(1+u*u)
        for slope in (F(-1, 4), F(0), F(1, 5)):
            Q = 1 + (tilt+slope)**2 - (c*slope)**2
            check("tilted plane determinant", Q, (1/c + c*tilt*slope)**2)
            check("tilted plane timelike", Q > 0, True)
            check("tilted plane characteristic",
                  Q*(1-c*c) - (tilt+(1-c*c)*slope)**2, 0)
            v, w = -c*slope, tilt+slope
            root = c*(1+tilt*w)
            check("tilted positive root", (root > 0, root**2), (True, Q))
            # Raise du and test the future affine branch and both lapse factors.
            projection = (c*v+w)/Q
            lt, lx = c+v*projection, 1-w*projection
            check("tilted affine generator", (lt, lx), (1/root, c/root))
            check("tilted null lapse", Q*lt**2/(1+w*w), 1/(1+w*w))
            for second in (F(-3, 7), F(2, 5)):
                root_x = (w+c*v)*second/root
                pi_t = (c*c*second*root+c*v*root_x)/Q
                flux_x = (second*root-w*root_x)/Q
                check("tilted momentum flux", pi_t, flux_x)
                check("tilted momentum derivative", pi_t, second/(c*(1+tilt*w)**2))
                for direction in (-1, 1):
                    # Reverse elapsed time only. The stored velocity remains v.
                    dpi, dw = direction*pi_t, -direction*c*second
                    dv = (root**3*dpi+v*w*dw)/(1+w*w)
                    check("signed elapsed tangent", dv, direction*c*c*second)


def affine_return_tests():
    """A5-01 (C1)–(C2) for an optical function with positive coordinate time derivative."""
    for tilt, d in ((F(4, 3), F(5, 3)), (F(12, 5), F(13, 5))):
        shift, lapse = (tilt/d)**2, 1/d
        a = d*shift-lapse
        check("affine tilt", (d*d-tilt**2, a > 0), (1, True))
        du = [a, d, F(0), F(0)]
        plane_normal = [d, -d*shift, F(0), F(0)]
        for slope in (F(-1, 7), F(0), F(1, 11)):
            r = vec(lambda i: slope*du[i])
            check("normalized covector", ((r[0]-shift*r[1])/lapse, r[1]/d),
                  (-slope, slope))
            p = vec(lambda i: tilt*(i < 2) + r[i])
            rho = 1+2*tilt*slope/d
            check("affine return volume", (1-p[0]**2+p[1]**2, rho > 0), (rho**2, True))
            inv = mat(lambda i, j: S[i]*(i == j) - S[i]*p[i]*S[j]*p[j]/rho**2)
            check("affine future generator", mv(inv, du), [d/rho, -a/rho, 0, 0])
            check("optical trace", pair(inv, du, du), 0)
            # b T = -(rho/d) g^{-1} dt is rational even when b is irrational.
            bT = vec(lambda i: -rho*inv[i][0]/d)
            check("null lapse", dot(du, bT), -1)
            stress = mat(lambda i, j: r[i]*r[j])  # null contraction vanishes
            check("coordinate time flux", pair(stress, bT, [1, 0, 0, 0]), -a*slope**2)
            check("plane normal flux", pair(stress, bT, plane_normal), slope**2)


def forced_variation_tests():
    """A8-01 (G2)–(G8), (T1)–(T2). Tilted plane p=(1,4/3,0,0)."""
    slope, d, gamma = F(4, 3), F(5, 3), F(3, 4)
    n, shift = 1/(d*gamma), slope/d**2
    check("plane Jacobians", (n, shift, gamma*n*d), (F(4, 5), F(12, 25), 1))
    # Invert the time-space metric block [[0,slope],[slope,d^2]].
    A00, A01 = -gamma*d*d/slope**2, gamma/slope
    check("tilted momentum coefficients", (-A00, -A01), (F(75, 64), -F(9, 16)))
    check("stationary null momentum", -d*A01, -d*gamma**2)
    check("forced quadratic height", (-gamma/n**2, -gamma**2/n**2), (A00, gamma*A00))
    check("integrated mixed row", -2*A01/n, -F(45, 32))

    U = [-(1-shift*slope)/n, slope/d, 0, 0]
    d2a = mat(lambda i, j: gamma*(2*U[i]*U[j]-gamma**2*S[i]*(i == j)))
    for c, r in ((1, 0), (0, 1), (1, -1), (F(3, 5), F(4, 5))):
        H = [[c, r, 0, 0], [r, c, 0, 0], [0]*4, [0]*4]
        HU = mv(H, U)
        box_q = vec(lambda j: 2*sum(S[i]*HU[i]*H[i][j] for i in I))
        box_a = -gamma*dot(U, box_q)+sum(S[i]*pair(d2a, H[i], H[i]) for i in I)
        check("translation field and signed potential", box_a, -2*gamma**3*(c*c-r*r))
        if (c, r) == (0, 1):
            check("correction on a constant height", -gamma*HU[0], -F(3, 5))


def commuted_slot_tests():
    """A7-01 (T1)–(T2). At q=0 the normalized inverse is diagonal."""
    gamma, c = F(4, 5), F(3, 5)
    h = [[1, 2, 0, 0], [2, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 0]]
    ell = [0, c, 0, 0]
    L = [1, 1, 0, 0]
    third = -2*sum(ell[i]*S[i]*h[i][j]*S[j]*h[j][0] for i, j in product(I, repeat=2))
    check("tilted third time jet", third, 4*c)
    check("tilted covariant time jet", gamma*(third-3*dot(ell, h[0])*h[0][0]), -2*gamma*c)
    theta = mat(lambda i, j: gamma*h[i][j])
    A = mat(lambda i, j: sum(theta[i][a]*S[a]*theta[a][j] for a in I))
    signed = sum(S[a]*A[a][a] for a in I)
    check("signed curvature and null Ricci", (signed, -pair(A, L, L)), (-6*gamma**2, 5*gamma**2))
    check("first divergence 01", -signed*theta[0][1], 12*gamma**3)

    # Unit kappa and xi. The solved time equation also gives U^1_{0,02}=1.
    theta = mat(lambda i, j: (0, 1, -1, 0)[i] if i == j else 0)
    A = mat(lambda i, j: sum(theta[i][a]*S[a]*theta[a][j] for a in I))
    signed = sum(S[a]*A[a][a] for a in I)

    def jet(a, i, j):
        return int(sorted((a, i, j)) in ([1, 1, 2], [0, 0, 2]))

    def raised_R(s, i, a, mu):
        return S[s]*(theta[s][a]*theta[i][mu]-theta[s][mu]*theta[i][a])

    def terms(mu, i, j):
        ds = 2*sum(S[a]*S[b]*theta[a][b]*jet(mu, a, b) for a, b in product(I, repeat=2))
        derivative = -ds*theta[i][j]-signed*jet(mu, i, j)
        ricci = -sum(S[s]*A[s][mu]*jet(s, i, j) for s in I)
        old = -sum(S[a]*raised_R(s, i, a, mu)*jet(a, s, j) for a, s in product(I, repeat=2))
        last = -sum(S[a]*raised_R(s, j, a, mu)*jet(a, i, s) for a, s in product(I, repeat=2))
        return derivative, ricci, old, last

    check("second divergence 1,21", terms(1, 2, 1), (-2, -1, -1, 0))
    check("second divergence 1,12", terms(1, 1, 2), (-2, -1, 0, -1))
    curl = sum(L[b]*L[mu]*(raised_R(s, mu, 2, b)*theta[s][2]
                          -raised_R(s, 2, b, mu)*theta[2][s]
                          +raised_R(s, 2, 2, mu)*theta[b][s])
               for b, mu, s in product(I, repeat=3))
    check("commuted curl L2,L2", curl, 2)

    # (V4) The harmonic coefficients of -cos - 2 cos sin^2.
    coeff = {1: F(-1)}
    for j, k in product((-1, 1), repeat=2):
        key = abs(1+j+k)
        coeff[key] = coeff.get(key, 0)+F(j*k, 2)
    check("zero-plane profile", coeff, {1: -F(3, 2), 3: F(1, 2)})
    check("zero-plane derivative pairing", coeff[1]/2, -F(3, 4))


def regularized_energy_tests():
    """A6-01 (E1), (T1)–(T2), (T5). Tilt, signed mean and lifted height."""
    tilt, d = F(4, 3), F(5, 3)
    ell = tilt/d
    check("original spatial inverse entry", 1-tilt**2, F(-7, 9))
    for h in (F(-1, 8), F(0), F(1, 9)):
        # In the normalized chart take v=(h,0,0,0) and invert the 01 block.
        mixed = ell*h
        det = -1+2*ell*h+h*h-mixed**2
        inv00, inv01 = 1/det, -mixed/det
        check("normalized time sign", -inv00 > 0, True)
        check("transport in the time row", -2*inv01/inv00, F(8, 5)*h)

    # For A=sin(s)+sin(2s), expand each sin(js) k cos(ks) in A A'.
    modes = (1, 2)
    coeff = {}
    for j, k in product(modes, repeat=2):
        for freq in (j+k, j-k):
            if freq:
                key = abs(freq)
                coeff[key] = coeff.get(key, 0) + F(k if freq > 0 else -k, 2)
    check("signed quadratic output", coeff, {1: -F(1, 2), 2: F(1, 2), 3: F(3, 2), 4: 1})
    for order in range(9):
        mean = sum(coeff[k]*k**(2*order) for k in modes)/2
        check("differentiated cubic mean", mean, F(4**order-1, 4))

    # One Fourier component, with x denoting the integrated spatial
    # derivative of the lifted time component. No inversion of rho.
    for rho, x in product((F(-1, 2), F(0), F(1, 8), F(1), F(5, 4)), (F(-3), F(2, 7))):
        delta_spatial = rho**2*x
        defect = rho*delta_spatial-rho*x
        check("paired gradient defect", defect**2, (rho**2-1)**2*x*delta_spatial)


def dispersion_tests():
    """A1-01 (G5)–(G6) on the plane and the finite averages in (T2)."""
    # Label meridians from e_1 in the e_1,e_2 plane, including the pole.
    for u in (F(0), F(1, 9), F(1, 2), F(1), F(3)):
        cosine, sine = (1-u*u)/(1+u*u), 2*u/(1+u*u)
        direction, tangent = [cosine, sine, 0], [-sine, cosine, 0]
        for distance, elapsed in ((3, 0), (3, 1), (1, 1), (1, 3)):
            foot = [distance-elapsed*cosine, -elapsed*sine, 0]
            check("meridian phase", dot(direction, foot), distance*cosine-elapsed)
            check("meridian derivative", dot(tangent, foot), -distance*sine)
    # Average over all walks of fixed length rather than sampling paths.
    for length in range(1, 11):
        values = [sum(steps) for steps in product((-1, 1), repeat=length)]
        moments = tuple(F(sum(v**k for v in values), len(values)) for k in (2, 4))
        check("transverse walk moments", moments, (length, 3*length**2-2*length))


def projected_oneform_tests():
    """A4-01 (W13)–(W14). A spatial Helmholtz split and a noncommuting trace error."""
    axis = [F(i, 7) for i in (2, -3, 6)]
    for radius in (F(1, 32), F(1, 3), F(1), F(3)):
        xi = [radius*x for x in axis]
        for h in (axis, [F(3), F(2), F(0)], [F(1), F(4), F(2)]):
            grad = [x*dot(xi, h)/radius**2 for x in xi]
            transverse = [x-y for x, y in zip(h, grad)]
            curl = [xi[i]*h[j]-xi[j]*h[i] for i in range(3) for j in range(i+1, 3)]
            check("longitudinal projection", dot(xi, transverse), 0)
            check("transverse curl cost", dot(transverse, transverse), dot(curl, curl)/radius**2)

    # S=2D₀² plus a symmetric off-diagonal error of norm a₀² at the band edge.
    for low in (F(1, 32), F(1, 3), F(3, 4)):
        r2 = low**2
        trace_matrix = [[2, r2], [r2, 2*r2]]
        left_scaled = [[2, r2], [1, 2]]
        for spatial, time in product((-1, 0, 1), repeat=2):
            data = [low*spatial, r2*time]
            rhs = [data[0], data[1]/r2]
            sol = [(2*rhs[0]-r2*rhs[1])/(4-r2), (2*rhs[1]-rhs[0])/(4-r2)]
            check("weighted trace system", mv(left_scaled, sol), rhs)
            check("unscaled trace system", mv(trace_matrix, sol), data)
            check("weighted inverse bound", dot(sol, sol) <= dot(rhs, rhs), True)


def affine_trace(cols, inverse_cols, n, beta):
    """A0-01 (1). Remove the common i from the three spatial rows."""
    for radius, profile in ((F(1, 7), F(1)), (F(9, 4), F(-3, 5))):
        zeta = [radius*F(k, 7) for k in (2, -3, 6)]
        columns = []
        for sign in (-1, 1):
            # Evaluate the future phase at the reflected direction, then apply its sign.
            future = [-radius] + [sign*z for z in zeta]
            check("future null phase", sum(S[i]*future[i]**2 for i in I), 0)
            original = [sign*d for d in mv(cols, future)]
            time = (original[0]-dot(beta, original[1:]))/n
            spatial = mv(inverse_cols[1:], original)
            columns.append([profile*x for x in [1, -time] + spatial])
        matrix = [[sum(b[i]*b[j] for b in columns) for j in (0, 1)] for i in range(5)]
        expected = [[1, 0], [0, dot(zeta, zeta)]] + [[z, 0] for z in zeta]
        check("affine Cauchy matrix", matrix,
              [[2*profile**2*x for x in row] for row in expected])


def affine_frame_increment(ell, gamma, q, raised, U, a, h):
    """A2-01 (R5)–(R6) from the base plane to a general slope in normalized coordinates."""
    old_U = vec(lambda i: S[i]*ell[i])
    old_y = [F(3, 5), -F(1, 7), F(2), -F(1)]

    def project(v):
        return vec(lambda i: v[i]-U[i]*dot(q, v))

    y = project(old_y)
    high = mv(raised, q)
    check("finite vertical difference", project(old_U),
          vec(lambda i: U[i]-gamma**2*high[i]))
    for alpha in I:
        # The preceding slope vanishes at the evaluation point but its jet can vary.
        ds_old = vec(lambda i: F((alpha+1)*(i+1), 23))
        ds = h[alpha]
        dq = vec(lambda i: ds[i]-ds_old[i])
        dy_old = vec(lambda i: F(alpha-2*i, 7))
        # Differentiate g U = ell + s, then y = (I - U tensor q) y_old.
        dg = mat(lambda i, j: ds[i]*(ell[j]+q[j])+(ell[i]+q[i])*ds[j])
        dU = mv(raised, vec(lambda i: ds[i]-dot(dg[i], U)))
        dy = vec(lambda i: dy_old[i]-dU[i]*dot(q, old_y)
                 - U[i]*(dot(dq, old_y)+dot(q, dy_old)))
        D = vec(lambda i: dy[i]+U[i]*dot(ds, y))
        propagated = project(vec(lambda i: dy_old[i]+old_U[i]*dot(ds_old, old_y)))
        check("frame connection increment", D,
              vec(lambda i: propagated[i]+gamma**2*high[i]*dot(ds_old, old_y)
                  - a**2*dot(raised[i], ds)*dot(q, old_y)))


def frame_time_equation(frame, inv):
    """A2-01 (5) on an arbitrary first jet of one component column."""
    lapse_squared = -1/inv[0][0]
    shift = vec(lambda i: lapse_squared*inv[0][i])
    weight = vec(lambda c: S[c]*frame[c][0])
    df = mat(lambda a, i: F(3*a-i*i+1, 11))
    directional = mat(lambda c, a: dot(frame[c], df[a]))
    divergence = sum(S[c]*directional[c][c] for c in I)
    for a in I:
        source = frame[a][0]*divergence
        source += sum(weight[c]*(directional[c][a]-directional[a][c]) for c in I)
        spatial = sum((shift[i]*(a == c) + lapse_squared*(
            frame[a][0]*S[c]*frame[c][i] - weight[c]*frame[a][i]))*df[c][i]
            for c in I for i in (1, 2, 3))
        check("frame div-curl time equation", spatial-lapse_squared*source, df[a][0])

    # A3-01 (T2). Apply the jump to the divergence and curl of a pure time jet.
    w = vec(lambda i: F(2*i-3, 5))
    time = vec(lambda c: frame[c][0])
    div_time = dot(weight, w)
    curl_time = mat(lambda c, a: time[c]*w[a]-time[a]*w[c])
    jump = vec(lambda a: -(time[a]*div_time
                          + sum(weight[c]*curl_time[c][a] for c in I))/inv[0][0])
    check("frozen jump divided by spatial test", jump, [-x for x in w])

    # A3-01 (S3). Differentiate the frame components of the current.
    def current(v):
        contraction = sum(S[c]*v[c]**2 for c in I)
        return vec(lambda c: -S[c]*v[c]*v[0]+(c == 0)*contraction/2)

    check("current time component", current(w)[0], dot(w, w)/2)
    derivative = F(0)
    for c in I:
        plus = vec(lambda a: w[a]+directional[c][a])
        minus = vec(lambda a: w[a]-directional[c][a])
        derivative += (current(plus)[c]-current(minus)[c])/2
    check("cutoff current divergence minus frame divergence", derivative,
          -w[0]*divergence-sum(S[c]*w[c]*(directional[c][0]-directional[0][c]) for c in I))


def three_wave_curl():
    """A2-01 (T4). Scale the second spatial covector coordinate by 1/sqrt(3)."""
    waves = ((-1, 1, 0, 0), (-1, F(-1, 2), F(1, 2), 0),
             (-1, F(-1, 2), F(-1, 2), 0))
    signature = (-1, 1, 3, 1)

    def contract(i, j):
        return sum(signature[k]*waves[i][k]*waves[j][k] for k in I)

    for i, j in product(range(3), repeat=2):
        check("null triangle", contract(i, j), 0 if i == j else -F(3, 2))

    def frame_product(c, a, b):
        total = F(0)
        for i, j, k in permutations(range(3)):
            def wedge(slot):
                return contract(k, i)*waves[j][slot]-contract(k, j)*waves[i][slot]

            # Two phase differentiations contribute i² = -1.
            total -= waves[j][c]*(wedge(a)*waves[k][b]+waves[k][a]*wedge(b))/2
        return total

    coefficient = (frame_product(0, 1, 1)-frame_product(1, 0, 1))*F(2, 8)
    check("unit output curl and time derivative", (coefficient, 3*coefficient),
          (F(27, 32), F(81, 32)))


def affine_coordinates(slope, root, inv, coarse, V, du, H, third, dtheta):
    """L1-01 and L2-01 on rational planes with nonzero shift."""
    omega = [F(2, 3), F(-2, 3), F(1, 3)]
    # Each tuple is (p_0, |p_sp|, sqrt(det G_p), sqrt(Q_p)).
    planes = [(F(1), F(3, 4), F(5, 4), F(3, 4)),
              (F(-4, 3), F(4, 3), F(5, 3), F(1))]
    for p0, length, d, rp in planes:
        p = [p0] + [length*x for x in omega]
        n, gamma = rp/d, 1/rp
        beta = [p0*x/d**2 for x in p[1:]]
        C = [[n, 0, 0, 0]]
        Ci = [[1/n, 0, 0, 0]]
        for i, x in enumerate(omega):
            C.append([d*beta[i]] + [F(i == j)+(d-1)*x*y for j, y in enumerate(omega)])
            Ci.append([-beta[i]/n] + [F(i == j)+(1/d-1)*x*y for j, y in enumerate(omega)])
        cols = list(zip(*C))
        inverse_cols = list(zip(*Ci))
        for i, j in product(I, repeat=2):
            check("affine inverse", dot(C[i], inverse_cols[j]), int(i == j))
            check("affine metric", sum(S[k]*cols[i][k]*cols[j][k] for k in I),
                  S[i]*(i == j) + p[i]*p[j])
        affine_trace(cols, inverse_cols, n, beta)
        ell = mv(inverse_cols, p)
        q = mv(inverse_cols, vec(lambda i: slope[i]-p[i]))
        upper_ell = vec(lambda i: S[i]*ell[i])
        upper_q = vec(lambda i: S[i]*q[i])
        rho = root/rp
        b = 1 + dot(upper_ell, q)
        check("affine density", b*b + gamma**2*dot(upper_q, q), rho**2)
        a = gamma/rho
        raised = mat(lambda i, j: pair(inv, C[i], C[j]))
        U = mv(raised, vec(lambda i: ell[i]+q[i]))
        check("vertical projection", 1-dot(ell, U)-dot(q, U), a*a)
        for i in I:
            check("affine log derivative", rho**2*U[i], b*upper_ell[i]+gamma**2*upper_q[i])
            for j in I:
                hessian_rho = ((upper_ell[i]*upper_ell[j]+gamma**2*S[i]*(i == j))/rho
                               - rho*U[i]*U[j])
                check("vertical linearization", hessian_rho, rho*a*a*raised[i][j])

        # L2-01 (3), (4), (10). Pull back the old jets by a constant map.
        check("shifted trace", n*q[0],
              slope[0]-p0-dot(beta, [slope[i]-p[i] for i in range(1, 4)]))
        h = mat(lambda i, j: pair(H, inverse_cols[i], inverse_cols[j]))
        affine_frame_increment(ell, gamma, q, raised, U, a, h)
        spatial = range(1, 4)
        rhs = sum(2*raised[0][i]*h[0][i] +
                  sum(raised[i][j]*h[i][j] for j in spatial) for i in spatial)
        check("normalized time equation", h[0][0], -rhs/raised[0][0])
        sym = mat(lambda i, j: (-raised[0][0] if i == j == 0 else
                                 raised[i][j] if i and j else F(0)))
        for k in spatial:
            transport = mat(lambda i, j: (-(1+(j == 0))*raised[k][j]/raised[0][0] if i == 0
                                            else F(i == k and j == 0)))
            cols_H = list(zip(*transport))
            sym_H = mat(lambda i, j: dot(sym[i], cols_H[j]))
            check("symmetrized principal matrix", sym_H, mat(lambda i, j: sym_H[j][i]))

        def pull_third(jet):
            # Transform one index at a time, retaining all pure time entries.
            first = [mat(lambda i, j: sum(col[k]*jet[k][i][j] for k in I))
                     for col in inverse_cols]
            second = [mat(lambda i, j: sum(inverse_cols[i][k]*block[k][j] for k in I))
                      for block in first]
            return [mat(lambda i, j: dot(block[i], inverse_cols[j])) for block in second]

        W = mv(h, U)
        cubic = pull_third(third)
        covariant = pull_third(dtheta)
        for i, j, k in product(I, repeat=3):
            check("affine covariant jet", covariant[i][j][k],
                  a*(cubic[i][j][k]-W[i]*h[j][k]-W[j]*h[i][k]-W[k]*h[i][j]))

        # L2-01 (V3). Use the coarse null covector as the input for dv.
        value = F(3, 8)
        dv = mv(inverse_cols, du)
        dlog = mv(H, mv(inv, slope))
        dw_old = vec(lambda i: a*(du[i]-value*dlog[i]))
        dw = vec(lambda i: a*(dv[i]-value*W[i]))
        pv = -rho*a*a*dot(raised[0], dv)
        pw = -rho*dot(raised[0], dw)
        check("affine vertical momentum", d*pv, -a*dot(inv[0], du))
        check("affine normal momentum", d*pw, -root*dot(inv[0], dw_old))
        check("normal momentum conversion", pw, pv/a+gamma*value*dot(raised[0], W))

        # A8 (G7)–(G8). Use a second independent scalar jet in every row.
        other = F(-5, 13)
        dv2 = mv(inverse_cols, slope)
        dw2 = vec(lambda i: a*(dv2[i]-other*W[i]))
        for i in I:
            vertical = rho*a*a*(other*dot(raised[i], dv)-value*dot(raised[i], dv2))
            normal = rho*(a*other*dot(raised[i], dw)-a*value*dot(raised[i], dw2))
            check("antisymmetric Jacobi current", normal, vertical)
        # A8 (W3). A non-symmetric derivative array tests the curl term.
        jet = mat(lambda i, j: h[i][j]+dv[i]*W[j])
        mixed = sum(raised[0][i]*(jet[0][i]-jet[i][0]) for i in spatial)
        space = sum(2*raised[0][i]*jet[i][0]+sum(raised[i][j]*jet[i][j] for j in spatial)
                    for i in spatial)
        check("divergence row with curl", (trace(raised, jet)-mixed-space)/raised[0][0], jet[0][0])

        # Project a chord from the coarse graph onto the full tangent plane.
        W = mv(C, V)
        dh = mv(inverse_cols, vec(lambda i: slope[i]-coarse[i]))
        residual = -dot(dh, W)
        projected = vec(lambda i: W[i] + U[i]*residual)
        projected_old = vec(lambda i: V[i] + S[i]*slope[i]*residual/root**2)
        check("affine chord", projected, mv(C, projected_old))
        # A3-01 (C1)–(C2). Here v=q and w=−dh points to the coarse slope.
        tangent = mat(lambda i, j: F(i == j)-U[i]*dh[j])
        jacobian = det4(tangent)
        check("projected chord Jacobian", jacobian, 1-dot(dh, U))
        coarse_density_sq = (1+sum(S[i]*coarse[i]**2 for i in I))/rp**2
        check("signed normal correction to chord volume", coarse_density_sq,
              rho**2*(jacobian**2+a*a*pair(raised, dh, dh)))
        c = dot(vec(lambda i: ell[i]+q[i]-dh[i]), W)
        check("affine optical coefficient", c, dot(coarse, V))
        xi = mv(inverse_cols, du)
        corrected = vec(lambda i: xi[i]+c*dh[i])
        check("affine corrected defect", pair(raised, corrected, corrected), -a*a*residual**2)


def vertical_momentum(p, root, inv, other, other_root, test):
    """A15-01 (L2), (L4), (N3)–(N6), (T4) and the mixed symbol in (E3)."""
    spatial = range(1, 4)
    v = p[0]
    D = 1 + dot(p[1:], p[1:])
    B = D/root**3
    beta = [F(0)] + [v*p[j]/D for j in spatial]
    C = mat(lambda i, j: (F(i == j)-p[i]*p[j]/D)/root if i*j else F(0))
    A = mat(lambda i, j: inv[i][j]/root)
    sym = mat(lambda i, j: 1/B if i == j == 0 else C[i][j])
    dz = vec(lambda i: other[i]-p[i])
    pi = B*(dz[0]-dot(beta, dz))
    check("vertical momentum", -dot(A[0], dz), pi)
    for i in spatial:
        check("vertical flux", dot(A[i], dz), dot(C[i], dz)+beta[i]*pi)
        M = mat(lambda j, k: beta[i]*(j == k)
                + (C[i][k] if j == 0 else F(j == i and k == 0)/B))
        SM = mat(lambda j, k: sum(sym[j][l]*M[l][k] for l in I))
        check("physical symmetrizer", SM, mat(lambda j, k: SM[k][j]))
        for j in spatial:
            dC = -2*v*(i == j)/D
            dD = 2*v*(F(i == j)/D-2*p[i]*p[j]/D**2)
            check("acceleration mixed symbol", dC-dD, -4*v*root*C[i][j]/D)
    # Difference of the two nonlinear fluxes, with the linear part removed.
    rem = vec(lambda i: S[i]*(other[i]/other_root-p[i]/root)-dot(A[i], dz))
    z, w, dw = F(2, 3), -test[0]/B, test
    pi_w = B*(dw[0]-dot(beta, dw))
    face = w*(dot(A[0], dz)+rem[0])-z*dot(A[0], dw)
    check("corrected time face", face, z*pi_w-w*(other[0]/other_root-v/root))
    # In T4 the first term is integrated by parts against z on the time face.
    terminal = sum(dz[i]*(test[i]+beta[i]*test[0]) for i in spatial)-w*pi
    check("terminal shift cancellation", terminal, dot(dz, test))


def vertical_comparison(base, other, u, v, w):
    """A17-01 (C2), (C5), (R3), (D5). Compare vertical jets on two graphs."""
    p, root, inv = base
    _, scale, inverse = other
    A = mat(lambda i, j: inv[i][j]/root)
    old = mat(lambda i, j: inverse[i][j]/scale)
    B = -A[0][0]
    beta = [F(0)] + [A[0][i]/B for i in range(1, 4)]
    C = mat(lambda i, j: A[i][j]+B*beta[i]*beta[j] if i*j else F(0))
    flux = vec(lambda i: dot(A[i], u)-dot(old[i], v))
    residual = vec(lambda i: dot(A[i], v)-dot(old[i], v))
    dz = vec(lambda i: u[i]-v[i])
    momentum = -dot(A[0], dz)-residual[0]
    check("canonical difference on both faces", momentum, -flux[0])
    check("velocity including moving face",
          (momentum+residual[0])/B + dot(beta, dz), dz[0])
    for i in range(1, 4):
        check("shifted corrected flux", dot(C[i], dz)+beta[i]*momentum
              + residual[i]+beta[i]*residual[0], flux[i])
    # Pair the two canonical rows before subtracting the symmetric matrices.
    state = [-dot(A[0], u)] + u[1:]
    test = [-dot(old[0], v)] + v[1:]
    row = [u[0]] + mv(A, u)[1:]
    test_row = [v[0]] + mv(old, v)[1:]
    check("adjoint coefficient difference", dot(row, test)-dot(state, test_row),
          dot(u, residual))

    # Differentiate g^{-1} using d(g^{-1}) = -g^{-1}(dg)g^{-1}.
    raised = mv(inv, p)

    def mixed(h, e):
        dh = mv(inv, h)
        dA = mat(lambda i, j: -(dh[i]*raised[j]+raised[i]*dh[j]
                                 + dot(raised, h)*inv[i][j])/root)
        return mv(dA, e)

    check("mixed slope flux symmetry", mixed(u, v), mixed(v, u))
    check("third derivative of graph density", dot(w, mixed(u, v)), dot(u, mixed(v, w)))


def mixed_variation(p, root, G, H, T, dG, x, y, dx, dy):
    """A18-01 (I1), (I4)–(I5), (V3). Signed contractions on exact graph jets."""
    U = mv(G, p)
    C = [-2*t for t in mv(G, mv(H, U))]
    dU = mat(lambda a, b: dot(dG[a][b], p)+dot(G[b], H[a]))

    def wave(jet):
        gradient, hess = jet
        return trace(G, hess)+dot(C, gradient)

    def homogeneous(gradient, raw):
        hess = mat(lambda a, b: raw[min(a, b)][max(a, b)])
        hess[0][0] -= wave((gradient, hess))/G[0][0]
        return gradient, hess

    def translate(field):
        jet = mv(H, field), mat(lambda a, b: dot(T[a][b], field))
        check("vertical translation jet", wave(jet), 0)
        return jet

    def subtract(left, right):
        return (vec(lambda i: left[0][i]-right[0][i]),
                mat(lambda a, b: left[1][a][b]-right[1][a][b]))

    def cubic(j, l):
        v, h = mv(G, j), mv(G, l)
        return 2*(pair(H, v, h)/root**2-pair(H, U, U)*dot(j, h)
                  -dot(U, l)*pair(H, U, v)-dot(U, j)*pair(H, U, h))

    def source(first, second):
        (j, J), (l, K) = first, second
        v, h = mv(G, j), mv(G, l)
        result = 2*(pair(K, v, U)+pair(J, h, U))+cubic(j, l)
        # Independently differentiate the three density fluxes of (I1).
        divergence = 0
        for a in I:
            val = dot(U, j)*h[a]+dot(U, l)*v[a]+U[a]*dot(j, h)
            divergence -= dot(H[a], U)*val
            divergence += ((dot(dU[a], j)+dot(U, J[a]))*h[a]
                           + dot(U, j)*(dot(dG[a][a], l)+dot(G[a], K[a]))
                           + (dot(dU[a], l)+dot(U, K[a]))*v[a]
                           + dot(U, l)*(dot(dG[a][a], j)+dot(G[a], J[a]))
                           + dU[a][a]*dot(j, h)
                           + U[a]*(dot(J[a], h)+pair(dG[a], j, l)+dot(v, K[a])))
        check("mixed source from signed flux", divergence, result)
        return result

    z, w = homogeneous(dx[0], dy), homogeneous(dy[1], dx)
    tx, ty = translate(x), translate(y)
    j, J = subtract(z, tx)
    l, K = subtract(w, ty)
    # The terms with PV already multiply l,j on both sides. Drop those pairs.
    pb = source(tx, w)+source(z, ty)-source(tx, ty)
    residual = cubic(j, l)
    for a, b in product(I, repeat=2):
        cross = pair(H, dx[a], dy[b])
        pb += 2*G[a][b]*(dot(dx[a], K[b])+dot(dy[a], J[b])-cross)
        ex = vec(lambda c: dx[a][c]-U[c]*j[a])
        ey = vec(lambda c: dy[a][c]-U[c]*l[a])
        residual += 2*G[a][b]*(cross-dot(ex, K[b])-dot(ey, J[b]))
    check("frozen double translation residual", source(z, w)-pb, residual)

    # One step with old slope p, new slope zero and arbitrary first derivatives.
    # Repeat with the opposite change to test the terms containing the new U.
    zero = [F(0)]*4
    for old, new, block, new_q in ((U, zero, [-t for t in p], F(1)), (zero, U, p, root)):
        step = x[0]-dot(block, x)
        updated = vec(lambda i: x[i]+new[i]*step)
        for a in I:
            low = z[0][a]-dot(H[a], x)
            dstep = w[0][a]-dot(dy[a], x)-dot(block, dx[a])
            ds = vec(lambda i: H[a][i]+dy[a][i])
            new_low = z[0][a]+w[0][a]-dot(ds, updated)
            du = vec(lambda i: S[i]*ds[i]/new_q**2-2*new[i]*dot(new, ds))
            changed = vec(lambda i: du[i]*step+new[i]*(dstep-new_low)+old[i]*low)
            predicted = vec(lambda i: (old[i]-new[i])*low
                            + (du[i]+new[i]*dot(ds, new))*step
                            - new[i]*dot(block, dx[a]))
            check("full derivative recurrence", changed, predicted)


def corrected_current(base, other, dinv, dlogq, dw, jet):
    """A15-01 (N4). Differentiate the full graph flux difference at two jets."""
    p, root, inv, H = base
    r, scale, inverse, K = other
    z, w = F(2, 3), F(-3, 5)
    dz = vec(lambda i: r[i]-p[i])
    A = mat(lambda i, j: inv[i][j]/root)
    dA = [mat(lambda i, j: (dinv[a][i][j]-dlogq[a]*inv[i][j])/root) for a in I]
    # Choose the missing time derivative to impose the homogeneous test equation.
    hw = mat(lambda i, j: jet[min(i, j)][max(i, j)])
    lower = vec(lambda a: dot(dA[a][a], dw))
    hw[0][0] -= (sum(lower)+trace(A, hw))/A[0][0]
    div_rows = vec(lambda a: lower[a]+dot(A[a], hw[a]))
    check("vertical test equation", sum(div_rows), 0)

    def flux_row(slope, q, hess, a):
        dq = sum(S[j]*slope[j]*hess[a][j] for j in I)/q
        return S[a]*slope[a]/q, S[a]*(hess[a][a]-slope[a]*dq/q)/q

    # Differentiate w(F(r)-F(p)) - z A dw directly, one coordinate at a time.
    divergence = 0
    for a in I:
        first, dfirst = flux_row(p, root, H, a)
        second, dsecond = flux_row(r, scale, K, a)
        divergence += (dw[a]*(second-first)+w*(dsecond-dfirst)
                       -dz[a]*dot(A[a], dw)-z*div_rows[a])
    source = trace(inverse, K)/scale-trace(inv, H)/root
    remainder = vec(lambda i: S[i]*(r[i]/scale-p[i]/root)-dot(A[i], dz))
    check("corrected current divergence", divergence, w*source+dot(dw, remainder))


def normal_jet(p, root, H, T):
    """Differentiate the five components of (-p^sharp,1)/sqrt(Q) directly."""
    def numerator(d, last):
        return [-S[i]*d[i] for i in I] + [F(last)]

    up = vec(lambda i: S[i]*p[i])
    n = [v/root for v in numerator(p, 1)]
    raw = [numerator(row, 0) for row in H]
    log = [dot(up, row)/root**2 for row in H]
    dn = [[u/root-log[a]*v for u, v in zip(raw[a], n)] for a in I]
    ddn = [[None]*4 for _ in I]
    for a, b in product(I, repeat=2):
        quadratic = sum(S[i]*H[a][i]*H[b][i] for i in I)
        scale = 3*log[a]*log[b]-(quadratic+dot(up, T[a][b]))/root**2
        ddraw = numerator(T[a][b], 0)
        ddn[a][b] = [(t-log[a]*y-log[b]*x)/root+scale*v
                     for t, x, y, v in zip(ddraw, raw[a], raw[b], n)]
    return n, dn, ddn


def signed_normal_change(inv, potential, exact, auxiliary):
    """A16-01 (N1)–(N3). Only the first jet obeys the graph equation."""
    def ambient(x, y):
        return dot(x, y)-2*x[0]*y[0]

    def diff(x, y):
        return [a-b for a, b in zip(x, y)]

    A = mat(lambda a, b: inv[a][b]/inv[0][0])
    V = potential/inv[0][0]
    n, dn, ddn = normal_jet(*exact)
    m, dm, ddm = normal_jet(*auxiliary)
    for i in range(5):
        check("vector Jacobi equation", trace(A, mat(lambda a, b: ddn[a][b][i])), -V*n[i])
    h = ambient(n, m)
    f = diff(n, m)
    check("signed normal difference", h-1, -ambient(f, f)/2)
    for a in I:
        check("normal multiplier derivative", ambient(dn[a], m)+ambient(n, dm[a]),
              -ambient(f, diff(dn[a], dm[a])))
    hessian_h = mat(lambda a, b: ambient(ddn[a][b], m)+ambient(n, ddm[a][b])
                    + ambient(dn[a], dm[b])+ambient(dn[b], dm[a]))
    reduced = mat(lambda a, b: ambient(f, ddm[a][b])+2*ambient(dn[a], dm[b])
                  - ambient(dm[a], dm[b]))
    check("signed normal cancellation", trace(A, hessian_h)+V*h, trace(A, reduced))


def trial(rng):
    p, q, g, inv, L, screen = graph(rng)
    H = hessian(rng)
    H[0][0] -= trace(inv, H) / inv[0][0]
    check("minimality", trace(inv, H), 0)
    U = mv(inv, p)
    dlogq = mv(H, U)
    dg = [mat(lambda i, j: H[a][i] * p[j] + p[i] * H[a][j]) for a in I]
    G = [mat(lambda i, j: sum(inv[r][l] * (dg[i][j][l] + dg[j][i][l]
                                          - dg[l][i][j]) for l in I) / 2) for r in I]
    for r in I:
        check("Christoffel", G[r], mat(lambda i, j: U[r] * H[i][j]))
        check("harmonic graph coordinates", trace(inv, G[r]), 0)
        check("trace Γ = d log √Q", sum(G[i][r][i] for i in I), dlogq[r])

    # F0: the change of unknown is exact. No estimate on its remainder is assumed.
    Z = vec(lambda i: F(rng.randint(-4, 4), 9))
    dZ = mat(lambda i, j: F(rng.randint(-5, 5), 8))
    for a, i in product(I, repeat=2):
        covariant = q * dZ[i][a] + q * dlogq[i] * Z[a] + dot(G[a][i], [q*z for z in Z])
        remainder = dZ[i][a] + U[a] * dot(H[i], Z) + Z[a] * dot(U, H[i])
        check("weighted connection", covariant, q * remainder)

    # F1: test the tilted multiplier as well as the time axis T.
    tilted_flux(Z)
    tilted_flux((F(1), F(-1), F(0), F(0)))
    # Test spacelike, null and timelike conormals, including a pure bad component.
    for sigma, radius in ((F(5,4), F(1)), (F(1), F(1)), (F(1), F(5,4))):
        defect = radius**2 - sigma**2
        for x, y, z1, z2 in (Z, (F(1),F(-1),F(0),F(0))):
            tangential = z1*z1 + z2*z2
            stress = sigma*(x*x+y*y+tangential)/2 + radius*x*y
            squares = ((sigma+radius)*(x+y)**2/4 + sigma*tangential/2
                       - defect*(x-y)**2/(4*(sigma+radius)))
            check("optical flux", stress, squares)

    dinv = [mat(lambda i, j: -pair(dg[a], inv[i], inv[j])) for a in I]
    frozen_transfer(p, q, inv, [H, *dg[1:]], Z, F(2, 5))
    frame_frequency(g, inv, dinv, G, Z, dZ, L)
    frozen_density(dlogq, G, Z, dZ, L, F(-3, 7), p)
    # F0-01 (8), the polarized symbol from (7.12) after adding the divergence.
    A = vec(lambda i: -sum(dinv[j][i][j] for j in I))
    raised = mat(lambda i, j: sum(inv[j][k] * dZ[k][i] for k in I))
    E = mat(lambda i, j: raised[i][j] + U[i]*dot(inv[j], mv(H, Z))
            + Z[i]*dot(inv[j], dlogq))
    for i, j in product(I, repeat=2):
        symbol = (raised[i][j] + raised[j][i] - sum(Z[k]*dinv[k][i][j] for k in I)
                  + A[i]*Z[j] + A[j]*Z[i])
        check("symmetric symbol", symbol, E[i][j] + E[j][i])

    # Differentiate the minimal equation. Choose a symmetric third jet T
    # with spatial triples and one-time triples zero, then solve for T_00i.
    T = [mat(lambda i, j: F(0)) for _ in I]
    for a in (1, 2, 3, 0):
        value = -(trace(dinv[a], H) + trace(inv, T[a])) / inv[0][0]
        T[a][0][0] = T[0][a][0] = T[0][0][a] = value
    theta = mat(lambda i, j: H[i][j] / q)
    D = [mat(lambda i, j: T[a][i][j] / q - dlogq[a] * theta[i][j]
             - sum(G[r][a][i] * theta[r][j] + G[r][a][j] * theta[i][r]
                   for r in I)) for a in I]
    for a, i, j in product(I, repeat=3):
        check("Codazzi", D[a][i][j], D[i][a][j])
    for j in I:
        check("div Θ", trace(inv, mat(lambda a, i: D[a][i][j])), 0)

    form = mv(theta, Z)
    df = mat(lambda i, j: dot(T[i][j], Z)/q - dlogq[i]*form[j] + dot(theta[j], dZ[i]))
    multiplier = vec(lambda i: L[i] - inv[0][i])
    weighted_current(g, inv, dg, dinv, dlogq, G, form, df, multiplier, dZ, p)

    # Compute curvature from the connection. All third derivatives cancel.
    dU = mat(lambda a, r: dot(dinv[a][r], p) + dot(inv[r], H[a]))
    # C[a][r] is the r component of D_a U.
    C = mat(lambda a, r: dU[a][r] + dot(G[r][a], U))
    R = {}
    for i, j, a, b in product(I, repeat=4):
        value = dot(g[i], C[a]) * H[b][j] - dot(g[i], C[b]) * H[a][j]
        check("Gauss", value, theta[i][a]*theta[j][b] - theta[i][b]*theta[j][a])
        R[i, j, a, b] = value
    Ric = mat(lambda j, b: sum(inv[i][a] * R[i, j, a, b] for i, a in product(I, repeat=2)))
    focus = sum(pair(theta, L, L) * pair(theta, e, e) - pair(theta, L, e)**2
                for e in screen)
    check("Ric_LL", pair(Ric, L, L), focus)

    # The vertical translation has normal component 1/q. Compare its
    # coordinate wave operator against the signed Jacobi potential Θ:Θ.
    d2qinv = mat(lambda i, j: (3 * dlogq[i] * dlogq[j] - dot(T[i][j], U)
                 - sum(S[l] * H[i][l] * H[j][l] for l in I) / q**2) / q)
    potential = trace(theta, mat(lambda i, j: pair(theta, inv[i], inv[j])))
    check("Jacobi translation", trace(inv, d2qinv) + potential / q, 0)
    commuted_divergence(inv, theta, Ric, R, potential)
    jacobi_density(q, inv, dinv, dlogq, d2qinv, potential, Z, dZ)
    endpoint_tangent(p, q, H, dlogq)
    local_graph_chart(p, q, H)
    cone_side(p, q, inv, Z)

    # Test a horizontal start and a nonconstant preceding plane. No equation on Ha.
    da, qa, ga, ia, V, ea = graph(rng)
    vertical_momentum(p, q, inv, da, qa, Z)
    vertical_comparison((p, q, inv), (da, qa, ia), Z, dZ[0], dZ[1])
    vertical_comparison((p, q, inv), (da, qa, ia), Z, Z, dZ[2])
    Ha = hessian(rng)
    mixed_variation(p, q, inv, H, T, dinv, Z, da, dZ, Ha)
    corrected_current((p, q, inv, H), (da, qa, ia, Ha), dinv, dlogq, Z, dZ)
    zero = mat(lambda i, j: F(0))
    signed_normal_change(inv, potential, (p, q, H, T), (da, qa, Ha, [zero]*4))
    frame_step(zero[0], F(1), zero, p, q, H, Z, zero)
    frame_step(da, qa, Ha, p, q, H, Z, dZ)

    # Background graph a and affine null covector du at the test point.
    du = mv(ga, V)
    affine_coordinates(p, q, inv, da, V, du, H, T, D)
    c = dot(da, V)
    dh = vec(lambda i: p[i] - da[i])
    xi = vec(lambda i: du[i] + c * dh[i])
    check("background eikonal", pair(ia, du, du), 0)
    check("corrected phase before h dc", pair(inv, xi, xi), -dot(V, dh)**2 / q**2)

    # Prescribe D²_a u annihilating V. Subtract h □_g c on both sides
    # of the transport identity, so no arbitrary third optical jet is needed.
    e = mv(ga, ea[0])
    f = mv(ga, ea[1])
    B = mat(lambda i, j: e[i]*e[j] - 2*f[i]*f[j] + du[i]*f[j] + f[i]*du[j])
    Hu = mat(lambda i, j: B[i][j] + c * Ha[i][j])
    check("differentiated eikonal", mv(B, V), [0]*4)
    dc = mv(Ha, V)
    dV = mat(lambda i, j: F(0))
    for i in I:
        dga = mat(lambda j, l: Ha[i][j]*da[l] + da[j]*Ha[i][l])
        dV[i] = mv(ia, vec(lambda j: Hu[i][j] - dot(dga[j], V)))
        dc[i] += dot(da, dV[i])
    optical_riccati(da, qa, ia, Ha, V, B, dV, dc)
    h = F(-2, 13)
    dv = vec(lambda i: xi[i] + h*dc[i])
    check("full corrected defect", pair(inv, dv, dv),
          -dot(V, dh)**2/q**2 + 2*h*pair(inv, xi, dc) + h**2*pair(inv, dc, dc))
    residual = mat(lambda i, j: Hu[i][j] + c*(H[i][j] - Ha[i][j])
                   + dc[i]*dh[j] + dh[i]*dc[j])
    check("corrected transport", trace(inv, residual), trace(inv, B) + 2*pair(inv, dc, dh))
    return focus, dot(V, dh)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--samples", type=int, default=12)
    parser.add_argument("--seed", type=int, default=11)
    args = parser.parse_args()
    if args.samples < 1:
        parser.error("use at least one sample")
    rng = Random(args.seed)
    # Q=1 and g_00=3. The spatial block of the spacetime inverse is indefinite.
    tilted = list(map(F, (2, 2, 0, 0)))
    inverse = mat(lambda i, j: S[i]*(F(i == j)-tilted[i]*tilted[j]*S[j]))
    vertical_momentum(tilted, F(1), inverse, [F(0)]*4, F(1), list(map(F, (1, -1, 2, 3))))
    tilted_plane()
    affine_return_tests()
    regularized_energy_tests()
    commuted_slot_tests()
    forced_variation_tests()
    smooth_comparison_tests()
    endpoint_limit_tests()
    dispersion_tests()
    three_wave_curl()
    projected_oneform_tests()
    for index in range(args.samples):
        try:
            trial(rng)
        except AssertionError as err:
            raise SystemExit(f"seed {args.seed}, sample {index+1}: {err}") from err
    print(f"PASS  {args.samples} rational jets (seed {args.seed})")
    print("  metric, harmonic trace, Codazzi, div Θ, Gauss, Ric_LL, Jacobi sign")
    print("  frame projection and derivative, weighted connection, symmetric symbol")
    print("  tilted optical flux, radial variation, weighted current and solved divergence")
    print("  frozen chord, density, scalar wave, Hamilton frame derivative and both roots")
    print("  full optical Riccati, corrected eikonal, transport and frozen density")
    print("  commuted Codazzi divergence, forced Jacobi density and normal momentum")
    print("  endpoint tangent, shrinking cone flux and tilted plane characteristics")
    print("  affine shift, vertical density Hessian, projected chord and optical defect")
    print("  symmetrizer, normalized time derivatives, covariant jets and affine momenta")
    print("  local graph scaling, time reflection, metric and second form pullbacks")
    print("  weak graph current and nonzero divergence")
    print("  graph frame recurrence versus ambient projection in all four rows")
    print("  signed two-branch Cauchy matrix with affine time and spatial rows")
    print("  flat meridian identity and transverse walk moments")
    print("  affine connection increments, solved frame divergence/curl and three-wave curl")
    print("  signed chord Jacobian, frozen time jump and cutoff current divergence")
    print("  transverse curl cost and left-scaled two-component trace inverse")
    print("  affine return of the time component, null lapse and signed time fluxes")
    print("  tilted symmetric energy, signed cubic mean and lifted gradient defect")
    print("  tilted covariant jet, old and final curvature slots, null curl and zero-plane mean")
    print("  shifted forcing, translation sign, antisymmetric density and time-space curl")
    print("  both cone orientations, side measure, characteristic profiles and averaged forms")
    print("  tilted mixed acceleration, frame cancellation and signed potential at zero slope")
    print("  normalized velocity, tilted momentum flux and both elapsed time signs")
    print("  physical symmetrizer, corrected current and time face, terminal shift and mixed symbol")
    print("  vector Jacobi equation, signed unit normal difference and potential cancellation")
    print("  two-graph momentum, moving face, adjoint pairing and symmetric mixed flux")
    print("  differentiated mixed flux, frozen translations and full derivative recurrence")
    print("Finite algebra checks only. No regularity or propagation estimate follows.")


if __name__ == "__main__":
    main()
