"""Local consistency checks for the two-dimensional notes, standard library only."""
from fractions import Fraction as F
from pathlib import Path
from math import comb, isclose
import re

ROOT = Path(__file__).resolve().parents[1]

def check(ok, message):
    if not ok:
        raise SystemExit("FAIL  " + str(message))

def arithmetic():
    alpha, beta = F(1,3), F(2,3)
    check(2*beta-alpha == 1 and 1-beta-alpha == 0, "phase and packet scales")
    local = F(3,4)
    check(1-F(1,4) == local, "recovery time indicator")
    check(F(2)-16*F(1,5) == -F(6,5), "smooth separated pair")
    for g in [F(1,3), F(5,14), F(3,8)]:
        check(2-2*g <= F(3,2) and 2-2*g <= 2-g, "coarse slope product")
        pair = -g + F(1,2)*(2-F(4,5)*(2+g))
        check(pair == (1-7*g)/5 and pair <= -F(4,15), "rough separated pair")
        check(1-4*g < 0, "chord remainder")
        check(1-g <= local and 1-2*g <= local-g, "commutator")
        slope = 1+g-local-alpha/4
        check(slope-F(1,2)==g-F(1,3), "series margin")
        check((slope > F(1,2)) == (g > F(1,3)), "endpoint distinction")
    check(slope == F(13,24) and slope-F(1,2) == F(1,24), "AIT endpoint")
    check(F(3,7)*(local+alpha/4)-g == -F(1,56), "original Jacobi interpolation")
    print("PASS  slab, phase, pair, trace, commutator and summation powers")

def disk():
    # E[Y_1^(2k)] for the disk density dy/(2 pi sqrt(1-|y|^2)).
    radial = F(1)
    for k in range(12):
        if k:
            radial *= F(2*k,2*k+1)
        angular = F(comb(2*k,k),4**k)
        check(radial*angular == F(1,2*k+1), "disk sine multiplier term "+str(k))
    print("PASS  12 even moments of the frozen two-dimensional disk kernel")

def propagation():
    base = F(1,3)
    for sigma in [base, F(3,8), F(5,14), F(1,2), F(7,8)]:
        beta = sigma + (1-sigma)*base
        check(beta-sigma >= F(1,24), "coefficient commutator")
        check(F(3,4)-sigma - (1-sigma-base) == F(1,12), "reconstruction gain")
        check(sigma+1-(F(3,4)+F(1,12)) == sigma+F(1,6), "slope weight")
        # D02 (5), including translations below all the model low scales.
        s = float(sigma)
        for k in [0, 2, 19, 80]:
            eta = 2.0**(-k)
            mass = sum(2.0**(-s*n)*min(1,eta*2.0**n) for n in range(-450,451))
            ratio = 1/(1-2**(s-1))+1/(2**s-1)
            check(isclose(mass/eta**s,ratio,rel_tol=1e-12), "translation kernel")
    check(base+F(1,6) == F(1,2), "slope square sum")
    check(F(7,8)-F(5,6) == F(1,24), "smooth continuation")
    # Separate time peaks distinguish a slice norm from a sum of block suprema.
    samples = [[int(t==j) for j in range(12)] for t in range(12)]
    sup_sum = max(sum(row) for row in samples)
    sum_sup = sum(max(block) for block in zip(*samples))
    check((sup_sum,sum_sup) == (1,12), "order of square sum and time supremum")
    print("PASS  D02 translation tails, mixed norm order, endpoint and continuation powers")

def stability():
    g, gain = F(1,3), F(3,4)+F(1,12)
    check(1-g <= F(3,4) and gain == F(5,6), "D03a recovery and partition")
    # Project both canonical inputs. Compare the two endpoint state bounds
    # after weighting either output as in D03b (5), including the unit ball.
    for j in [0,1,4,11,30]:
        for k in [0,1,5,12,29]:
            for b in [0,1]:
                en = (F(1,2)-b)*j + (b-F(1,2))*k
                st = (gain-g-b)*j + (b-F(1,2))*k
                check(en==st, "canonical block conversion")
            check(min(en,-en)==-F(abs(j-k),2), "canonical summation")
    wave, form = F(3,5), F(2,5)
    check(wave*g-(1-wave)/2==0 and form/2-(1-form)*g==0, "zero block powers")
    t, x, u, y = wave/4, (1-wave)/2, form/4, (1-form)/2
    check((t,x,u,y)==(F(3,20),F(1,5),F(1,10),F(3,10)), "two exact pairs")
    check(2*wave+2*form==2 and F(5,6)*form==g, "four-factor Holder threshold")
    check(2*y+x==1-x and (1-t)-(2*u+t)==F(1,2), "Jacobi product")
    check((F(5,7)*t, F(5,7)*x+F(2,7)/4)==(F(3,28),F(3,14)), "D03 original pair")
    check((t-(1-t),t-F(7,8))==(-F(7,10),-F(29,40)), "retarded sum powers")
    check(F(5,14)-g==F(1,42), "loss with original form pair")
    for s in [F(7,3), F(19,8)]:
        check(s-F(1,2)>0 and F(23,8)-s>=F(1,2), "top norm geometric tails")
    a = F(4,3)-F(1,2)
    check(a==F(5,6) and a*g+(1-a)*F(4,3)==F(1,2), "velocity defect and time increment")
    print("PASS  D03 trace blocks, mixed norms, Jacobi product and time slicing powers")

def chord():
    # Exact arithmetic on flat-base graphs. Freeze a timelike, spacelike
    # or null slope and test the ambient normal correction at another slope.
    signs = (-1,1,1)
    slopes = [((F(3,5),0,0), F(4,5)), ((0,F(3,4),0), F(5,4)),
              ((-F(2,3),F(2,3),0), F(1)), ((0,0,0), F(1))]
    def inner(a,b,weights=signs):
        return sum(e*x*y for e,x,y in zip(weights,a,b))
    for v,d in slopes:
        check(1+inner(v,v)==d*d,"frozen graph density")
        # e = I - v^sharp tensor v / (sqrt(Q) (1+sqrt(Q))).
        frame = [[int(i==a)-signs[i]*v[i]*v[a]/(d*(1+d)) for i in range(3)]
                 for a in range(3)]
        dot = lambda a,b: sum(x*y for x,y in zip(a,b))
        lifts = [e+[dot(e,v)] for e in frame]
        proj = [[signs[a]*h*x for h,x in zip((*signs,1),e)] for a,e in enumerate(lifts)]
        for q,r in slopes:
            normal = [-h*x/r for h,x in zip(signs,q)]+[1/r]
            covectors = [[w[i]+w[3]*q[i] for i in range(3)] for w in proj]
            for a,w in enumerate(proj):
                for b,u in enumerate(proj):
                    check(dot(w,lifts[b])==int(a==b),"projection on partial lift")
                    A,B = covectors[a],covectors[b]
                    metric = inner(A,B)-inner(A,q)*inner(B,q)/(r*r)
                    trace = signs[a]*int(a==b)-dot(w,normal)*dot(u,normal)
                    check(metric==trace,"signed chord projection")
    print("PASS  D03a normal projection at 16 pairs of rational slopes")

def physical_charts():
    # Put the spatial plane slope along x^1. All fields in this test
    # are rational, including sqrt(1+b^2), n and the two coarea factors.
    dot = lambda x,y: sum(a*b for a,b in zip(x,y))
    cases = sides = null_sides = 0
    for b,d in [(F(0),F(1)),(F(3,4),F(5,4)),(F(4,3),F(5,3)),(F(12,5),F(13,5))]:
        for speed,n in [(F(0),F(1)),(F(3,5),F(4,5)),(-F(4,5),F(3,5)),
                        (F(4,5),F(3,5)),(F(12,13),F(5,13))]:
            a = d*speed
            p = (a,b,F(0))
            beta = a*b/(d*d)
            Q = 1-a*a+b*b
            check(d*d==1+b*b and Q==(n*d)**2, "plane density")
            check(0<n<=1 and abs(beta)<1, "physical time and shift")

            def chart(x):
                return (n*x[0], d*(x[1]+beta*x[0]), x[2])

            def covector(x):
                return ((x[0]-beta*x[1])/n, x[1]/d, x[2])

            for tangent in [(1,0,0),(1,-1,0),(2,3,4)]:
                t,x,y = chart(tangent)
                T,X,Y = tangent
                check(-t*t+x*x+y*y == -T*T+X*X+Y*Y+dot(p,tangent)**2,
                      "affine graph metric")
            # Test g_q(C P^sharp) = Q(P) C^{-T}P for a perturbed graph.
            ell = covector(p)
            for r in [(F(0),)*3,(F(1,80),-F(1,91),F(1,76))]:
                P = tuple(pi+ri for pi,ri in zip(p,r))
                Z = (-P[0],P[1],P[2])
                den = 1+dot(P,Z)
                check(den>0,"perturbed margin in density test")
                z,q = chart(Z),covector(r)
                low = (-z[0],z[1],z[2])
                for i in range(3):
                    lhs = low[i]+ell[i]*dot(q,z)+q[i]*dot(ell,z)+q[i]*dot(q,z)
                    check(lhs==den*covector(P)[i],"physical flux density")
                cases += 1

            for sign in [-1,1]:
                for x,y in [(1,0),(-1,0),(0,1),(0,-1)]:
                    A = (1-sign*beta*x)/n
                    B = 1/d if x else F(1)
                    check(A>=B>0 and A*A-B*B==(b*x-sign*a)**2/Q,
                          "signed physical conormal")
                    for w in [(1,2,3),(1,-1,0),(-3,0,4),(0,0,0)]:
                        T,N1,N2 = covector(w)
                        energy = (T*T+N1*N1+N2*N2)/2
                        N = -sign*(x*N1/d+y*N2)/B
                        J0 = energy/n
                        J1 = -beta*J0-T*N1/d
                        J2 = -T*N2
                        tangent = N2 if x else N1
                        density = J0+sign*(x*J1+y*J2)
                        squares = (A+B)*(T+N)**2/4+(A-B)*(T-N)**2/4+A*tangent**2/2
                        check(density==squares>=0,"side flux and null decomposition")
                        if A==B:
                            null_sides += 1
                            check(n*density/B == n*((T+N)**2+tangent**2)/2, "null coarea")
                        sides += 1
    check(null_sides>0,"characteristic examples")
    print(f"PASS  D04 physical flux on {cases} charts and {sides} oriented side tests ({null_sides} null)")

def general_data():
    # n=2 spatial dimensions. Height is divided by R under dilation.
    for g in [F(1,3),F(3,8)]:
        check(1+g-F(2,2)==g and 1-F(2,2)==0, "cell seminorm and scale-zero term")
        check(g<1 and 2-2*g>0, "local low frequency test")
    check(1/F(1,3)==3, "radius from slope smallness")
    check(F(4,3)-F(1,2)==F(1,3)+F(1,2)==F(5,6), "localized defect")
    check(1+F(5,6)-1==F(5,6), "terminal time summation")
    check(-F(1,3)-F(1,2)-1==-F(11,6), "velocity point sample test")
    for a,b,expected in [(F(20,3),F(5),F(9,20)),(F(8),F(14,3),F(25,56))]:
        check(2-(1+1/a+2/b)==expected,"physical mixed norm scaling")
    print("PASS  D04 cell, localized comparison, lifespan and mixed norm powers")

def fixed_time_powers():
    g, theta = F(1,3), F(4,5)
    check({F(2**(2*j),2**(3*(2*j//3))) for j in range(1,101)}=={1,2,4},
          "rounded trace scales")
    check(F(3,2)-(1+g)==F(1,6), "large tail in exponential")
    check(1-4*g==-F(1,3), "Schur cost of chord remainder")
    check([2+n*(theta-1) for n in [11,16]]==[-F(1,5),-F(6,5)], "smoothed blocks")
    loss = 2-(2+g)*theta
    check(loss==F(2,15) and -g+loss/2==-F(4,15), "restricted return path")
    check(3-(2+g)*theta-2*g==F(7,15), "absolute return loss")
    check(-g+(1-g)/2==0, "direct Schur at actual separation")
    # Dyadic frequency squares on a grid straddling the origin. Test
    # disjoint assignments and the bounded partner count including ties.
    grid = [(x,y) for x in range(-6,7) for y in range(-6,7)]
    def distance(a,b):
        return max(abs(u-v) for u,v in zip(a,b))
    def parent(a):
        return (a[0]//2,a[1]//2)
    partners = {}
    for a in grid:
        for b in grid:
            u,v = a,b
            number = int(distance(a,b)<=1)
            for k in range(5):
                if distance(u,v)>1 and distance(parent(u),parent(v))<=1:
                    number += 1
                    partners.setdefault((k,u),set()).add(v)
                    check(distance(u,v)<=3,"pair diameter")
                u,v = parent(u),parent(v)
            check(number==1,"unique pair side")
    check(max(map(len,partners.values()))==27,"partner count")
    print("PASS  D05 scaled powers and dyadic frequency pairs")

def fixed_time_identities():
    # Homogeneous model U and C with spatial polynomials. Exact segment
    # averages of their spatial derivatives use the midpoint.
    def dot(x,y):
        return sum(u*v for u,v in zip(x,y))
    def h(x):
        return (x[0]*x[1]-x[0]+2*x[1])/80
    def U(x,xi,r):
        return dot(x,xi)+(x[0]**2*xi[1]-x[1]*r)/100
    def C(x,xi,r):
        return x[0]*xi[0]+(1+x[1]**2)*r
    points = [(F(0),F(0)), (F(1,2),F(-2,3)),(-F(1,3),F(1,2))]
    count = 0
    for x in points:
        for y in points:
            a,b = ((u+v)/2 for u,v in zip(x,y))
            chord = [(b-1)/80,(a+2)/80]
            delta = [x[i]-y[i] for i in range(2)]
            check(dot(chord,delta)==h(x)-h(y),"chord gradient")
            for u,v,r in [(3,4,5),(-3,-4,5),(-5,12,13),(0,-1,1)]:
                xi = (F(u),F(v))
                for sign in [-1,1]:
                    z = sign*r
                    dr = [w/z for w in xi]
                    grad_C = [x[0]+(1+x[1]**2)*dr[0],(1+x[1]**2)*dr[1]]
                    matrix = [[h(y),2*a/100],
                              [(-F(1,100)+2*b*h(y))*w for w in dr]]
                    for i in range(2):
                        for j in range(2):
                            matrix[i][j] += int(i==j)+chord[i]*grad_C[j]
                    mapped = [dot(row,xi) for row in matrix]
                    phase = U(x,xi,z)-U(y,xi,z)+h(x)*C(x,xi,z)-h(y)*C(y,xi,z)
                    check(dot(delta,mapped)==phase,"linearized chord map")
                    det = matrix[0][0]*matrix[1][1]-matrix[0][1]*matrix[1][0]
                    check(det>0,"oriented determinant")
                    for lam in [1,4,128]:
                        d = lam**2+dot(xi,xi)
                        e = lam**2+dot(mapped,mapped)
                        s = (e-d)/d
                        check(abs(s)<F(1,2),"weight expansion range")
                        poly = sum((k+1)*(-s)**k for k in range(7))
                        error = det*abs((d/e)**2-poly)
                        tail = abs(s)**7*(8-7*abs(s))/(1-abs(s))**2
                        check(error<=det*tail,"relative weight remainder")
                    count += 1
                # Spatial rows divided by i. Velocity row is real.
                rows = [(1,sign*r,u,v) for sign in [-1,1]]
                product = [[sum(c[i]*c[j] for c in rows) for j in range(2)] for i in range(4)]
                check(product==[[2,0],[0,2*(u*u+v*v)],[2*u,0],[2*v,0]], "signed matrix")
    print(f"PASS  D05 chord, determinant, weight series and signed columns ({count} cases)")

def coarse_scales():
    # Powers on the two absolute contributions after splitting at N.
    # A monomial is recorded by (power of M, power of epsilon, power of B).
    N = (F(6,5), F(6,5), -F(6,5))
    lo = (N[0], N[1], N[2]+2)
    hi = tuple(t-2*u/3 for t,u in zip((2,2,0), N))
    check(lo==hi==(F(6,5), F(6,5), F(4,5)), "two parts at N")
    check(lo==tuple((4*p+q)/F(5) for p,q in zip((F(3,2),0,1),(0,6,0))),
          "weighted product with sixth power")
    # mu = Lambda_0 M^3 alpha^{-6}. Exponents are in M, alpha, Lambda_0.
    mu = (3,-6,1)
    coarse = tuple(t-F(2,3)*u for t,u in zip((2,2,0),mu))
    budget = tuple(t-F(5,6)*u for t,u in zip((F(5,2),1,0),mu))
    check(coarse==(0,6,-F(2,3)) and budget==(0,6,-F(5,6)),
          "sharp additive remainder on tilted data")
    for j in range(1,60):
        M, lam = 2**(2*j//3), 2**j
        for d in (F(1,M**3), F(1,lam), F(1,2**((j+2)//3))):
            P = 1 + M*d
            check(M*P <= 2*lam and 0 < M*d/P < 1, "scaled label derivative")
            check(P/M==F(1,M)+d,"unscaled first label")
    print("PASS  D06 interval, label and sharp additive powers")

def coarse_jets():
    # Differentiate H(Y,Y)=0 twice to recover time slots of the
    # optical jet. Use those slots to test the covariant transport.
    from itertools import product
    I = range(3)
    def vec(f):
        return [f(i) for i in I]
    def mat(f):
        return [[f(i,j) for j in I] for i in I]
    def dot(x,y):
        return sum(a*b for a,b in zip(x,y))
    def mv(A,x):
        return [dot(row,x) for row in A]
    def pair(x,H,y):
        return dot(x,mv(H,y))
    def inv(A):
        rows = [list(row)+vec(lambda j:F(i==j)) for i,row in enumerate(A)]
        for i in I:
            pivot = rows[i][i]
            check(pivot!=0,"nonzero metric pivot")
            rows[i] = [a/pivot for a in rows[i]]
            for j in I:
                if j!=i:
                    rows[j] = [a-rows[j][i]*b for a,b in zip(rows[j],rows[i])]
        return [row[3:] for row in rows]
    m = mat(lambda i,j:F((-1 if i==0 else 1)*int(i==j)))
    def metric(ell,v):
        return mat(lambda i,j:m[i][j]+ell[i]*v[j]+v[i]*(ell[j]+v[j]))
    cases = curved = 0
    for r,anchor in product(range(1,13),(True,False)):
        # Choose V^0=1 and solve g_v(V,V)=0 for ell_0.
        t = F((-1)**r,40+r)
        c = F(1) + t*F((r%5)-2,8)
        V = [F(1), F(3,5)*c, F(4,5)*c]
        ell = [0, F(1,11), -F(1,9)]
        ell[0] = (1-c*c-t*t)/(2*t)-dot(ell,V)
        v = [0,F(1,30+r),F(-1,50-r)]
        v[0] = t-dot(v,V)
        g = metric(ell,v)
        H = inv(g)
        Y = mv(g,V)
        check(mv(H,Y)==V and dot(Y,V)==0 and H[0][0]<0,"future coarse covector")
        z = vec(lambda i:ell[i]+v[i])
        U = mv(H,z)
        a2 = 1-dot(z,U)
        C = dot(z,V)
        check(a2>0 and C==dot(Y,U),"coarse vertical")
        J = mat(lambda i,j:F((i+1)*(j+1)+r+int(i==j),13+r))
        T = [[[F(2+i*j*k+i+j+k,17+r) for k in I] for j in I] for i in I]
        dg = [mat(lambda i,j:J[k][i]*z[j]+J[k][j]*z[i]) for k in I]
        # Unknown second derivatives involving t are solved last.
        Y1 = mat(lambda i,j:F(0) if anchor or i*j==0 else F(i+j+r,12+i*j))
        for i in (1,2,0):
            Y1[i][0] = Y1[0][i] = pair(V,dg[i],V)/2-dot(V,Y1[i])
        S = mat(lambda i,j:Y1[i][j]-C*J[i][j])
        check(mv(S,V)==[0]*3,"all Hessian slots")
        if anchor:
            check(S[0][0]==-C*pair([0,*V[1:]],J,[0,*V[1:]]),"time-time slot")
        dV = [mv(H,vec(lambda a:Y1[i][a]-dot(dg[i][a],V))) for i in I]
        dC = vec(lambda i:dot(J[i],V)+dot(z,dV[i]))
        check(dC==vec(lambda i:dot(S[i],U)+a2*dot(J[i],V)), "derivative of C")
        for i,j in product(I,I):
            ddg = mat(lambda a,b:T[i][j][a]*z[b]+T[i][j][b]*z[a]
                            +J[i][a]*J[j][b]+J[i][b]*J[j][a])
            # V^rho partial_rho partial_ij U, from the twice differentiated null relation.
            vY2 = pair(V,ddg,V)/2-pair(dV[i],g,dV[j])
            vS = vY2-dot(dC,V)*J[i][j]-C*dot(T[i][j],V)
            cov = vS-dot(J[i],V)*dot(S[j],U)-dot(J[j],V)*dot(S[i],U)
            curvature = a2*(J[i][j]*pair(V,J,V)-dot(J[i],V)*dot(J[j],V))
            check(cov==-pair(S[i],H,S[j])-curvature,"Riccati and Gauss signs")
            curved += int(curvature!=0)
        dh = [F(1,70),F(1,100+r),F(-1,51)]
        q = vec(lambda i:v[i]+dh[i])
        Hq = inv(metric(ell,q))
        zq = vec(lambda i:ell[i]+q[i])
        Uq = mv(Hq,zq)
        aq2 = 1-dot(zq,Uq)
        y = vec(lambda i:Y[i]+C*dh[i])
        check(mv(Hq,y)==vec(lambda i:V[i]-Uq[i]*dot(V,dh)), "ambient tangent vector")
        check(pair(y,Hq,y)==-aq2*dot(V,dh)**2 < 0,"normal squared")
        # The wave trace is taken on the true graph. Make the full jet Hq-trace free.
        def trace(A):
            return sum(Hq[i][j]*A[i][j] for i,j in product(I,I))
        full = mat(lambda i,j:F(r+i*j-i-j,101))
        full[0][0] -= trace(full)/Hq[0][0]
        check(trace(full)==0 and trace(J)!=0,"D26 distinct traces")
        h = F((-1)**r,17+r)
        d2h = mat(lambda i,j:full[i][j]-J[i][j])
        # Formula (7.4) is algebraic in the second jet of the correction.
        d2C = mat(lambda i,j:F(i*j+i+j+2,67+r))
        dphase = vec(lambda i:y[i]+h*dC[i])
        d2phase = mat(lambda i,j:Y1[i][j]+C*d2h[i][j]+dh[i]*dC[j]+dh[j]*dC[i]+h*d2C[i][j])
        principal = -aq2*dot(V,dh)**2+2*h*pair(y,Hq,dC)+h*h*pair(dC,Hq,dC)
        wave = trace(S)+2*pair(dC,Hq,dh)+h*trace(d2C)
        for sign in (-1,1):
            lam = 2**r
            signed = vec(lambda i:sign*lam*dphase[i])
            signed2 = mat(lambda i,j:sign*lam*d2phase[i][j])
            check(-pair(signed,Hq,signed)/lam==-lam*principal and
                  trace(signed2)/lam==sign*wave,"D26 signed wave multiplier")
        cases += 1
    check(curved>0,"nonzero curvature")
    print(f"PASS  D06 {cases} rational optical jets and {curved} nonzero curvature slots")

def angular_powers():
    # The two bounds for Delta(hc) intersect at S0=M^{-1}.
    for j in range(1,90):
        M, lam = 2**(2*j//3), 2**j
        check(lam**2 <= 4*M**3, "dyadic rounding at the angular scale")
        for S in (F(1,lam**2), F(1,M), F(1), F(lam)):
            # Cubed powers avoid a floating-point fractional exponent.
            k3 = F(1,M)*min(1,1/(M*S))**3
            check((lam*S)**3*k3**2 <= 8, "frequency width suffices")
            check((M*S)**3*k3 <= F(1,M), "exceptional interval")
        for m in (F(1,lam**2), F(1,lam), F(1,2**((j+2)//3))):
            angle2 = min(1,1/(lam*m))
            check(lam**4*m*angle2 == lam**3*min(1,lam*m),"flat sector lower bound")
            check(M+M**2*m <= 2*lam,"scaled angular derivative")
    check(F(2)-F(1,2)==F(3,2) and F(3,2)/2==F(3,4), "paired radial power")
    check(F(1,2)-2 < 0, "angular strip summation")
    for m in range(-9,10):
        for n in range(m,10):
            check(3*(n+m)==-(n-m)+4*n+2*m,"time level-set identity")
    check(F(1,2)-F(2,3)==-F(1,6), "quadratic derivative error")
    print("PASS  D07 angular, time convolution and sharp packet powers")

def angular_identities():
    # Local algebra of the two label maps. B has label-first rows.
    # B_theta has range in the tangent line of the label circle.
    from itertools import product
    I = range(2)
    dot = lambda x,y: sum(u*v for u,v in zip(x,y))
    add = lambda *xs: [sum(a) for a in zip(*xs)]
    mul = lambda a,x: [a*u for u in x]
    mat = lambda f: [[f(i,j) for j in I] for i in I]
    mv = lambda A,x: [dot(row,x) for row in A]
    col = lambda A,k: [row[k] for row in A]
    mm = lambda A,B: mat(lambda i,j:dot(A[i],col(B,j)))
    det = lambda A:A[0][0]*A[1][1]-A[1][0]*A[0][1]
    inv = lambda A:mat(lambda i,j:(-1 if i!=j else 1)*A[1-j][1-i]/det(A))
    rational = [(3,4,5),(-3,4,5),(0,1,1),(5,-12,13)]
    count = 0
    for (a,b,c),n in product(rational,range(1,13)):
        o = [F(a,c),F(b,c)]
        t = [-o[1],o[0]]
        B = mat(lambda i,j:F(i==j)+F(n+i-2*j,200+5*i+3*j))
        Bp = mat(lambda i,j:t[i]*F(n-2*j,7))
        A = mm(Bp,inv(B))
        logder = sum(dot(col(inv(B),i),Bp[i]) for i in I)
        check(logder==dot(t,mv(A,t)), "trace in rotating frame")
        same = mat(lambda i,j:B[i][j]+Bp[i][j])
        check((det(same)-det(B))/det(B)==logder,"rank-one determinant derivative")
        r = [F(n,3),F(3-n,7)]
        a11, a21 = dot(o,mv(B,o)),dot(t,mv(B,o))
        check(a11>0 and det(B)>0,"oriented polar elimination")
        check(dot(t,mv(B,r))-a21*dot(o,mv(B,r))/a11
              ==det(B)*dot(t,r)/a11,"integrating factor coefficient")
        w = add(o,[F(n,300), F(-1,80)])
        W = [F(1,3),F(-1,7)]
        h,ht,hx = F(n,800),F(2,150),[F(-1,63),F(n,750)]
        G = mat(lambda i,j:F(i-2*j+n,38))
        Wx = mat(lambda i,j:F(1+i+j+n,39))
        Wt = [F(1,6),F(-1,4)]
        Bx = [mat(lambda i,j:F(n+i+j+k,61)) for k in I]
        Bt = mat(lambda i,j:-mm(B,G)[i][j]-sum(w[k]*Bx[k][i][j] for k in I))
        # Direct time and spatial derivatives of Z + h B W.
        Zt = add(mul(-1,mv(B,w)),mul(ht,mv(B,W)),mul(h,mv(Bt,W)),mul(h,mv(B,Wt)))
        D = mat(lambda i,k:B[i][k]+hx[k]*mv(B,W)[i]
                +h*(mv(Bx[k],W)[i]+mv(B,col(Wx,k))[i]))
        E = mat(lambda i,k:W[i]*hx[k]+h*(mv(mm(inv(B),Bx[k]),W)[i]+Wx[i][k]))
        C = mat(lambda i,k:F(i==k)+E[i][k])
        check(det(D)>0 and D==mm(B,C),"corrected label derivative")
        R = add(mul(ht+dot(hx,w),W),mul(h,add(Wt,mv(Wx,w),mul(-1,mv(G,W)))))
        corrected = add(w,mul(-1,mv(inv(C),R)))
        check(add(Zt,mv(D,corrected))==[0,0],"corrected velocity")
        count += 1
    print(f"PASS  D07 polar, determinant and corrected transport identities ({count} cases)")

def frame_chord():
    # Work with rational slopes and their directional derivatives. Test
    # the identities before taking a matrix square root or estimating.
    from itertools import product
    I = range(3)
    def vec(f):
        return [f(i) for i in I]
    def mat(f):
        return [vec(lambda j:f(i,j)) for i in I]
    def dot(x,y):
        return sum(a*b for a,b in zip(x,y))
    def add(*xs):
        return [sum(t) for t in zip(*xs)]
    def mul(a,x):
        return [a*b for b in x]
    def mv(A,x):
        return [dot(row,x) for row in A]
    def det(A):
        return sum(A[0][i]*(A[1][(i+1)%3]*A[2][(i+2)%3]
                            -A[1][(i+2)%3]*A[2][(i+1)%3]) for i in I)
    def inv(A):
        d = det(A)
        check(d<0, "Lorentzian graph determinant")
        def entry(i,j):
            a,b = (j+1)%3,(j+2)%3
            u,v = (i+1)%3,(i+2)%3
            return (A[a][u]*A[b][v]-A[b][u]*A[a][v])/d
        return mat(entry)
    m = mat(lambda i,j:F(i==j)*(-1 if i==0 else 1))
    base = [(0,0,0),(F(3,10),F(3,5),0),(-F(2,5),0,F(1,4))]
    slopes = [(0,0,0),(F(1,9),0,0),(0,F(1,8),0),(-F(1,7),F(1,7),0),
              (F(1,20),F(2,15),-F(1,11))]
    signs = set()
    count = 0
    for ell,old,v in product(base,slopes,slopes):
        def graph(s):
            z = add(ell,s)
            g = mat(lambda i,j:m[i][j]+ell[i]*s[j]+s[i]*z[j])
            H = inv(g)
            U = mv(H,z)
            return g,H,U,1-dot(z,U)
        g0,H0,U0,a0 = graph(old)
        g,H,U,a = graph(v)
        w = add(v,mul(-1,old))
        linear = 1+dot(w,U0)
        quad = dot(w,mv(H0,w))
        signs.add((quad>0)-(quad<0))
        check(a0>0 and a>0 and linear>0, "upward normal and chord orientation")
        check(det(g)/det(g0)==linear**2+a0*quad, "signed density of the chord")
        def project(x):
            return add(x,mul(-dot(w,x),U))
        dv,du = [F(1,7),F(1,5),F(-3,8)], [F(-3,11),F(2,7),F(1,5)]
        z = add(ell,v)
        dg = mat(lambda i,j:dv[i]*z[j]+z[i]*dv[j])
        dU = mv(H,add(dv,mul(-1,mv(dg,U))))
        # D29. Differentiate z = e_hat^-1(h + U_old * excess) at
        # fixed chord. The test uses the initial tangent basis with
        # metric g0 instead of conjugating to an m-orthonormal one.
        skew = mat(lambda i,j:F(i-j,5))
        A = mat(lambda i,j:sum(H0[i][k]*skew[k][j] for k in I))
        h,excess = [F(3,4),F(-4,9),F(1,3)],F(2,11)
        chord = add(h,mul(excess,U0))
        base_z = add(ell,old)
        dg0 = mat(lambda i,j:du[i]*base_z[j]+base_z[i]*du[j])
        dU0 = mv(H0,add(du,mul(-1,mv(dg0,U0))))
        de = mat(lambda i,j:A[i][j]-U0[i]*du[j])
        variation = add(mul(-1,mv(de,chord)),mul(excess,dU0),mul(-dot(du,h),U0))
        check(variation==add(mul(-1,mv(A,chord)),mul(a0*excess,mv(H0,du))),
              "D29 moving tangent projection")
        check(det(g)/det(g0)==a0/a and a*linear**2/a0==1-a*quad,
              "D29 normal pairing and signed volume ratio")
        # In unit-density integration by parts the connection contributes
        # only its trace. Invert the chord differential on the excess row.
        check(sum(A[i][i] for i in I)==0, "D29 connection trace in mass")
        inverse_map = mat(lambda i,j:F(i==j)-U0[i]*w[j]/linear)
        lifted = mv(inverse_map,h)
        check(add(lifted,mul(dot(w,lifted),U0))==h and
              dot(w,lifted)==dot(w,h)/linear, "D29 mass integration by parts")
        # The normalized momentum derivative is rho * a_v^2 * H_v.
        # Divide by rho and use a symmetric Hessian jet with H_v trace zero.
        check(add(dU,mul(dot(U,dv),U))==mul(a,mv(H,dv)), "D29 Hessian of density")
        Q = mat(lambda i,j:F(3+i+j+2*i*j,11+i+j))
        Q[0][0] = -sum(H[i][j]*Q[i][j] for i,j in product(I,I) if i+j)/H[0][0]
        source = vec(lambda i:a*mv(H,Q[i])[i])
        # The reference momentum can be any constant in this identity.
        diff = add(U,mul(F(-5,4),U0))
        energy_t = dot(diff,Q[0])-Q[0][0]*diff[0]-w[0]*source[0]
        check(energy_t==sum(Q[i][0]*diff[i]+w[0]*source[i] for i in (1,2)),
              "D29 relative energy flux sign")
        for A in I:
            Y = vec(lambda i:F(i==A)+F(i+1,9+A))
            dY = vec(lambda i:F(2-A,7+i))
            Z = project(Y)
            check(dot(Z,mv(g,Z))==dot(Y,mv(g0,Y))-a*dot(w,Y)**2, "Gram decrement")
            dZ = add(project(dY),mul(-dot(w,Y),dU),mul(dot(add(du,mul(-1,dv)),Y),U))
            old_D = add(dY,mul(dot(du,Y),U0))
            new_D = add(dZ,mul(dot(dv,Z),U))
            check(new_D==add(project(old_D),mul(a0*dot(du,Y),mv(H,w)),
                              mul(-a*dot(w,Y),mv(H,dv))), "projected covariant derivative")
        # J[i][j] = D_i G_j. Use free, nonsymmetric jets and a timelike
        # vector whose covariant derivative vanishes at the test point.
        G = add(w,du)
        up = mv(H,G)
        J = mat(lambda i,j:F(1+2*i-j,5+i+j))
        div = sum(H[i][j]*J[i][j] for i,j in product(I,I))
        for b in I:
            ds = sum(H[i][j]*(J[i][j]*G[b]+G[j]*J[i][b]-g[j][b]*dot(J[i],up))
                     for i,j in product(I,I))
            check(ds==div*G[b]+sum(up[i]*(J[i][b]-J[b][i]) for i in I), "curl sign")
        check(-up[0]*G[0]+dot(up,G)/2>0, "positive coordinate current with shift")
        count += 1
    check(signs=={-1,0,1},"spacelike, null and timelike increments")
    # Powers of r in the initial velocity test and the spatial loop.
    g = F(1,3)
    check((2*g,2*g-1,2*g-4)==(F(2,3),-F(1,3),-F(10,3)),"D08 lower bounds")
    for a,b,c in product(range(-2,3),repeat=3):
        # Spatial null direction, endpoint slopes a,b and frozen slope c.
        check(F(a*a-b*b,2)+c*(b-a)==F((a-c)**2-(b-c)**2,2),"plane wave signs")
    print(f"PASS  D08 frame, signed determinant and current ({count} jets), plane wave and powers")
    # Windows touching one or both faces and spikes of arbitrary duration.
    # Use a piecewise constant model on unit cells and r = 2^j cells.
    for j in range(1,7):
        r = 2**j
        for start in (0,r//2,r):
            B = [F(1,8) if i!=start else F(32*r) for i in range(2*r)]
            D = sum(B)/r
            for t in (0,start,2*r-1):
                # Symmetric closed windows about the cell centre, restricted
                # to 2*r consecutive cells. Each contains at least d cells.
                weight = max(F(d,r)*min(B[max(t-d,0):min(t+d+1,2*r)])
                             for d in range(1,r+1))
                check(min(B)<=weight<=min(B[t],D), "D29 edge minima")
    for m in range(50):
        # B_A/D_A = 2^m. Round the two half powers upwards.
        blocks = [min(F(2**m,2**(n//2)),2**((n+1)//2)) for n in range(1,101)]
        check(sum(blocks)**2<=64*2**m, "D29 mixed slope tail")
        check(sum(x*F(1,2**n) for n,x in enumerate(blocks,1))<=4,
              "D29 mixed height tail")
    for sign in (-1,1):
        for t in (F(1,3),F(-2,5),F(7,9)):
            initial,final = F(sign,2),-F(sign,2)*t*t
            check(initial+final==F(sign,2)*(1-t*t) and initial+final!=0,
                  "D29 simultaneous derivative coefficient")
    print(f"PASS  D29 projection, signed volume and relative energy ({count} jets), window powers")

def recovery():
    # First-order symbols and the full boundary matrix, including a shift.
    from itertools import product
    signs = (-1,1,1)
    I = range(3)
    def vec(f):
        return [f(i) for i in I]
    def mat(f):
        return [vec(lambda j:f(i,j)) for i in I]
    def inner(v,w):
        return sum(s*a*b for s,a,b in zip(signs,v,w))
    def dot(v,w):
        return sum(a*b for a,b in zip(v,w))
    def column(A,b):
        return vec(lambda i:A[i][b])
    def apply(eta,zeta,w):
        div = inner(zeta,w)
        curl = mat(lambda i,j:zeta[i]*w[j]-zeta[j]*w[i])
        return vec(lambda i:eta[i]*div+inner(eta,column(curl,i)))
    pairs = jumps = 0
    for n in range(-5,6):
        A = mat(lambda i,j:F(i==j)+F(n+i-j,90+3*i+j))
        a = inner(A[0],A[0])
        check(a<0,"timelike trace")
        U = [F(n,23),F(1,7),F(-1,9)]
        z = [F(1,11),F(n,40),F(1,8)]
        jac = 1+dot(z,U)
        # e=(I+U tensor z)^(-1) A. The first row of jac*e loses z_0.
        e = mat(lambda i,j:A[i][j]-U[i]*dot(z,column(A,j))/jac)
        for j in I:
            row = A[0][j]+sum(z[i]*(U[i]*A[0][j]-U[0]*A[i][j]) for i in [1,2])
            check(jac*e[0][j]==row,"time row of cofactor")
        for b in I:
            w = vec(lambda i:F(i==b))
            for i,j in product(I,I):
                x,y = apply(A[i],A[j],w),apply(A[j],A[i],w)
                check(vec(lambda k:x[k]+y[k])==vec(lambda k:2*inner(A[i],A[j])*w[k]),
                      "polarized divergence and curl")
                pairs += 1
            change = vec(lambda i:A[0][i]-e[0][i])
            for side in (-1,1):
                def boundary(row):
                    # Trace of H times the first-order symbol, then outward normal.
                    trace = [-side*x/a for x in apply(A[0],row,w)]
                    return [-side*x for x in trace]
                before,extra = boundary(A[0]),boundary(change)
                check(before==w and vec(lambda i:before[i]-extra[i])==boundary(e[0]),
                      "oriented delta and shifted trace matrix")
                jumps += 1
    # Test both oriented cutoffs against both wave signs including zero.
    # The polynomial transition is C^2 with vanishing derivatives at its ends.
    from cmath import exp
    from math import cos,sin,sqrt
    waves = 0
    steps = 512
    for k,(x,y),side,branch in product([-0.2,0,0.3],[(0,0),(3,-2)],[-1,1],[-1,1]):
        d = 1-k*k
        drift = k*x/d
        omega = sqrt((x/d)**2+y*y/d)
        root = drift+branch*omega
        check(abs(-d*root**2+2*k*x*root+x*x+y*y)<1e-10,"null root of tilted symbol")
        total = 0j
        for i in range(steps+1):
            z = i/steps
            s = side*(1+z)
            first = -side*30*z*z*(1-z)**2
            second = -60*z*(1-z)*(1-2*z)
            wave = exp(-1j*s*drift)
            V = wave*(sin(s*omega)/omega if omega else s)/(-d)
            Vt = wave*cos(s*omega)/(-d)-1j*drift*V
            profile = -side*((-d)*(2*first*Vt+second*V)-2j*k*x*first*V)
            weight = 1 if i in (0,steps) else 4 if i%2 else 2
            total += weight*profile*exp(1j*s*root)
        check(abs(total/(3*steps)-1)<1e-8,"mixed term and cutoff normalization")
        waves += 1
    # Formula D09f (5) divided by K^3. Pair shifts +/- y with rational
    # cosine and sine. The center density removes the first harmonic.
    circle = [(F(a,c),F(b,c)) for a,b,c in [(3,4,5),(-4,3,5),(5,-12,13),(1,0,1)]]
    for (c,s),(u,v) in product(circle,circle):
        test = 0
        for side in (-1,1):
            f = c*u-side*s*v
            third = s*u+side*c*v
            test += ((f-c)*third+s*f)/2
        check(test==c*s*(u*u-v*v),"tilt and inverse density at double frequency")
    # D09g. Fourier coefficients of C_f divided by i for a sum of
    # two cosines. Allow an even multiplier with distinct input weights.
    modes = [(F(i,2),3*j) for i,j in product((-1,1),repeat=2)]
    def weight(k):
        x,y = k
        return 1+x*x+x*y+y*y
    projected = {}
    for p,q in product(modes,modes):
        check(9<dot(p,p)<16, "both inputs above the frozen cutoff")
        k = (p[0]+q[0],p[1]+q[1])
        if F(1,4)<=dot(k,k)<=4:
            x,y = p[0],q[0]
            term = -y**3*(weight(k)-weight(q))-x*y*y*weight(q)
            projected[k] = projected.get(k,0)+term/(4*weight(k))
    check(projected=={(-1,0):F(1,16),(1,0):F(-1,16)},"projected sum frequency")
    # Time weights on a discrete slab. Include a single face spike,
    # separated spikes, and the constant envelope on the same windows.
    N = 64
    for stride,k in product([1,7,N],[1,4,16,32]):
        r = F(k,N)
        B = [int(i%stride==0) for i in range(N)]
        mass = F(sum(b*b for b in B),N)
        D = [F(sum(B[max(0,i-k+1):i+k]),k) for i in range(N)]
        check(r*sum(d**4 for d in D)/N<=8*mass**2,"window fourth moment")
        check(r*sum(d*d*b*b for d,b in zip(D,B))/N<=2*mass**2,"endpoint times window")
    print(f"PASS  D09 symbols ({pairs}), jumps ({jumps}), tilted waves ({waves}), column and time tests")

def oneform_comparison():
    from itertools import product
    # D10b. Dyadic shells of matrix parameters, commutators, and D10f.
    check(9+1-11<0, "absolute C^1 profile summation with one mode weight")
    gamma = F(1,3)
    check(1-gamma <= F(3,4), "output commutator on a unit slab")
    check(1+(1-gamma)==2-gamma==F(5,3), "two derivative returns in the evolution")
    check(1-gamma+4*(1-gamma)==F(10,3)<4, "summed fourth powers of the sampling error")
    # D10c. Real test after removing the common factor i from the
    # velocity and gradient rows. The two adjoint inputs have opposite signs.
    traces = 0
    for rho,(a,b,c),(x,y),vel in product(
            [F(1,32),F(3,4),F(1),F(5),F(64)],
            [(1,0,1),(3,-4,5),(-5,12,13)],[(2,3),(0,0),(-4,1)],[-2,0,3]):
        u,v = F(a,c),F(b,c)
        lon,trans = u*x+v*y,u*y-v*x
        check((x-lon*u)**2+(y-lon*v)**2==trans**2,"curl and longitudinal trace")
        # Prescribe lambda*w0 and the velocity independently of the cutoff.
        datum = lon/rho
        inputs = [(datum+sign*vel/rho)/2 for sign in (1,-1)]
        out = [sum(inputs),rho*(inputs[0]-inputs[1]),rho*u*sum(inputs),rho*v*sum(inputs)]
        check(out==[datum,vel,lon*u,lon*v],"signed trace and gradient rows")
        traces += 1
    for k,n in product([3,4,9,16],[0,1,3,15,16,31,32]):
        cap = F(1,k)
        count,tail = divmod(F(n,32),cap)
        masses = [cap]*count+[tail]
        check(2*len(masses)<=2*(1+k), "number of closed halves")
        check(2*sum(m**4 for m in masses)<=2*cap**3, "fourth powers of the source")
    # D10a, e, f. Atoms at endpoints and immediately to either side.
    # For a positive atomic measure one maximizing window starts at an atom.
    def window(atoms, r):
        return max((sum(w for t,w in atoms if s<=t<=s+r) for s,_ in atoms),default=0)
    grids = 0
    for r,spacing in product((2,4,8),(1,3,5)):
        atoms = [(t,1+t%3) for t in range(0,10*r+1,spacing)]
        m = window(atoms,r)
        for origin in range(r):
            cells = range(origin-r,10*r+1,r)
            peak = max(sum(w for t,w in atoms if s<=t<=s+r) for s in cells)
            check(peak<=m<=2*peak,"overlap with closed sampling cells")
            for length in range(r,2*r):
                check(sum(s<=length and s+r>=0 for s in cells)<=4,"change of grid")
            grids += 1
        pieces = [[(t+20*r*i,w) for t,w in atoms] for i in range(4)]
        check(sum(window(piece,r) for piece in pieces)==4*window(sum(pieces,[]),r),
              "independent restarts on four separated components")
    print(f"PASS  D10 signed traces ({traces}), absorption and observation grids ({grids})")

def codazzi_translations():
    from itertools import product
    # D11a (7), including k=0 or j=0, after applying the output weight.
    for j,k,sigma in product(range(12),range(12),[F(1,3),F(3,8),F(7,8)]):
        weight = j*(sigma+F(1,3))-k*sigma
        if k<=j-4:
            check(weight-F(4,3)*j+k == (1-sigma)*(k-j), "low input tail")
        elif k>=j+4:
            check(weight+j-F(4,3)*k == (F(4,3)+sigma)*(j-k), "high return tail")
        else:
            check(weight-F(j,3) == (j-k)*sigma, "overlapping input")
    # D11c (2), including translations below the last represented scale.
    # Use mu_m=8^m to keep the critical one-third power rational.
    trials = 0
    for n,period in product([0,1,3,10,32,64],[1,2,5,11]):
        a = F(1,8**n)
        levels = range(40)
        weights = [min(1,a*8**m) for m in levels]
        slope = [F(int((m+1)%period==0),2**m) for m in levels]
        tail = sum(weights[l]*sum(x*x for x in slope[l+1:]) for l in levels)
        switched = sum(slope[m]**2*sum(weights[:m]) for m in levels)
        check(tail==switched<=sum(x*y for x,y in zip(weights,slope)),
              "returned derivative with the original translation weight")
        trials += 1
    # Time rows at a fixed final cutoff. The change of the earlier rows
    # is propagated through all subsequent transitions, including the ball.
    def row(m,cut):
        if m<0:
            return F(0)
        return sum(F((m+1)*(n+2)*(-1)**n,3**n) for n in range(cut+1))
    def recurrence(m,cut):
        D = 0
        for k in range(m+1):
            D = (1-F(1,2**(k+1)))*D + F(2*row(k-1,cut)-row(k,cut),3**k)
        return D
    for l in range(1,13):
        change = 0
        for k in range(l):
            prev = row(k-1,l)-row(k-1,l-1)
            now = row(k,l)-row(k,l-1)
            change = (1-F(1,2**(k+1)))*change+(2*prev-now)/3**k
        last = recurrence(l,l)-recurrence(l-1,l)
        check(last+change==recurrence(l,l)-recurrence(l-1,l-1),"changed time rows")
    # D11d (7)-(8). Strip off a_*^2 A H f^2 and a_* A respectively.
    # Start from the raw time-row matrix and differentiate the Gram correction.
    signs = (-1,1,1)
    jets = 0
    for x,y,h,k,l in product([-1,0,1],repeat=5):
        raw = [[0,x,y],[0,0,0],[0,0,0]]
        K = [[F(raw[i][j]-signs[i]*signs[j]*raw[j][i],2) for j in range(3)]
             for i in range(3)]
        check(all(signs[i]*K[i][j]+signs[j]*K[j][i]==0
                  for i,j in product(range(3),repeat=2)), "Lorentz skew derivative")
        theta = [[h+l,0,0],[0,h,k],[0,k,l]]
        div = -sum(K[i][0]*theta[i][1]+K[i][1]*theta[0][i] for i in range(3))
        check(div==-F(x*h+y*k+x*(h+l),2), "two differentiated frame slots")
        if (x,y,h,k,l)==(1,0,1,0,0):
            check(div==-1, "nonzero tilted test at the center")
        jets += 1
    # Compare the powers in the tilted test and the split in D11b.
    check(1+6*F(5,6)==2+6*F(2,3)==6, "sixth power at a fixed tilt")
    check(F(5,6)-F(2,3)==F(1,6), "large frequency parameter in H/A")
    for n in range(2,60):
        check(sum(F(1,(i*(n-i))**2) for i in range(1,n))<=F(16,n*n),
              "smooth data series convolution")
    print(f"PASS  D11 commutators, translation tails ({trials}), time rows and tilted jets ({jets})")

def thin_averages():
    from itertools import product
    from math import cos, sin, sqrt

    # D12a (10)-(11) and D12b (5), r=1 after rescaling. Test the
    # temporal marginal with a polynomial density k(1+u)=30u^2(1-u)^2.
    k = (0,0,30,-60,30)
    kp = [m*k[m] for m in range(1,len(k))]
    def integral(poly):
        return sum(F(a,m+1) for m,a in enumerate(poly))
    check(integral(k)==1 and integral(kp)==0 and integral([0]+kp)==-1,
          "time kernel moments")
    thin = [F(1,32),F(1,1024),F(1,32768)]
    faces = 0
    for eta,sign,i,j in product(thin,[-1,1],range(-2,3),range(-2,3)):
        a,b = i*eta/16,j*eta/16
        # r theta^0 = (1+a) tau + b. Test both ends of the support,
        # the edge and the common midpoint of the shortest allowed J.
        for s in [1,2]:
            tau = (sign*eta*s-b)/(1+a)
            check(eta/2<=sign*tau<=3*eta, "thin time support")
            for t in [4*eta,(4-4*sign)*eta]:
                check(0<t+tau<8*eta, "thin time face")
                faces += 1
        # Evaluate a linear density 1+tau exactly after the oriented change.
        c = (sign*eta-b)/(1+a)
        h = sign*eta/(1+a)
        def marginal(poly):
            return ((1+c)*integral(poly)+h*integral([0]+list(poly)))/(1+a)
        check(marginal(k)==(1+c+h/2)/(1+a), "affine time marginal")
        check(marginal(kp)==-h/(1+a), "signed profile derivative")

    # D12d (7). Test a positive discrete average with complex data on all
    # three rows, including the transverse zero mode of the flat system.
    symbols = 0
    v0,v1,v2 = 1+2j,3-1j,-2+4j
    def mass(v):
        return sum(abs(z)**2 for z in v)
    measure = [(9/8,0.2),(3/2,0.3),(15/8,0.5)]
    for eta,rho,(x,y) in product(thin,[0.5,1,2],[(0,1),(1,0),(3/5,4/5),(-4/5,3/5)]):
        c = sum(w*cos(s*eta*rho) for s,w in measure)
        b = sum(w*sin(s*eta*rho) for s,w in measure)
        vp = x*v1+y*v2
        def act(sign):
            change = (c-1)*vp+1j*sign*b*v0
            return c*v0+1j*sign*b*vp,v1+x*change,v2+y*change
        plus,minus = act(1),act(-1)
        ratio = mass(plus)/mass((v0,v1,v2))
        check(cos(0.25)**2<=ratio<=1 and isclose(mass(plus),mass(minus),rel_tol=1e-14),
              "flat transfer on annulus")
        check(plus!=minus, "distinct test vectors at midpoint")
        symbols += 1

    # D12e (2), (6), testing either side of the last frequency d mu_l<=1.
    budgets = 0
    for eta,sigma in product(thin+[F(3,64),F(1,2**63),F(5,2**74)],
                             [1/3,3/8,0.5,0.50001,7/8]):
        nmax = (eta.denominator//eta.numerator).bit_length()-1
        low,high = [],[]
        for n in range(nmax+90):
            weight = float(min(1,eta*2**n)/eta)*2**(-n/2)
            if n<=nmax:
                check(isclose(weight,2**(n/2)), "middle source scale")
                low.append(weight*2**(-sigma*n))
            else:
                high.append(weight)
        check(sum(high)<=4/sqrt(eta), "upper source tail")
        check(sum(low)+float(eta)**(sigma-0.5)<=12*float(eta)**(-1/6),
              "uniform thin source budget")
        budgets += 1
    print(f"PASS  D12 time faces ({faces}), marginal moments, sign pairs ({symbols}) and source sums ({budgets})")

def dispersion_from_data():
    from itertools import product
    from math import sqrt, cos

    # D13a (9), D13c (1)-(4). Use h=2^(-3n) and lambda=2^(3j)
    # so the two fourth-power estimates have exact rational values.
    scales = 0
    for n,j in product(range(25),range(1,32)):
        u,v = F(1,2**n),2**j
        h,mass = u**3,u**2
        low,high = h*v**2,F(1,v)+h+mass
        check(min(low,high)<=3*u, "short-interval fourth powers")
        check(low<=u if u*v<=1 else high<=3*u, "split at inverse time")
        scales += 1
    check(1-F(1,3)+F(2,3)/4-1==-F(1,6), "grid commutator gain")
    for sigma,alpha in [(F(3,8),F(1,2)),(F(7,8),1),(F(1,3),F(5,12))]:
        rho = alpha-sigma
        check(0<rho<F(1,6) and F(1,4)-rho==F(1,12)-(rho-F(1,6)),
              "absolute frequency sums")
    check(F(3,4)+F(1,4)-(1-F(7,8))==F(7,8) and F(1,2)+2*F(1,12)==F(2,3),
          "time exponents")
    # D13f at the center of the packet. The amplitude 1-i must
    # keep both the first and second real derivatives away from zero.
    from cmath import exp
    phases = 0
    for length,c,sign in product([1/16,1,32,256,2**16,2**24],[0,1/16,1/8],[-1,1]):
        angle = c/sqrt(1+length)
        phase = length*(cos(angle)-1)
        val = (1-1j*sign)*exp(1j*sign*phase)
        check(abs(phase)<=c*c/2+1e-8 and (1j*sign*val).real>0.98 and val.real>0.98,
              "real packet derivatives")
        phases += 1
    # D13g. Compute S for discrete observations with a nonuniform budget
    # clock. Maximize the mass of separated windows over all center subsets.
    cases = 0
    times = range(10)
    for slope,cap,r in product([1,2,4],[2,4,7,10],[1,2,3]):
        clock = [t+(slope-1)*(t>=5) for t in times]
        pieces = (clock[-1]+cap-1)//cap
        groups = [min(s//cap,pieces-1) for s in clock]
        choices = []
        for mask in range(1<<len(times)):
            centers = [t for t in times if mask>>t & 1]
            if any(clock[y]-clock[x]<=cap for x,y in zip(centers,centers[1:])):
                continue
            choices.append([t for t in times if any(abs(c-t)<=r for c in centers)])
        for obs in [[1]*10,[0,1,5,2,0,0,1,3,1,1],[0,0,0,0,4,9,0,0,0,0]]:
            def window(i):
                return max(sum(obs[t] for t in times if s<=t<=s+r and groups[t]==i)
                           for s in times)
            total = sum(window(i) for i in range(pieces))
            union = max(sum(obs[t] for t in choice) for choice in choices)
            check(union<=4*total and total<=6*union and total<=sum(obs),
                  "partition and separated windows")
            cases += 1
    for alpha in [F(0),F(1,5),F(1,3),F(3,4),F(1)]:
        gain = max(F(0),alpha-F(1,3))/4
        check(alpha/4-gain==min(alpha/4,F(1,12)), "observation growth exponent")
    print(f"PASS  D13 time scales ({scales}), packet phases ({phases}) and observation budgets ({cases})")

def smooth_energies():
    from itertools import product

    # D14a (7) and the extreme Hölder exponents in the commutator.
    pairs = 0
    for order in range(2, 17):
        for a in range(1, order+1):
            theta = F(a-1, order-1)
            theta2 = F(order-a, order-1)
            check(theta+theta2 == 1 and 0 <= theta <= 1, "commutator powers")
            check((1-theta)+order*theta == a, "matrix interpolation order")
            check((1-theta2)+order*theta2 == order+1-a, "slope interpolation order")
            if a < order:
                check(F(a-1,2*order)+F(a+1,2*order)+1-F(a,order) == 1,
                      "integration by parts exponents")
            pairs += 1

    # D14c (3). Enumerate trace-free symmetric tensors in an
    # orthonormal Lorentz frame, retaining both covariant slots.
    idx = range(3)
    sign = (-1,1,1)
    counts = [0,0,0]
    for x,y,z,u,v in product(range(-1,2), repeat=5):
        h = ((x+y,u,v),(u,x,z),(v,z,y))
        p = [[sum(sign[k]*h[i][k]*h[k][j] for k in idx) for j in idx] for i in idx]
        signed = sum(sign[i]*p[i][i] for i in idx)
        counts[(signed > 0)-(signed < 0)+1] += 1

        def curvature(i,j,k,l):
            return h[i][k]*h[j][l]-h[i][l]*h[j][k]

        def comm(mu,a,nu,b):
            return -sum(sign[s]*(curvature(s,nu,mu,a)*h[s][b]
                                 +curvature(s,b,mu,a)*h[nu][s]) for s in idx)

        for a,b in product(idx,repeat=2):
            trace = sum(sign[i]*comm(i,a,i,b) for i in idx)
            check(trace == -signed*h[a][b], "divergence of the first derivative of Theta")
            for mu,nu in product(idx,repeat=2):
                curl = comm(mu,a,nu,b)-comm(nu,a,mu,b)
                check(curl == -h[nu][a]*p[mu][b]+h[mu][a]*p[nu][b]
                              +h[b][mu]*p[nu][a]-h[b][nu]*p[mu][a],
                      "curl of the first derivative of Theta")
    check(all(counts), "all three signs of the Lorentzian square")

    # D14c (5)–(6). Generate every ordered derivative distribution.
    def orders(n):
        yield (n,)
        for first in range(1,n):
            for rest in orders(n-first):
                yield (first,)+rest

    cases = 0
    for m in range(1,13):
        for orders_m in orders(m+1):
            if len(orders_m) < 3:
                continue
            powers = [F(d)-F(1,2) if i in (1,2) else d
                      for i,d in enumerate(orders_m)]
            check(sum(powers) == m and min(powers[1:]) >= F(1,2),
                  "cubic scale and dyadic decay")
            cases += 1
        for orders_m in orders(m):
            if len(orders_m) < 2:
                continue
            power = orders_m[0]+sum(d-F(1,3) for d in orders_m[1:])
            check(power <= m-F(1,6)-F(1,6), "spatial reconstruction gain")
            cases += 1
    print(f"PASS  D14 interpolation ({pairs}), signed curvature ({counts}) and products ({cases})")

def scalar_observations():
    from functools import lru_cache
    from itertools import combinations

    # D15a (8) and D15b (5). The difference of one kernel power
    # is paid by integrating the trace estimate in center time.
    powers = 0
    for kappa in (F(1),F(6,5),F(5,4),F(4,3),F(3,2),F(2)):
        spatial = 3-2/kappa
        check(1 <= spatial <= 2, "spatial Young exponent")
        for divergence in (0,1):
            trace = -2-divergence+spatial+1
            disk = -1-divergence+spatial
            averaged = 1+(1-divergence)-2/kappa
            pulse = 2/kappa-(2-divergence)
            check(trace == disk == averaged == -pulse, "scalar source weights")
            powers += 1

    # D15c (7). A finite regularity model for the signed profile
    # has L(s)=s on [0,1] and L(1+x)=(1+x)(1-B(x)), where
    # B'(x)=630*x**4*(1-x)**4 on [0,1]. Work over the rationals.
    tail = [F(1),F(1)]+[F(0)]*9
    for i in range(5):
        coefficient = F(630*(-1)**i*comb(4,i),5+i)
        tail[i+5] -= coefficient
        tail[i+6] -= coefficient

    def derivative(poly):
        return [k*c for k,c in enumerate(poly) if k]

    @lru_cache(None)
    def moments(power,derivatives):
        # Integrate s**power times the indicated ordinary derivative
        # on the open positive side. There is no delta at zero here.
        poly = tail
        for _ in range(derivatives):
            poly = derivative(poly)
        start = F(1,power+2-derivatives) if derivatives < 2 else 0
        return start+sum(comb(power,j)*c/(i+j+1) for j in range(power+1)
                         for i,c in enumerate(poly))

    check(sum(tail) == sum(derivative(tail)) == 0, "vanishing cutoff traces")
    check(-moments(0,2) == 1 and moments(1,2) == 0, "affine time average")
    traces = 0
    for side in (-1,1):
        for width in (F(1,10),F(1,16),F(1,128)):
            step = side*width
            for n in range(13):
                # Test v(t)=(1+t)**n at t=0 in both time directions.
                average = -sum(comb(n,j)*step**j*moments(j,2) for j in range(n+1))
                remainder = sum(comb(n,j)*step**j*j*(j-1)*moments(j-2,0)
                                for j in range(2,n+1))
                check(average+remainder == 1, "one-sided double integration")
                first = sum(comb(n,j)*step**(j-1)*j*moments(j-1,0)
                            for j in range(1,n+1))
                parts = -sum(comb(n,j)*step**(j-1)*moments(j,1) for j in range(n+1))
                check(first == parts, "mixed term and temporal divergence")
                traces += 1

    # D15d (1). Half-open grid assignment vs closed observation
    # windows. With atoms an optimum can start each window at an atom.
    times = (-6,-5,-3,-2,0,1,2,3,6,9)
    covers = 0
    for shift in range(3):
        for seed in range(8):
            weights = [((i+seed)*(i+2)+seed) % 11 for i in range(len(times))]
            cells = {}
            for t,mass in zip(times,weights):
                cell = (t-shift)//3
                cells[cell] = cells.get(cell,0)+mass
            for n in range(1,5):
                best = max(sum(w for t,w in zip(times,weights)
                               if any(a <= t <= a+3 for a in starts))
                           for starts in combinations(times,n))
                chosen = sorted(cells,key=cells.get,reverse=True)[:n]
                value = sum(cells[i] for i in chosen)
                check(value <= best <= 2*value, "grid vs closed window mass")
                disjoint = max(sum(cells[i] for i in chosen if i % 3 == k) for k in range(3))
                check(3*disjoint >= value, "disjoint source pulses")
                covers += 1
    print(f"PASS  D15 forcing powers ({powers}), time identities ({traces}) and atomic covers ({covers})")

def scalar_half_order():
    # D16b (3), (5), (7). Work with base-two exponents,
    # h=2**(-m), lambda=2**j. Bound sums by a fixed multiple of the maximum.
    scales = 0
    for m in range(32):
        for j in range(65):
            fourth = min(-m+F(2*j,3), max(F(-j,3), -m, F(-2*m,3)))
            M = F(fourth,4)
            check(M <= F(-m,12), "fourth norm")
            check(M*F(3,5) <= F(-m,20), "S power")
            mixed = F(-3*m,56)+min(F(j-m,14), F(m-j,84))
            check(M/2-F(j,84) <= mixed, "S0 two branches")
            if j == m:
                check(M == F(-m,12) and M/2-F(j,84) == mixed, "transition")
            scales += 1
    for j in range(41):
        for k in range(41):
            costs = [j*(F(1,2)-b)+k*(F(1,2)-(1-b)) for b in (0,1)]
            check(min(costs) == -F(abs(j-k),2), "free and adjoint costs")
    gains = []
    for p,b,a,decay in [(F(20,3), F(5), F(1,20), F(3,5)),
                        (F(8), F(14,3), F(3,56), F(5,8))]:
        check(1/p+2/b-F(1,2) == a, "free plane scaling")
        check(1-1/p+2*(1-1/b)-F(5,2) == -a, "forced plane scaling")
        check((1-1/p)-F(1,4) == decay, "time summation")
        gains.append(a)
    check([a+b for a in gains for b in gains] ==
          [F(1,10), F(29,280), F(29,280), F(3,28)], "mixed source gains")

    # D16c (6)-(7). In probability coordinates use a signed source
    # with gaps. Check every division point, both faces and the residual
    # prefix inside the last child in either orientation.
    times = 0
    N = 128
    mass = [0 if 25 <= i < 59 else (i*i+3*i)%13-5 for i in range(N)]
    for sign in (1,-1):
        src = mass if sign == 1 else mass[::-1]
        for t in range(N+1):
            lo,hi = 0,N
            used = []
            for level in range(8):
                check(hi-lo == N >> level, "time subdivision")
                check(used+list(range(lo,t)) == list(range(t)), "prefix multiplicity")
                value = sign*(sum(src[i] for i in used)+sum(src[lo:t]))
                expected = sum(mass[:t]) if sign == 1 else -sum(mass[N-t:])
                check(value == expected, "oriented integral")
                times += 1
                if hi-lo == 1:
                    break
                mid = (lo+hi)//2
                if t >= mid:
                    used.extend(range(lo,mid))
                    lo = mid
                else:
                    hi = mid

    # D16a (5), D16f (5)-(7). Periodic centered differences are skew.
    # Vary the shift and use a spatial flux with a mixed term.
    from random import Random
    rng = Random(1605)
    tests = 0
    L = 25
    def field():
        return [rng.randrange(-9,10) for _ in range(L)]
    def diff(w,r,i):
        return w[(i+r)%L]-w[(i-r)%L]
    for _ in range(40):
        c,b1,b2,A,B,C,G,Fy,J0,J1,J2 = [field() for _ in range(11)]
        z,pz,y,py = [field() for _ in range(4)]
        def rows(u,p,f):
            du,fx,fy = [],[],[]
            for i in range(L):
                x,y0 = diff(u,1,i),diff(u,5,i)
                du.append(c[i]*p[i]+b1[i]*x+b2[i]*y0)
                fx.append(A[i]*x+B[i]*y0+b1[i]*p[i])
                fy.append(B[i]*x+C[i]*y0+b2[i]*p[i])
            return du,[diff(fx,1,i)+diff(fy,5,i)-f[i] for i in range(L)]
        dz,dpz = rows(z,pz,G)
        dy,dpy = rows(y,py,Fy)
        def omega(u,p,v,r):
            return sum(u[i]*r[i]-p[i]*v[i] for i in range(L))
        check(omega(dz,dpz,y,py)+omega(z,pz,dy,dpy) == sum(
              G[i]*y[i]-z[i]*Fy[i] for i in range(L)), "canonical sign")
        h1 = [J1[i]+b1[i]*J0[i] for i in range(L)]
        h2 = [J2[i]+b2[i]*J0[i] for i in range(L)]
        first = [-c[i]*J0[i] for i in range(L)]
        second = [-G[i]-diff(h1,1,i)-diff(h2,5,i) for i in range(L)]
        check(omega(first,second,y,py) == sum(G[i]*y[i]-J0[i]*dy[i]
              -J1[i]*diff(y,1,i)-J2[i]*diff(y,5,i) for i in range(L)), "adjusted momentum")
        tests += 1
    print(f"PASS  D16 scales ({scales}), oriented prefixes ({times}) and paired signs ({tests})")

def jacobi_comparison():
    from itertools import product

    # D17a (5)-(6). Null contractions in a Lorentz orthonormal frame.
    counts = [0,0,0]
    signs = (-1,1,1)
    for x,y,z,u,v in product(range(-1,2),repeat=5):
        h = ((x+y,u,v),(u,x,z),(v,z,y))
        V = sum(a*b*h[i][j]**2 for i,a in enumerate(signs) for j,b in enumerate(signs))
        ll,rr,lr = 2*x+y+2*u,2*x+y-2*u,y
        check(F(ll*rr+lr*lr,2)-2*(v+z)*(v-z)+y*y == V, "null decomposition")
        counts[1+(V>0)-(V<0)] += 1
    for sign in (-1,1):
        check(2*(1+sign)**2-2*(sign-1)**2 == 8*sign, "signed crossing")

    # D17a section 4. Tilted affine planes in normalized coordinates.
    tilted = 0
    for ell,a0 in [((0,0,0), F(1)), ((F(3,4),0,0), F(5,4)),
                   ((0,F(3,5),0), F(4,5)), ((F(3,4),0,F(3,4)), F(1))]:
        check(1-sum(s*t*t for s,t in zip(signs,ell)) == a0*a0, "vertical factor")
        for omega in (1,-1):
            xi = (-1,omega,0)
            L = [a*b for a,b in zip(signs,xi)]
            kappa = sum(x*y for x,y in zip(ell,L))
            for f1 in (F(-1,4),F(0),F(3,7)):
                q = [f1*t for t in xi]
                rho = 1+kappa*f1
                g = [[signs[i]*int(i==j)+ell[i]*q[j]+q[i]*(ell[j]+q[j])
                      for j in range(3)] for i in range(3)]
                det = sum(g[0][i]*(g[1][(i+1)%3]*g[2][(i+2)%3]-
                                    g[2][(i+1)%3]*g[1][(i+2)%3]) for i in range(3))
                check(rho > 0 and det == -rho**2, "null graph determinant")
                check([sum(x*y for x,y in zip(row,L)) for row in g] ==
                      [rho*t for t in xi], "normalized generator")
                a = a0/rho
                # f'' = 1, pi_a = -da/du. Vary all four data slots.
                pi_a = a0*kappa/rho**2
                for v,p,w,r in ((2,-3,4,5),(1,0,0,1),(0,1,1,0)):
                    pv,pw = p/a+v*pi_a,r/a+w*pi_a
                    check(a*pv-(a*v)*pi_a == p, "inverse momentum map")
                    check(a*v*pw-pv*a*w == v*r-p*w, "symplectic pairing")
                    tilted += 1

    # D17c (1)-(8) and D17f (4). Time and space reciprocals.
    mixed = [(F(3,20),F(1,5),F(1,20)),(F(1,8),F(3,14),F(3,56))]
    pairs = 0
    for (t,x,a),(u,y,b) in product(mixed,repeat=2):
        theta = x+y
        threshold = 5*theta/6
        check(threshold in (F(1,3),F(29,84),F(5,14)), "pair threshold")
        check((1-theta)+y==1-x, "potential space exponents")
        slack = 1-t-u-theta/2
        check(slack>=0, "potential time pairing")
        for sigma in (threshold,F(3,8),theta):
            factor = theta/4+sigma-theta
            check(a+b+slack+2*factor == 2*sigma, "weighted short gains")
            check(2*(F(5,6)-sigma)-F(5,3)*(1-x-y) == 2*(threshold-sigma),
                  "concentration test")
            pairs += 1

    # D17g (4)-(8). r,s are base-two logs of scaled frequencies.
    def weight(theta,r):
        return r*((theta if r<=0 else F(5,6)*theta)-F(1,2))
    cases = 0
    for m in (0,1,2):
        for r,s in product(range(-14,15),repeat=2):
            theta,eta = (F(m,10),F(1)) if r>=s else (F(1),F(m,10))
            check(F(1,2)+F(m,20)+(1-eta)/2==(1+theta)/2, "dual spatial cost")
            level = F(1,4)-(1-theta/4)
            check(level<=-F(1,2), "time level summation")
            slack = 1-F(m,10)-(theta+eta)/4
            check(slack==F(3,4)-F(m,8), "oriented time gain")
            check(slack+1-3*(theta+eta)/4 == F(2-m,2)+F(3*m,10), "two form weights")
            check(weight(theta,r)+weight(eta,s) <= -F(abs(r-s),3), "block separation")
            for b in (F(1,6),F(1,2),F(5,6)):
                exponent = -F(abs(r-s),3)+(b-F(1,2))*(r-s)
                check(exponent<=0 and ((exponent==0)==(r==s or
                      (b==F(1,6) and r<s) or (b==F(5,6) and r>s))), "triangular endpoints")
            cases += 1
    for n in range(1,33):
        check(F(sum(k*k for k in range(1,n+1)),n)==F((n+1)*(2*n+1),6),
              "partial sum at boundary")
    print(f"PASS  D17 signed jets {counts}, pairings ({tilted}), mixed powers ({pairs}) and blocks ({cases})")

def two_smooth_graphs():
    # D18c (2)-(5). Work in base-two logs, taking both extremal ratios.
    blocks = 0
    for i in range(19):
        for k in range(19):
            r, l = max(i, k), min(i, k)
            if r-l < 5:
                continue
            for ratio in (F(i-k, 12), F(k-i, 6)):
                loss = F(2*i-4*r+k, 3)+ratio
                gain = F(7, 12) if i > k else F(5, 6)
                check(loss <= -F(l, 3)-gain*(r-l), "D18 vertical return")
                blocks += 1
    # D18d (4), D18e (2)-(4) and D18f (2). All weights are rational.
    for t, x, length in [(F(3,20), F(1,5), F(1,20)), (F(1,8), F(3,14), F(3,56))]:
        check(t+2*x-F(1,2) == length, "D18 flat pulse")
    check(F(1,4)+F(5,6)-1 == F(1,12), "D18 fourth time power")
    for test, wave in [(F(3,10), F(1)), (F(1), F(3,10))]:
        weights = [0, F(7,10), wave, test]
        check(sum(weights)/4+F(1,2)==1 and sum(weights)/12+F(1,2)==F(2,3), "D18 time")
        check(sum((1-w)*F(1,2) for w in weights)==1, "D18 spatial dual")
    cases = 0
    for sigma in (F(1,3), F(17,48), F(3,8), F(5,12)):
        alpha = sigma-F(1,3)
        d = F(1,3)+2*alpha
        beta, theta = F(2,5)+F(3,5)*alpha, F(3,5)*(1-alpha)
        check(beta+theta==1 and F(5,6)*beta-sigma==F(5,6)*theta-F(1,2)==-alpha/2,
              "D18 near amplitudes")
        u, v = 2*sigma-F(7,12), F(7,12)-sigma
        check(min(u,v)>=F(1,12) and d<=F(1,2)<F(7,12), "D18 losses")
        for r in range(5, 13):
            for l in range(r-4):
                for n in range(r-4,r+4):
                    for m in range(n+1):
                        power = -sigma*n+v*m-F(r,4)+F(l,3)
                        check(power+d*(r-l)==-2*alpha*l-u*(n-r)-v*(n-m),
                              "D18 separated frequencies")
                        cases += 1
        # At the opposite trace orders the power in the scalar test vanishes.
        b = F(1,2)+d
        check(2*(F(5,6)-sigma)+b-F(1,6)-F(5,3)==0, "D18 product threshold")
        s = 2+sigma
        check((1-s)+(s-1)==0 and (1-s)+1+sigma==0, "D18 top scaling")
    # D18g (3)-(4) and section 7. Rational parametrization of the unit circle.
    jets = 0
    for j in range(-3,4):
        t = F(j,32)
        c, d = 2*t/(1+t*t), (1-t*t)/(1+t*t)
        check(1-d==c*c/(1+d), "D18 phase separation")
        for k in range(-8,9):
            y = F(k,4)
            cosine, sine = (1-y*y)/(1+y*y), 2*y/(1+y*y)
            a = F(1,23)
            x, z = a*cosine, a*sine
            v = c-d*x
            check(d*d*(1+x*x)==1-v*v-2*d*v*x and 1+x*x-v*v==(d+c*x)**2,
                  "D18 plane wave and margin")
            def acceleration(sign):
                w = c+sign*z
                return (2*w*x*sign*x-(1-w*w)*z)/(1+x*x)
            check(acceleration(1)-acceleration(-1)==4*c*a*a/(1+x*x), "D18 low acceleration")
            jets += 1
    print(f"PASS  D18 vertical blocks ({blocks}), separated weights ({cases}) and signed jets ({jets})")

def constructed_flow():
    # D19a (5) and D19b (2),(5). Test signed shifts on exact polynomials
    # with a nonzero error in the time component of the current.
    shifts = 0
    for deg in range(2, 8):
        for t in (F(-3,4), F(-1,8), F(0), F(1,3), F(3,4)):
            for step in (F(-1,4), F(-1,16), F(1,16), F(1,4)):
                def moment(power, triangular):
                    # Integral on 0..step of (t+z)^power, optionally times (1-z/step).
                    return sum(comb(power,i)*t**(power-i)*step**(i+1) /
                               ((i+1)*((i+2) if triangular else 1))
                               for i in range(power+1))
                q = ((t+step)**deg-t**deg)/step
                acc = deg*(deg-1)*moment(deg-2, True)
                exact = deg*t**(deg-1)
                check(q-acc==exact, "D19 signed Taylor shift")
                # f=t^deg, E^0=2 t^(deg+1), divergence = f'' - (E^0)'.
                flux = acc-2*(deg+1)*moment(deg, True)
                velocity = q+2*t**(deg+1)-2*moment(deg+1, False)/step-flux
                check(velocity==exact, "D19 signed momentum")
                shifts += 1
    pairs = 0
    for b in (F(0), F(1,12), F(1,6), F(1,2), F(5,6), F(11,12), F(1)):
        for k in range(16):
            for j in range(16):
                if abs(k-j)<5:
                    continue
                cost = (b+F(1,6))*k-F(4,3)*max(k,j)+(1-b)*j
                decay = F(7,6)-b if k>j else b+F(1,3)
                check(cost==-F(1,6)*min(k,j)-decay*abs(k-j) and decay>=F(1,6),
                      "D19 separated current")
                if b==F(1,2):
                    check(decay>F(1,2), "D19 common majorant")
                pairs += 1
    # D19c (4),(6)-(7). Exponents at the fourth power and on a slice.
    check(3-F(10,3)==-F(1,3) and 4-F(10,3)==F(2,3), "D19 observation count")
    check(1-F(1,3)==F(2,3)<F(5,6), "D19 geometry, one output")
    products = 0
    for s in (F(7,3), F(19,8), F(23,8), F(3), F(15,4), F(5), F(101,8)):
        gamma, r = s-2, s-1
        m = int(s)
        d = m+1-s
        check(0<d<=1 and s-F(1,6)>0, "D19 summable kernels")
        if s<F(23,8):
            a, gap = s-F(1,6), F(23,8)-s
            beta = (a+gap)/2
            check(a-beta==beta-gap==s-F(73,48)>=F(13,16) and gap<d, "D19 direct proof")
        for i in range(16):
            for j in range(16):
                if abs(i-j)<5:
                    continue
                if i>j:
                    trace = gamma*i-r*i+F(2,3)*j
                    fourth = (gamma+F(1,6))*i-r*i+F(1,2)*j+F(i-j,12)
                    check(trace==-F(j,3)-(i-j) and fourth==-F(j,3)-F(3,4)*(i-j),
                          "D19 coefficient above input")
                else:
                    trace = (gamma+1)*i-(gamma+F(4,3))*j
                    fourth = (gamma+F(1,6))*i-(gamma+F(1,2))*j+F(j-i,6)
                    check(trace==-F(i,3)-(gamma+F(4,3))*(j-i) and
                          fourth==-F(i,3)-(gamma+F(1,3))*(j-i),
                          "D19 low return")
                products += 1
        for rho in (F(1,12), F(1), F(5,2)):
            eta = rho/(rho+s-F(5,6))
            check(0<eta<1 and (1-eta)*rho==eta*(s-F(5,6)), "D19 base datum modulus")
    print(f"PASS  D19 signed shifts ({shifts}), current weights ({pairs}) and graph products ({products})")

def distributional_comparison():
    # D20a (3). Inclined physical planes with p_sp along the first axis.
    inverse_tests = 0
    for p0 in (-2, -0.5, 0, 0.5, 2):
        for p1 in (-2, 0, 2):
            Qp = 1+p1**2-p0**2
            if Qp <= 0:
                continue
            det = (1+p1**2)**0.5
            lapse, shift, cp = Qp**0.5/det, p0*p1/(1+p1**2), 1/det
            for v in (-0.02, 0, 0.02):
                for x, y in ((-0.01, 0.02), (0.01, 0), (0, -0.01)):
                    P0 = p0+lapse*v+det*shift*x
                    spatial = 1+(p1+det*x)**2+y**2
                    Q = spatial-P0**2
                    check(Q > 0, "D20 timelike inverse input")
                    J0 = -(Q/Qp)**0.5*lapse*P0/Q
                    M0 = -J0-cp*p0/Qp**0.5
                    R = p0/Qp**0.5+M0/cp
                    recovered = R*(spatial/(1+R**2))**0.5
                    check(isclose((recovered-p0-det*shift*x)/lapse, v, abs_tol=1e-13),
                          "D20 signed momentum and shift")
                    inverse_tests += 1

    # D20c-d. Smooth shear propagation of the path (t^3, 3t^2).
    transported = 0
    for T in (F(1), -F(1), F(3,5), -F(3,5)):
        for m in (1, 2, 7, 19):
            height = velocity = F(0)
            for l in range(m):
                a, b = T*l*l/m**2, T*(l+1)**2/m**2
                dh = b**3-a**3-3*(b-a)*a**2
                dv = 3*(b**2-a**2)
                height += dh+(T-b)*dv
                velocity += dv
                check(dh+(T-b)*dv == T*dv-2*(b**3-a**3), "D20 step integral")
                transported += 1
            check((height, velocity) == (T**3, 3*T**2), "D20 signed terminal sum")

    # D20b,e,f. Compute the two derivatives independently from g and the shift.
    jets = 0
    for z in ((F(0), F(0)), (F(1,2), F(1,3)), (F(-2,5), F(3,5))):
        zz = sum(x*x for x in z)
        for ell in (-F(1,4), F(0), F(2,3)):
            for v in (-F(1,16), F(0), F(1,16)):
                d = ell+(1-zz)*v
                dn2 = -2*(ell+v)+2*v*zz
                for i in range(2):
                    for j in range(2):
                        unit = int(i==j)
                        shift_z = (ell+v)*unit-v*sum(
                            (z[i]*int(j==k)+unit*z[k])*z[k] for k in range(2))
                        P_v = dn2*unit-2*v*z[i]*z[j]
                        check(2*shift_z-P_v == 4*d*unit, "D20 mean tensor")
                        jets += 1
    for b in (0, F(1,6), F(1,2), F(5,6), 1):
        check(F(2,3)+1-b == 2*F(5,6)-b, "D20 high and low output powers")
    check(F(1,3)+F(5,6) == F(7,6) and F(4,3)+F(1,2) == F(11,6),
          "D20 defect and propagated tail")
    check(F(1,3)+F(4,3)+F(1,3)-F(1,2) == F(3,2)
          and 4-F(3**2,2) < 0 and 2*3**2 > 4**2, "D20 cubic shell")
    theta = (F(4,3)-F(1,2))/(F(4,3)-F(1,3))
    check((1+theta)*F(6,11) == 1, "D20 direct restart exponent")
    print(f"PASS  D20 momentum inverses ({inverse_tests}), transported steps ({transported}), mean entries ({jets})")

def physical_domains():
    # D21a (7)-(8). Covectors homogeneous in the conormal, with omega=D_p nu.
    directions = [(F(1),F(0)), (F(0),F(1)), (F(3,5),F(4,5)), (F(5,13),-F(12,13))]
    directions += [(-x,-y) for x,y in directions]
    fronts = negative = jets = 0
    for z,d in [(F(0),F(1)), (F(3,4),F(5,4)), (F(4,3),F(5,3)), (F(-12,5),F(13,5))]:
        for speed,n in [(F(0),F(1)), (F(3,5),F(4,5)), (F(-12,13),F(5,13))]:
            v = speed*d
            shift = v*z/d**2
            for sign in (1,-1):
                for i,j in directions:
                    x,y = d*i,j
                    c = sign*shift*x+n
                    X,Y = -sign*shift-n*i/d,-n*j
                    check(X**2+Y**2+(sign*v+z*X)**2 == 1, "D21 causal velocity")
                    check(-x*X-y*Y == c and c**2 <= x*x+y*y, "D21 supporting speed")
                    for a,b in directions:
                        check(1+i*a+j*b >= 0, "D21 ellipse supports")
                    negative += int(c<0)
                    fronts += 1
                    for s in (0,F(1,40),-F(1,40)):
                        V,Z,W = v+s*sign*c,z+s*x,s*y
                        Q = 1+Z*Z+W*W-V*V
                        check(Q>0 and Q*(x*x+y*y-c*c) == (-V*sign*c+Z*x+W*y)**2,
                              "D21 exact simple wave")
                        jets += 1
    check(negative>0, "D21 negative signed inward speed tested")

    # D21f. Use rational sine and cosine for the two angles in the parametrization.
    def circle(t):
        return 2*t/(1+t*t), (1-t*t)/(1+t*t)

    contacts = 0
    for a in (F(1,3), F(1,8), F(1,64), F(1,1024)):
        sa,ca = circle(a)
        for ratio in (-1,-F(3,4),0,F(3,4),1):
            sd,cd = circle(a*ratio)
            Xs,Xt,Zs,Zt = sa*cd,ca*sd,-sa*sd,ca*cd
            z = Zs/Xs
            v = Zt-z*Xt
            rootQ = sa/cd
            check(Xs>0 and 1+z*z-v*v == rootQ**2, "D21 graph contact")
            M,J = v/rootQ,z/rootQ
            check(M*Xs == Zt and M*Xt+J == Zs, "D21 current at contact")
            check(abs(J)<=1+abs(M), "D21 momentum flux")
            for at,ds in [(F(2),F(3)), (F(-1,4),F(1,2)), (F(0),F(-1))]:
                # a_t=d_sigma, d_t=a_sigma. The coordinate derivative is at fixed x.
                da,dd = -sa/cd,ca*sd/cd**2
                vx = (da*ds+dd*at)/Xs
                zx = -at/(cd**2*Xs)
                vt = da*at+dd*ds-Xt*vx
                check(-ds/cd**2-Xt*zx == vx, "D21 mixed derivatives")
                check((1+z*z)*vt == 2*v*z*vx+(1-v*v)*zx, "D21 solved acceleration")
                contacts += 1
    for order, m in [(F(7,3),6), (F(19,8),8), (F(249,100),100)]:
        check(m-(m+1)*(order-F(3,2))>0, "D21 summable contact scales")
    for m in range(5,25):
        threshold = F(5,2)-F(1,m+1)
        if m in (5,7):
            check(threshold == {5:F(7,3), 7:F(19,8)}[m], "D21 contact endpoint")
        for order in (F(7,3), threshold, F(5,2)):
            power = m-(m+1)*(order-F(3,2))
            check(power == (m+1)*(threshold-order), "D21 contact scaling")
            check(2*power == -2+(m+1)*(3-2-2*(order-2)), "D21 difference integral")
        def limit(y):
            return -F(m*((y+1)**(m-1)-(y-1)*abs(y-1)**(m-2)),
                      abs(y+1)**m+abs(y-1)**m)
        check(limit(0)==-m and limit(1)==-F(m,2), "D21 two derivative limits")
    check(F(5,6)*F(1,3)+F(1,6)*F(4,3) == F(1,2), "D21 localized interpolation")
    print(f"PASS  D21 signed speeds ({fronts}, {negative} negative), waves ({jets}), contact jets ({contacts})")

def physical_assembly():
    # D22c. Half-angle formulae before the two pulses meet.
    pulses = 0
    for b in (F(1,32), F(1,5), F(1,2), F(4,5), F(1)):
        sine, cosine = 2*b/(1+b*b), (1-b*b)/(1+b*b)
        for j in range(33):
            w = j*b/32
            velocity = cosine+sine*w
            root = sine-cosine*w
            check(1+w*w-velocity**2 == root**2 and root >= b,
                  "D22 incoming margin")
            check(0<=velocity<=1 and velocity**2+w*w<=1+b*b,
                  "D22 incoming Euclidean slope")
            if j == 32:
                check(root==b and velocity==1, "D22 extremal incoming pulse")
            for fraction in (0,F(1,3),1):
                check(1+w*w-(fraction*velocity)**2>=b*b, "D22 velocity cutoff")
            pulses += 1
    for ratio in (F(1,13),F(1),F(4),F(19,3)):
        frequency = ratio**3
        check(isclose(float(frequency)**(1/3), float(ratio)), "D22 norm dilation")
        check(ratio**3/frequency==1, "D22 time dilation")

    # D22c,e. Physical conserved energy and the quadratic part relative to a plane.
    currents = 0
    for z,d in [(F(0),F(1)),(F(3,4),F(5,4)),(F(-4,3),F(5,3)),(F(12,5),F(13,5))]:
        for u,n in [(F(0),F(1)),(F(3,5),F(4,5)),(-F(12,13),F(5,13))]:
            v,root,shift = d*u,d*n,u*z/d
            energy = d*d/root-1
            check(energy == (d*d*z*z+v*v)/(root*(d*d+root)), "D22 positive density")
            for t in (-2,0,1):
                for x in (-3,0,1):
                    for y in (0,2):
                        form = -v*t+z*x
                        hess = (-t*t+x*x+y*y)/root-form**2/root**3
                        hess0 = -t/root+v*form/root**3
                        normal = (t-shift*x)/n
                        relative = hess/(2*n)-normal*hess0
                        check(relative==(normal**2+x*x/d**2+y*y)/(2*n*root),
                              "D22 signed relative energy")
                        check((relative>0) == bool(t or x or y), "D22 coercive Hessian")
                        currents += 1

    # D22d-f. Parent containment, counting weight, output scales and the time cutoff.
    check(6+F(6+1+24,8)<12 and 24+1<=25, "D22 enlarged balls")
    sums = 0
    for s in (F(7,3), F(19,8), F(5,2), F(3), F(19,4), F(7)):
        a = s-1
        check(2-2*a == -2*(s-2) < 0, "D22 packing exponent")
        for d in (0,1):
            b = a-d
            check(2-2*d-2*b==2-2*a and b>0, "D22 physical output weight")
        for j in range(-12,17):
            radius = 2.**j
            target = min(1,radius**2)*radius**(2*a)
            tail = sum(2.**((2*a+1)*k)/radius for k in range(max(j+1,0)))
            base = sum(2.**(-2*k)*radius**(2*a+2) for k in range(max(0,j-1),70))
            check(tail<=2*target and base<=6*target, "D22 two frequency sums")
            sums += 1
        # D22g. Compare the reference tail to the interpolation and slab powers.
        m = (a.numerator+a.denominator-1)//a.denominator+2
        gain = m+1-s
        for rho in (F(1,3), F(11,24), F(1,2), F(5,8), F(2,3), F(3,4), F(1)):
            r = a+rho-1
            if r < F(5,6):
                continue
            check(gain-rho>=1 and rho*r+(1-rho)*(r+1)==a, "D22 reference exponents")
            check(F(3,4)+F(1,3)/4==F(5,6), "D22 fourth power count")
            for N in range(14):
                tail = sum(2.**(-gain*(N-j)-rho*j) for j in range(N+1))
                check(tail<=2*2.**(-rho*N), "D22 reference tail")
                if r == F(5,6):
                    delta = F(1,N+4)
                    check(r+delta<a and N*delta<1 and rho<=F(1,2),
                          "D22 borderline slope weight")
                    check(1/(1-2.**(-2*delta)) <= N+5, "D22 Cauchy weight")
    print(f"PASS  D22 pulse bounds ({pulses}), relative currents ({currents}), frequency sums ({sums})")

def physical_stability():
    # D23a-c. q is the space exponent, time reciprocals are denoted by t.
    pairs = ((F(3,20), F(1,5), F(9,20), F(1,20)),
             (F(1,8), F(3,14), F(25,56), F(3,56)))
    for t,x,weight,gain in pairs:
        d, b = 1-2*x, F(1,2)
        theta = min(d,4*t)
        check(d-theta/6 <= b <= d and gain == t+b-d, "D23 interpolation")
        check(weight == 1-t-2*x and weight+gain == b, "D23 physical scaling")
        check(F(4,3)+t+2*x-F(11,6) == gain, "D23 plateau test")
    check(F(4,7)-F(1,2)-F(1,12)==-F(1,84), "D23 second block")
    check(F(6,11)/3==F(2,11)==1-F(3,2)*F(6,11), "D23 slope sample power")
    check(F(11,6)*F(2,11)==F(1,3), "D23 sample test")
    # D23d-e. Both assignments of the large wave and summability at the edge.
    matrix = 0
    for j in range(16):
        for k in range(16):
            if abs(j-k) < 5:
                continue
            r,l = max(j,k),min(j,k)
            for n in range(r-4,r+4):
                for m in (0,n//2,n):
                    original = -F(n,3)+F(m,4)-F(r,4)+F(l,3)
                    check(original == -F(r-l,3)-F(n-r,12)-F(n-m,4),
                          "D23 source powers")
                    matrix += 1
            for sign in (-1,1):
                check(F(sign*(j-k)-abs(j-k),3)==min(0,F(2*sign*(j-k),3)),
                      "D23 endpoint transpose")
                check(F(sign*(j-k),3)-F(abs(j-k),2) <= -F(abs(j-k),6),
                      "D23 outer kernel")
    check(F(1,2)-2*F(1,4)==0, "D23 logarithmic exponent")
    # D23f. The low block includes the velocity. The fourth norm sees |K| and rho.
    weights = 0
    for j in range(14):
        for k in range(15):
            for i in range(12):
                h, rho, lam = 2.**(-k),2.**(-i),2.**j
                m4 = min(h*lam**(2/3),lam**(-1/3)+h+h**(2/3))
                check(lam**(2/3)*min(h,rho) <= (1+1e-10)*max(1,lam*rho)*m4,
                      "D23 cone fourth power")
                weights += 1
    for b in (F(1,6),F(1,4),F(1,2),F(3,4),F(5,6)):
        a = 1-b
        check(1+b-1>0 and b-2+F(1,4)<0, "D23 cone dyadic tails")
        check(0<a<1 and -1-a == b-2, "D23 negative trace mass")
        check(1+a-(1+F(3,4)*a) == a/4, "D23 momentum gain test")
    # D23g. Constant term of the cubic for cos(theta) and cos(2 theta).
    def cubic_mean(modes):
        return F(sum(i+j+k==0 for i in modes for j in modes for k in modes),8)
    check((cubic_mean((-2,-1,1,2))-cubic_mean((-1,1)))/2==F(3,8),
          "D23 mean momentum defect")
    print(f"PASS  D23 physical stability, source powers ({matrix}), cone weights ({weights}), momentum")

def endpoint_chain():
    # D24c (4). Work at h = 2^-n. Each branch is a fourth power.
    for n in range(33):
        for j in range(49):
            low, high = -n+F(2*j,3), max(-F(j,3),-n,-F(n,2))
            check((low if j<=n else high)<=-F(n,3), "D24 count after first improvement")
    check(F(1,2)+2*F(1,12)==F(2,3), "D24 time budget")
    # D24d (3). One source tree, two mixed targets and the trace.
    for p, q, alpha, scale in ((F(20,3),5,F(1,20),F(9,20)),(8,F(14,3),F(3,56),F(25,56))):
        time, space = F(1)/p, F(2)/q
        check(time-F(17,20)<=-F(7,10), "D24 disjoint targets")
        check(time+space-F(1,2)==alpha and 1-time-space==scale, "D24 dilation")
    check(F(3,5)-F(1,2)==F(1,10), "D24 flat resonant source test")
    check(2*F(1,20)+F(1,2)+2*F(1,30)==F(2,3), "D24 Jacobi absorption")
    # D24e (1). Check both tails including integers, and the old part of u_l.
    for s in (F(7,3),F(19,8),F(23,8),F(3),F(399,100),F(9,2),F(6)):
        m = int(s)
        d = m+1-s
        check(d>0 and s-F(1,2)>0, "D24 two summable gains")
        for j in range(11):
            for l in range(j,11):
                for k in range(11):
                    if k<=l:
                        cost = k*(s-F(1,2))+l*(F(1,2)-s)
                        check(cost==-(l-k)*(s-F(1,2)), "D24 half-order comparison")
                    else:
                        cost = k*(s-1-m)+j*(m-s+1)
                        check(cost==-d*(k-l)-d*(l-j), "D24 single high output")
    check(1+F(4,3)-F(1,2)==F(11,6), "D24 restart error")
    print("PASS  D24 interval count, shared source tree, ordinary traces and restart")

def manuscript_estimates():
    r = F(1, 10)
    loss = (1+r)/(1-r)**2 - 1
    check(loss == F(29, 81) < F(1, 2), "D25 local absorption")
    # The degree-four Schur bound after removing eps^4 and M^(-1/3).
    for j in range(1, 64):
        lam, m = 2**j, 2**(2*j//3)
        check(F(lam**2, m**3) in (1, 2, 4), "D25 rounded remainder")
        check(F(m**6, lam**4) <= 1, "D25 label scaling")
    # Non-symmetric frequency change. The column-vector form of Euler's
    # identity uses the transpose of the matrix with frequency rows.
    a, xi, chord = F(1, 31), (F(2), F(-3)), (F(4), F(5))
    left = (chord[0]*(xi[0]+a*xi[1])+chord[1]*xi[1])
    shift = (a*xi[1], F(0))
    right = sum(chord[k]*(xi[k]+shift[k]) for k in range(2))
    wrong = sum(x*y for x,y in zip(chord,xi)) + chord[1]*a*xi[0]
    check(left == right != wrong, "D25 shear and index order")
    # At distance r=2^k, sum subcube bounds including the infinite
    # geometric tail. At order four use the direct bound past lambda/M.
    for order in (4, 5):
        power = order-2
        for k in range(16):
            r = 2**k
            close = sum(F(2**((6-order)*i),r**4) for i in range(k+1))
            far = F(1, r**power*(2**power-1))
            check(1 <= (close+far)*r**power <= 3, "D25 dyadic block bounds")
    for cutoff in range(15):
        lam_over_m = 2**cutoff
        shells = sum(min(1, F(lam_over_m**2, 4**k)) for k in range(cutoff+1))
        check(shells == cutoff+1 and F(lam_over_m**2, 3*4**cutoff) == F(1,3),
              "D25 logarithmic sum and far tail")
    print("PASS  D25 local absorption, shear, remainder and paired amplitude orders")


def wave_concentration():
    # Tilted parallel wave at a fixed point. The two scalar jets can differ.
    for tilt in (F(-2,5), F(0), F(3,7)):
        for coarse, true in ((F(0),F(0)),(F(1,7),F(-1,9)),(F(-1,6),F(-1,5))):
            kappa, W = (-1,1,0), (1,1,0)
            ell = (F(0),tilt,F(0))
            for slope in (coarse,true):
                z = [slope*v for v in kappa]
                gW = [kappa[i]+ell[i]*sum(z[j]*W[j] for j in range(3))
                      +z[i]*sum((ell[j]+z[j])*W[j] for j in range(3)) for i in range(3)]
                factor = 1+slope*tilt
                check(factor>0 and all(gW[i]==factor*kappa[i] for i in range(3)),
                      "D26 parallel null direction")
                check(sum(kappa[i]*W[i]/factor for i in range(3))==0,"D26 parallel null trace")
            check(sum((true-coarse)*kappa[i]*W[i] for i in range(3))==0,"D26 parallel tail")

    # Concentration tests for the bounds in (5.9), (7.1) and (7.9).
    delta, eps = F(1,64), F(1,32)
    for r in (6,9,12,18):
        m, lam = 2**(6*r), 2**(9*r)
        d = delta/2**(3*r)
        height, width = eps*2**r, d/(eps**2*2**(2*r))
        check(width<=d, "D26 burst inside interval")
        for bursts in (1,3,37):
            X = bursts*height**2*(width/bursts)
            check(X==d and lam*X/m==delta, "D26 disjoint bursts")
            check(m*d*X==delta**2 and m*width*X<=delta**2, "D26 short and long intervals")
            peak = min(height*2**(3*r), eps*2**(4*r))
            check(d*peak==delta*eps*2**r, "D26 pointwise label obstruction")
            # The anchor can lie off the support. The accumulated part of K survives.
            P, K0 = 1+m*d, m*X
            check(P*K0/m==X+delta**2, "D26 unscaled angular derivative")
            check((eps**2*2**(2*r))**2*d*X/m == (eps**2/2**(4*r))**2*m*d*X,
                  "D26 integrated third derivative contribution")
    check(d*peak>1, "D26 concentration beyond the naive label bound")
    for j in range(1,61):
        m, lam = 2**(2*j//3), 2**j
        d = delta/lam**2
        X = delta/2**((j+2)//3)
        check(m*d < 1 and m*X*d<=delta**2 and lam*X/m<=2*delta, "D26 arbitrarily thin slab")
    print("PASS  D26 parallel waves, signed jets, time concentration and refined error")


def dispersion_checks():
    from itertools import product
    # Unit time cells after scaling by lambda. Count multiplicities at faces.
    peak = 0
    for offsets in product((0, F(1, 2), 1), repeat=5):
        times = [k+offset for k,offset in enumerate(offsets)]
        mass = max(sum(t<=s<=t+1 for s in times) for t in times)
        peak = max(peak,mass)
        check(mass<=3, "D27 closed observation cells")
    check(peak==3, "D27 shared faces can attain three")

    # Nested time levels at height 2^j. Retain the diagonal for the atom model.
    times = (0,0,1,3,4,16,24,25,28,40)
    mass = max(sum(t<=s<=t+1 for s in times) for t in times)
    levels = (3,1,2,1,-1,4,1,0,1,2)
    for js in ((-1,0,1,2,3,4),(-1,2,4)):
        sizes = {j:sum(l>=j for l in levels) for j in js}
        S = sum(2**(2*j)*sizes[j]**0.5 for j in js)
        g = [sum(2**j/sizes[j]**0.5 for j in js if j<=l) for l in levels]
        paired = sum(a*b/(1+abs(t-s))**0.5 for t,a in zip(times,g)
                     for s,b in zip(times,g))
        bound = sum(2**(j+l)*sizes[j]**0.5 for j in js for l in js if l<=j)
        check(paired<=8*mass**0.5*bound and bound<=2*S, "D27 Lorentz level sum")

    # Equal fourth-power contributions from disjoint angular sectors.
    for j in range(1,21):
        lam = 2**(6*j+6)
        length, gamma, height = F(16**j,lam), F(1,4**j), lam//2**j
        check(lam*length*gamma**2==1 and height**4*length==lam**3,
              "D27 packet time, width and height")
        check(gamma/4<gamma/2 and length**3*lam<=F(1,64),
              "D27 disjoint sectors within a short slab")
    # Exhaust the sign choices for complex contributions, including cancellations.
    for values in ((1,1,1j,1j,1+1j),(1j,2,-2j,2j,-1j),(2,-1,1,-2,2)):
        sums = [sum(a*b for a,b in zip(values,sgn))
                for sgn in product((-1,1),repeat=len(values))]
        for z in values:
            check(2*sum(abs(w)>abs(z)/2 for w in sums)>=len(sums),
                  "D27 sign selection at a strict lower level")
    print("PASS  D27 observation cells, Lorentz levels and disjoint packet powers")


def frame_current_checks():
    from itertools import product
    # Vary H by -H (d g) H at q=0, then differentiate the solved row (5.4).
    # This checks (11.13) before imposing any trace constraint on the jet.
    signs = (-1,1,1)
    space = (1,2)
    total = 0
    for ell in ((0,0,0),(1,0,0),(-1,1,0),(0,-1,2),(2,-2,-1)):
        U = tuple(s*z for s,z in zip(signs,ell))
        def change(i,h,w):
            def dH(a,b):
                return -signs[a]*signs[b]*(ell[a]*h[b]+h[a]*ell[b])
            return (2*dH(0,i)*w[0] + dH(0,0)*w[i]
                    + sum(dH(i,j)*w[j] for j in space))
        for a,b,c,d,e,f in product((-1,0,1),repeat=6):
            J = ((a,b,c),(b,d,e),(c,e,f))
            residual = sum(change(i,J[0],J[i])-change(i,J[i],J[0]) for i in space)
            predicted = (4*U[0]*(a*(d+f)-b*b-c*c)
                         + U[1]*(b*f-c*e) + U[2]*(c*d-b*e))
            check(residual==predicted, "D28 tilt and spatial divergence")
            total += 1
    for j,k in product(range(24),repeat=2):
        M,K = 2**j,2**k
        check(min(M,K)**2 * 2**abs(j-k)==M*K, "D28 normalized cutoff convolution")
        # Frequency K, amplitude epsilon M K^(-4/3), epsilon=2^(-6).
        log_b = -6+j-F(5,6)*k
        log_r = -12+2*j-F(2,3)*k
        check(log_r==F(6,5)*(j-6)+F(4,5)*log_b, "D28 residual interpolation")
    # Direct coordinate calculation with a nonzero shift, diagonal spatial metric
    # diag(d1^2,d2^2) and Y=(5T +/- 3e1)/4 for a slice-orthonormal e1.
    count = 0
    for n,d1,d2 in ((F(1),F(1),F(1)),(F(10,9),F(12,11),F(9,10))):
        for v,w1,w2,sgn in product(range(-2,3),range(-2,3),range(-2,3),(-1,1)):
            beta = (F(1,9),-F(1,10))
            a,b = F(5,4),F(3*sgn,4)
            rho = n*d1*d2
            Y = (a/n,b/d1-beta[0]*a/n,-beta[1]*a/n)
            up = (-v/n,w1/d1+beta[0]*v/n,w2/d2+beta[1]*v/n)
            G = (n*v+beta[0]*w1*d1+beta[1]*w2*d2,w1*d1,w2*d2)
            contraction = sum(x*y for x,y in zip(G,up))
            component = sum(x*y for x,y in zip(G,Y))
            h,j1,j2 = [rho*(-x*component+y*contraction/2) for x,y in zip(up,Y)]
            mass = d1*d2*(a*(v*v+w1*w1+w2*w2)/2+b*v*w1)
            check(mass==h and h>=d1*d2*(v*v+w1*w1+w2*w2)/4, "D28 slice density")
            check(j1*j1+j2*j2<=4*h*h, "D28 shrinking balls and annuli")
            for sign in (-1,1):
                check(2*h+sign*(3*j1+4*j2)/5>=0, "D28 oriented boundary flux")
            count += 1
    print(f"PASS  D28 tilt identity ({total} jets), dyadic rates and shifted currents ({count})")


def form_average_checks():
    from itertools import product
    from random import Random

    # One-dimensional adjoint model. Integrate polynomials on [0,1] in
    # the input l. The density and the scalar vector field both vary.
    def times(p,q):
        out = [0]*(len(p)+len(q)-1)
        for i,x in enumerate(p):
            for j,y in enumerate(q):
                out[i+j] += x*y
        return out
    def derivative(p):
        return [i*p[i] for i in range(1,len(p))]
    def integral(p):
        return sum(x*F(1,i+1) for i,x in enumerate(p))
    def minus(p,a,q):
        return [x-a*y for x,y in zip(p,q,strict=True)]
    rho,field,cutoff = [2,1],[3,-1,1],[0,1,-1]
    flux = times(rho,field)
    def pair(kernel,test):
        return integral(times(times(rho,kernel),test))
    for t in (F(0),F(2,5),F(1)):
        K = times(cutoff,[t,0,1])
        L = times(cutoff,[1,t,0])
        Kt,Lt = times(cutoff,[1,0,0]),times(cutoff,[0,1,0])
        m,n = pair(K,[1]),pair(L,[1])
        a = m/n
        da = (pair(Kt,[1])*n-m*pair(Lt,[1]))/n**2
        Z = minus(K,a,L)
        Zt = minus(minus(Kt,a,Lt),da,L)
        check(da!=0 and pair(Z,[1])==pair(Zt,[1])==0, "D30 mass derivative")
        for test in ([1],[0,1],[1,0,-3],[1,2,0,1]):
            output = (3-t+t*t)*pair(Zt,test)
            lhs = output-pair(Z,times(field,derivative(test)))
            simultaneous = output+pair(times(field,derivative(Z)),test)
            adjoint = integral(times(times(derivative(flux),Z),test))
            check(lhs==simultaneous+adjoint, "D30 weighted adjoint")
            if test==[1]:
                check(lhs==0 and adjoint!=0, "D30 commutator constant test")

    # Metric-compatible connections at independent endpoints. Compare
    # the uncontracted derivative list with the two reduced kernels.
    rng = Random(3014)
    I,m = range(3),(-1,1,1)
    def draw():
        return rng.randrange(-11,12)
    def endpoint():
        low = {(c,a,d):draw() for c,a,d in product(I,repeat=3)}
        A = {(c,a,d):m[d]*(low[c,a,d]-low[c,d,a])
             for c,a,d in product(I,repeat=3)}
        div = [sum(A[a,c,a] for a in I) for c in I]
        C = {(c,a,d):A[c,a,d]-A[a,c,d] for c,a,d in product(I,repeat=3)}
        S = {(c,a,d):C[c,a,d]+div[c]*(a==d)-div[a]*(c==d)
             for c,a,d in product(I,repeat=3)}
        for c in I:
            check(sum(m[a]*A[a,a,c] for a in I)==-m[c]*div[c], "D30 signed trace")
            check(sum(S[c,a,a] for a in I)==div[c], "D30 curl contraction")
        return A,div,C,S
    for _ in range(120):
        P,p,bracket,_ = endpoint()
        R,q,_,curl = endpoint()
        D,Z = [draw() for i in I],draw()
        for b in I:
            M = {(c,a):(D[c]+q[c]*Z)*(a==b)+Z*(R[c,a,b]-P[c,a,b])
                 for c,a in product(I,repeat=2)}
            check(sum(m[a]*M[a,a] for a in I)==m[b]*(D[b]+p[b]*Z),
                  "D30 divergence cancellation")
            for c,a in product(I,repeat=2):
                value = D[c]*(a==b)-D[a]*(c==b)+Z*(curl[c,a,b]-bracket[c,a,b])
                check(M[c,a]-M[a,c]==value, "D30 curl residual")

    # Quadratic part of (11.7) followed by Gram normalization.
    for b in I:
        for _ in range(24):
            prev = [0,0,0]
            D = {(c,a,d):0 for c,a,d in product(I,repeat=3)}
            for l in range(5):
                w = [draw(),0,0] if b else [0,draw(),draw()]
                curr = [prev[d]+w[d] for d in I]
                for c,a,d in product(I,repeat=3):
                    # Only derivatives of the tested (zero) b entry
                    # enter the trace of the projected connection.
                    D[c,a,d] += m[d]*(w[d]*prev[c]*(a==b)-curr[c]*(d==b)*w[a])
                prev = curr
            twice = sum(D[c,b,c]-m[b]*m[c]*D[c,c,b] for c in I)
            check(twice==sum(m[c]*prev[c]**2 for c in I), "D30 block telescoping")

    for j in range(2,12):
        v = F(2*j,j*j+1)
        gamma = F(j*j+1,j*j-1)
        check(gamma**2*(1-v*v)==1 and gamma-1-v*v*gamma**2==-gamma*(gamma-1),
              "D30 boost and volume derivative")
    for sign in (-1,1):
        for width in (1,2,4,8):
            S = list(range(32)) if sign==1 else list(range(32,64))
            for times in (S,S[::3],S[:1],S[-1:]):
                for l in range(64):
                    hits = sum(1 for t in times if 1<=sign*(l-t)<=width)
                    check(hits<=min(width,len(times)), "D30 translated time pulse")
    print("PASS  D30 adjoint, 120 pairs of connections, 72 block tests, boosts and time pulses")


def frozen_system_checks():
    # Test the full first order formula at one spatial mode. Divide out
    # the common Fourier factor of psi; at zero use the continuous limit.
    from cmath import exp
    from math import sqrt, sin, cos
    from itertools import product

    I = range(3)
    def inner(x,y):
        return -x[0]*y[0]+x[1]*y[1]+x[2]*y[2]
    def combine(u,x,v,y):
        return [u*x[i]+v*y[i] for i in I]
    def transition(t,side):
        if t<=1:
            return 1.,0.,0.
        s = t-1
        return (1-10*s**3+15*s**4-6*s**5,
                -30*side*s*s*(1-s)**2,-60*s*(1-s)*(1-2*s))

    frames = [((1,0,0),(0,1,0),(0,0,1)),
              ((1,.25,0),(0,1,0),(0,0,1)),
              ((1.12,-.15,.17),(.21,.9,.2),(-.1,.13,1.06))]
    count,steps = 0,512
    worst = 0.
    for A,(x,y),side in product(frames,[(0,0),(2,-1),(-1,3)],(-1,1)):
        normal = A[0]
        eta = combine(x,A[1],y,A[2])
        a = inner(normal,normal)
        drift = inner(normal,eta)/a
        omega = sqrt(drift**2-inner(eta,eta)/a)
        for tau in (-drift-omega,-drift+omega,0.37,-1.23):
            wave = combine(tau,normal,1,eta)
            remote = potential = time_row = 0j
            for i in range(2*steps+1):
                t = side*i/steps
                chi,dchi,ddchi = transition(abs(t),side)
                weight = (1 if i in (0,2*steps) else 4 if i%2 else 2)/(3*steps)
                # Spatial pairing at -xi. V and DV include the phase
                # of the column. Differentiate only the kernel in W'.
                phase = weight*exp(1j*t*(tau+drift))/a
                V = phase*(sin(t*omega)/omega if omega else t)
                DV = phase*cos(t*omega)
                remote -= side*a*(2*dchi*DV+ddchi*V)
                potential += side*chi*V
                time_row += side*(dchi*V+chi*(DV+1j*drift*V))
            kernel = combine(time_row,normal,-1j*potential,eta)
            for col in I:
                v = [int(i==col) for i in I]
                div = 1j*inner(wave,v)
                for b in I:
                    curl = [1j*(wave[i]*v[b]-wave[b]*v[i]) for i in I]
                    source = -kernel[b]*div-inner(kernel,curl)
                    worst = max(worst,abs(remote*v[b]+source-v[b]))
                count += 1
    check(worst<1e-7, f"D31 forced Fourier columns {worst}")

    # In scaled variables the jump along the normal must give
    # -r^{-2} psi(y/r) I; tangential differentiation gives no delta.
    for n,side,j in product(range(-4,5),(-1,1),(0,1,8,17)):
        row = [F(1),F(n,17),F(-n,25)]
        a = inner(row,row)
        r = F(1,2**j)
        for b,col in product(I,repeat=2):
            v = [int(i==col) for i in I]
            curl = [row[i]*v[b]-row[b]*v[i] for i in I]
            trace = -side*(row[b]*inner(row,v)+inner(row,curl))/(a*r*r)
            check(-side*trace*r**2==v[b], "D31 oriented scaled trace")
        # theta=(sigma-k*z1,z) for the time shear. A signed
        # symmetric pair minus twice the center tests a second moment.
        k = row[1]
        points = [(F(1),1),(F(-1),1),(F(0),-2)]
        sigma = side*F(7,5)
        mass = sum(c*(sigma-k*z)**2 for z,c in points)
        mixed = sum(c*z*(sigma-k*z) for z,c in points)
        check(mass==2*k*k and mixed==-2*k, "D31 tilted moments")
    print(f"PASS  D31 full Fourier columns ({count}, error {worst:.2g}), scaled jumps and tilt")


def coordinate_recovery_checks():
    # Compare (16.14) with integration by parts on the actual fluxes.
    # Rational frames test the algebra independently of the frame construction.
    from itertools import product
    I = range(3)

    def inner(x,y):
        return -x[0]*y[0]+x[1]*y[1]+x[2]*y[2]

    def frame(n):
        A = [[F(i==j)+F(n+2*i-3*j,79+5*i+j) for j in I] for i in I]
        det = sum(A[0][i]*(A[1][(i+1)%3]*A[2][(i+2)%3]
                          -A[1][(i+2)%3]*A[2][(i+1)%3]) for i in I)
        check(det>0 and inner(A[0],A[0])<0, "D32 frame orientation")
        return A,1/det

    count = 0
    for n in range(-4,5):
        A,rho_v = frame(n)
        e,rho = frame(2-n)
        center,rho_p = frame(n-2)
        a = inner(A[0],A[0])
        # Hessian of the scalar potential, including time-space entries.
        S = [[F(1+i+j+n,9+i*j) for j in I] for i in I]
        z = [[sum(S[i][k]*A[k][b] for k in I) for b in I] for i in I]
        psi = -sum(inner(z[i],A[i]) for i in I)
        for j,b in product(I,repeat=2):
            # Input G=dx^j. Only the divergence row varies with e.
            curl = [[rho_v*(A[i][k]*A[j][b]-A[j][k]*A[i][b])
                     for k in I] for i in I]
            div = [rho*inner(e[i],e[j]) for i in I]
            defect = [rho_v*inner(A[i],A[j])-div[i] for i in I]
            frozen = rho_v*A[j][b]
            direct = -sum(z[i][b]*div[i]+inner(z[i],curl[i]) for i in I)
            split = psi*frozen+sum(z[i][b]*defect[i] for i in I)
            check(split==direct, "D32 regular derivative of the coordinate kernel")
            for side in (-1,1):
                # Outward conormal contracted with the active trace.
                trace = -side*(A[0][b]*div[0]+inner(A[0],curl[0]))/a
                boundary = rho_p*center[j][b]-(-side)*trace
                proposed = rho_p*center[j][b]-frozen+A[0][b]*defect[0]/a
                check(boundary==proposed, "D32 weighted coordinate trace")
                count += 1

    # On an m by m periodic square take a(x,x+y)=m 1_{x+y=0}
    # and input m 1_{0}. Both normalized L2 norms are one. This
    # concentrates at the translated input and saturates the kernel bound.
    for m in (2,5,11):
        points = list(product(range(m),repeat=2))
        def shifted(x,y):
            return ((x[0]+y[0])%m,(x[1]+y[1])%m)
        def spike(x):
            return m*int(x==(0,0))
        for y in points:
            check(sum(spike(shifted(x,y))**2 for x in points)==m*m,
                  "D32 fixed displacement square integral")
        out = [F(sum(spike(shifted(x,y))*spike(shifted(x,y)) for y in points),m*m)
               for x in points]
        check(sum(a*a for a in out)==m*m, "D32 localized kernel bound at equality")
    print(f"PASS  D32 coordinate flux and oriented trace ({count}), local square integrals")


def projected_average_checks():
    # Taylor about a moving base in nine entries, followed by fourth powers.
    power = 2-F(9,4)
    check(power > -1 >= power-1 and 1/(power+1) == F(4,3), "averaged Taylor integral")
    check(F(1,3)-(1-F(1,3))/4 == F(1,6), "projection error on the slab")

    # Signed convolution on a cyclic grid. Vary a single diagonal entry b
    # so that the parameter is also the determinant. Vary the density separately.
    size = 13
    kernel = {-2:F(-1,8), -1:F(-3,8), 0:F(1), 1:F(-1,4), 2:F(-1,4)}
    check(sum(kernel.values()) == 0, "kernel has zero mass")
    b = [1+F((i%7)-3,32) for i in range(size)]
    rho_inv = [b[i]+F((-1)**i,i+12) for i in range(size)]
    u = [(5*i+1)%11-5 for i in range(size)]
    v = [i%4-2 for i in range(size)]
    def profile(a,i):
        return u[i]+(a-1)*v[i]
    total = worst = 0
    for x in range(size):
        left = outside = split = weight = square = 0
        for y,k in kernel.items():
            z = (x-y)%size
            val = profile(b[z],z)
            frozen = profile(b[x],z)
            left += k*rho_inv[z]*val
            outside += k*b[x]*frozen
            split += k*((rho_inv[z]-b[x])*val+b[x]*(val-frozen))
            weight += abs(k)*(abs(rho_inv[z]-b[x])+abs(b[z]-b[x]))**2
            square += abs(k)*(abs(u[z])+2*abs(v[z]))**2
        check(0 <= (left-outside)**2 == split**2 <= weight*square,
              "determinant split and weighted convolution")
        worst = max(worst,weight)
        total += split**2
    check(0 < total <= worst*sum(map(abs,kernel.values()))*
          sum((abs(a)+2*abs(d))**2 for a,d in zip(u,v)), "slice square integral")

    # M_l r = 16^l. Sample the integrated logarithmic cost with L <= 63
    # and compare the kernel term at the origin with the center value.
    for n in (1,8,32,128):
        harmonic = sum(F(1,l) for l in range(1,n+1))
        tail = sum(F(1,l*256**l) for l in range(1,n+1))
        cost = sum(F(4*l+6,l*l) for l in range(1,n+1))
        check(tail <= F(1,255) and 4*harmonic <= cost <= 4*harmonic+12,
              "one-cell density test")
    print(f"PASS  D33 parameter powers, {size} signed convolution tests and density sums")

def scalar_trace_checks():
    from itertools import product
    # (18.7). Keep both end terms when the slope used for comparison
    # differs from the last partial sum at the center.
    for n in (1,2,5,16):
        s = [F((-1)**k,k+1) for k in range(n+1)]
        for v in (F(-3,5),0,F(2,3)):
            coeff = [F(1,3)+s[k+1] for k in range(n)]
            left = sum(coeff[k]*(s[k+1]-s[k]) for k in range(n))
            ends = coeff[-1]*(s[-1]-v)-coeff[0]*(s[0]-v)
            diffs = sum((coeff[k]-coeff[k-1])*(s[k]-v) for k in range(1,n))
            check(left == ends-diffs, "partial frame summation by parts")

    # A signed measure of zero mass and first moments on each time slice.
    # Under the tilted change of variables the time square sees only S_ij.
    weights = [(1,2,1),(-1,-2,1),(2,-1,-2),(-2,1,-2),(0,0,2)]
    trials = 0
    for sign,t,b,c in product((-1,1),(F(1),F(3,2),F(2)),
                              (F(-1,16),F(0),F(1,32)),(F(1,8),F(-1,8))):
        h = [sign*t+b*z1+c*z2 for z1,z2,_ in weights]
        second = 2*(b+2*c)**2-4*(2*b-c)**2
        check(sum(w*val**2 for val,(_,_,w) in zip(h,weights))==second,
              "tilted second moment")
        for edge in (F(1,128),F(1,4),F(3,5)):
            tilt = abs(b)+abs(c)
            check(2*tilt*edge <= tilt**2+edge**2 and
                  2*tilt/edge <= 1+tilt**2/edge**2, "low output and two inverse powers")
        trials += 1

    # (18.12). Two signed rows with an additional channel, compressed
    # to the band. Verify the exact solve and retain nonzero leakage.
    def dot(v,w):
        return sum(a*b for a,b in zip(v,w))
    solves = 0
    for rho,theta in product((F(1,16),F(1,2),F(1),F(5)),(-1,0,1)):
        h = F(theta,64)*min(rho**2,1)
        x,y = (1+h,1-h,h),(rho,-rho,2*h)
        xx,xy,yy = dot(x,x),dot(x,y),dot(y,y)
        det = xx*yy-xy**2
        check(det > 0, "compressed trace Gram matrix")
        for p,q in ((F(2),F(-1)),(F(-4),F(3)),(F(0),F(5))):
            g = ((yy*p-xy*q)/det,(xx*q-xy*p)/det)
            f = [a*g[0]+b*g[1] for a,b in zip(x,y)]
            check((dot(x,f),dot(y,f))==(p,q), "exact projected rows")
            check(dot(f,f)==dot(g,(p,q)) and
                  dot(g,g)<=4*((p/2)**2+(q/(2*rho**2))**2), "data cost")
            check(f[2]==h*(g[0]+2*g[1]) and (not h or f[2]!=0), "off-band row")
            solves += 1
    # D34 supplement (5) and (19). Keep input and output radii distinct
    # in the correction of the first row of the rescaled trace map.
    for t in (F(-1,9),F(1,32),F(0),F(1,17)):
        kappa = F(3,4)
        w,d = F(4,5)*2*t/(1-t*t),(1+t*t)/(1-t*t)
        check(d*d==1+(1+kappa*kappa)*w*w, "temporal tilt density")
        u0, u1 = -kappa/(d*d), (1+kappa*kappa)*w/(d*d)
        a01, a11 = -u0*w*d, (1-u1*w)*d
        check(a11*d==1 and -a01/a11==-kappa*w, "normalized frame and inverse row")
        check(-a01**2+2*kappa*w*a01*a11+(1+w*w)*a11**2==1, "unit spatial column")
    for rin,rout in product((F(1,128),F(1,4),F(1)),repeat=2):
        change = (rin-rout)/16
        phase = 1+rin*change
        flat = int(rout==rin)
        check(rout*(phase-1+flat)/rin == flat+rout*change,
              "input inverse cancels before output radius")
    print(f"PASS  D34 frame tails, {trials} tilted moments and {solves} exact band inversions")

def oneform_lorentz_checks():
    from itertools import product
    from math import sqrt

    # (19.4) with the normalization from (9.2). Check the two
    # representations independently, including ties and zero entries.
    def sorted_square(v):
        return sum((sqrt(i+1)-sqrt(i))*x*x
                   for i,x in enumerate(sorted(map(abs,v),reverse=True)))/2

    def level_square(v):
        edges = sorted(set([0]+list(map(abs,v))))
        return sum((b*b-a*a)*sqrt(sum(abs(x)>a for x in v))/2
                   for a,b in zip(edges,edges[1:]))

    arrays = list(product((-1,0,2),repeat=4))
    for v in arrays:
        check(isclose(sorted_square(v),level_square(v)),"Lorentz normalization")
        for w in arrays:
            mix = [sqrt((x*x+2*y*y)/3) for x,y in zip(v,w)]
            union = [max(abs(x),abs(y)) for x,y in zip(v,w)]
            check(sorted_square(mix) <= (sorted_square(v)+2*sorted_square(w))/3+1e-12,
                  "quadratic parameter average")
            check(level_square(union) <= level_square(v)+level_square(w)+1e-12,
                  "union of cell level sets")

    # The blocks in Section 19.3 may be enormous. Use their exact
    # multiplicities, evaluating the sorted norm in groups of ties.
    size,joined = 0,0.
    for m in range(1,65):
        old,size = size,size+16**m
        joined += (sqrt(size)-sqrt(old))*4.**(-m)/2
        check(3*m/8 <= joined <= m/2, "block growth in the squared norm")
    check(joined**2 > 25*m/4,"fourth means and fourth powers over pieces fail")
    check(1/(5-F(9,2))==2 and 4-F(9,2)<0,"Taylor remainder on the matrix cube")

    # Closed r=1 cells. Moving all windows to their first atom suffices
    # for a positive measure. Multiplicities on a shared face are retained.
    max_count = 0
    for offsets in product((F(0),F(1,2),F(1)),repeat=5):
        atoms = [i+a for i,a in enumerate(offsets)]
        count = max(sum(s<=t<=s+1 for t in atoms) for s in atoms)
        max_count = max(max_count,count)
    check(max_count==3,"sampling multiplicity")

    # Source on five unit intervals. Locate each interior level by
    # interpolation inside a positive segment, then integrate again.
    trials = 0
    for density in product((0,1,9),repeat=5):
        total = sum(density)
        energy = 1+total
        for kappa in (F(1,2),F(1,3),F(1,8),F(1,17)):
            cuts,level,cumulative = [F(0)],kappa*energy,0
            for i,a in enumerate(density):
                while level<total and level<=cumulative+a:
                    cuts.append(i+(level-cumulative)/a)
                    level += kappa*energy
                cumulative += a
            cuts.append(F(len(density)))
            masses = [F(sum(a*max(0,min(i+1,t)-max(i,s)) for i,a in enumerate(density)),energy)
                      for s,t in zip(cuts,cuts[1:])]
            check(all(s<t for s,t in zip(cuts,cuts[1:])) and len(masses)<=1+1/kappa,
                  "strictly ordered source cuts")
            check(sum(masses)==F(total,energy) and max(masses)<=kappa,
                  "piece masses relative to the original denominator")
            for p in (2,4):
                check(2*sum(x**p for x in masses)<=2*kappa**(p-1),"absorption on both halves")
            trials += 1
    print(f"PASS  D35 Lorentz exchange, block and atom tests, {trials} source partitions")

def exact_wave_checks():
    from itertools import product
    from math import sqrt

    # (20.4) on graphs with shift. Check the time row separately
    # since an error in the shift can preserve symmetry.
    I = range(3)
    matrix_tests = 0
    for q in product((F(-1,5),F(0),F(1,7)),repeat=3):
        dual = [-q[0],q[1],q[2]]
        margin = 1+sum(x*y for x,y in zip(q,dual))
        H = [[(-1,1,1)[i]*(i==j)-dual[i]*dual[j]/margin for j in I] for i in I]
        S = [[-H[0][0],0,0],[0,H[1][1],H[1][2]],[0,H[2][1],H[2][2]]]
        check(S[0][0]>0 and S[1][1]>0 and S[1][1]*S[2][2]>S[1][2]**2,
              "positive symmetrizer")
        for i in (1,2):
            A = [[-2*H[0][i]/H[0][0],-H[i][1]/H[0][0],-H[i][2]/H[0][0]],
                 [int(i==1),0,0],[int(i==2),0,0]]
            SA = [[sum(S[j][l]*A[l][k] for l in I) for k in I] for j in I]
            check(SA[0]==[2*H[0][i],H[i][1],H[i][2]] and
                  all(SA[j][k]==SA[k][j] for j in I for k in I),"wave system signs")
            matrix_tests += 1

    # In units of r, include the shortest slabs and both sides of
    # each change in the number of disjoint sectors. Work in powers
    # four to remove the normalization sqrt(N_0) in (20.10).
    cases = 0
    for j in range(10):
        for offset in (F(-1,4),F(0),F(1,4)):
            length = 16**j+offset
            n = max(1,1+j-int(offset<0))
            widths = [min(length,F(16**i)) for i in range(n)]
            old,total = 0,0
            for i,d in enumerate(widths):
                check(d*F(1,4**i)**2<=1,"packet coherence")
                level4 = F(1,16**i*n*n)
                check(level4*d==min(length,F(1))/n**2,"normalized packet level")
                total += level4*(d-old)
                old = d
            check(F(15,16)*min(length,F(1))/n <= total <= min(length,F(1))/n,
                  "ordinary fourth power can miss all levels")
            cases += 1

    # (20.11), (20.13), (20.14). Nested time windows, disjoint
    # value intervals. Use finite level sets with nonconstant heights.
    trials = 0
    for vals in product((0,1,2,4,8,16,32),repeat=4):
        edges = sorted(set(vals+(0,)))
        norm2 = sum((b*b-a*a)*sqrt(sum(x>a for x in vals))/2
                    for a,b in zip(edges,edges[1:]))
        cost = sum(level**2*sqrt(sum(x>level/2 for x in vals[:d]))
                   for d,level in enumerate((32,16,8,4),1))
        check(3*cost/32 <= norm2+1e-12,"Lorentz charge on disjoint levels")
        trials += 1
    for j in range(65):
        p = 1+j/64
        check((4**(-p)-8**(-p))/p>=3/128,"uniform real-wave factor")
    for a,b,x,y in product((-4,-1,0,1,4),repeat=4):
        if a*a+b*b>1:
            check(max(abs(complex(x,y)+s*complex(a,b)) for s in (-1,1))>1,
                  "one packet sign succeeds")
        if abs(complex(a,b)+1j*complex(x,y))>2:
            check(max(abs(complex(a,b)),abs(complex(x,y)))>1,
                  "complex-linear real-wave selection")
    print(f"PASS  D36 symmetrizers ({matrix_tests}), scale endpoints ({cases}), "
          f"level counts ({trials}) and real waves")

def reconstruction_checks():
    third = F(1,3)
    for sigma in (third,F(3,8),F(1,2),F(7,8)):
        for j,k in ((4,0),(0,4),(19,9),(6,23)):
            top,low = 2**max(j,k),2**min(j,k)
            lo,hi = top//2-2*low,2*top+2*low
            check(top//4 < lo and hi < 4*top, "D37 coefficient annuli")
            gap = (sigma+third)*j - sigma*k
            if k<j:
                power = gap - 4*third*j+k
                check(power == -(1-sigma)*(j-k), "D37 output above input")
            else:
                power = gap + j-4*third*k
                check(power == -(4*third+sigma)*(k-j), "D37 return to the ball")
            check(power <= -F(1,8)*abs(j-k), "D37 summable tails")
        check(sigma+third-2*third == sigma-third, "D37 weighted commutator")
    for n in range(2,49):
        total = sum(F(1,k**2*(n-k)**2) for k in range(1,n))
        check(n*n*total < 16, "D37 two-factor degree convolution")
    # A time entry rho and a spatial axis along ell_sp.  The omitted
    # transverse direction is fixed.  Differentiate -det(g) at q^L
    # along (1,omega) by an exact centered difference of a quadratic.
    for t,x in [(0,0),(F(1,2),0),(0,F(1,3)),(F(-1,3),F(1,4))]:
        rho = F(1 if t>=0 else -1,64)
        g00,g01 = -1+2*t*rho+rho**2,x*rho
        det = g00-g01**2
        u0,u1 = (t+rho-g01*x)/det,(g00*x-g01*(t+rho))/det
        omega = 1 if u0*u1>=0 else -1
        c_omega = u0+omega*u1
        check(abs(c_omega)==abs(u0)+abs(u1)>0, "D37 choice of direction")
        def density_sq(z):
            v,y = rho+z,omega*z
            return (x*v+(t+v)*y)**2-(-1+2*t*v+v**2)*(1+2*x*y+y**2)
        z = F(1,32)
        log_a = -(density_sq(z)-density_sq(-z))/(4*z*density_sq(0))
        check(log_a == -c_omega, "D37 graph normal factor")
        # M_01 = omega, M_11 = 1, Z = (0,omega), delta(eZ) = -U_L.
        slot = -omega*(omega*u0+u1)
        forward = log_a+2*slot
        check((forward,-forward,log_a-forward)==(-3*c_omega,3*c_omega,2*c_omega),
              "D37 three leading coefficients after normalization by a_L")
    print("PASS  D37 annuli, summation, majorant and frame coefficients")

def source_increment_checks():
    # Check the time row of (5.7) at the plane and the spatial divergence.
    for u in ((-2,0,0),(0,2,3),(1,-2,3)):
        for a,z1,z2,x,y,w in ((2,3,-1,5,3,-4),(1,-1,0,1,0,0),(0,1,3,0,0,0)):
            h = (a,z1,z2)
            rows = ((z1,x,y),(z2,y,w))
            def row(i,v,r):
                val = (-2*u[0]*v[i]+2*u[i]*v[0])*r[0]
                return val+sum((2*u[0]*v[0]*(i==j)-u[i]*v[j]-u[j]*v[i])*r[j]
                               for j in (1,2))
            got = sum(row(i,h,r)-row(i,r,h) for i,r in enumerate(rows,1))
            temporal = 4*u[0]*(a*(x+w)-z1*z1-z2*z2)
            spatial = u[1]*(z1*w-z2*y)+u[2]*(z2*x-z1*y)
            check(got==temporal+spatial, "D38 signed time row")
    # The time jets of consecutive cutoffs enter different matrix slots
    # before applying the Lorentzian Gram derivative.
    sign = (-1,1,1)
    for previous in (0,1):
        for p,q,x,y,w in ((1,0,1,0,0),(-2,3,-1,4,5),(0,2,4,3,-2)):
            mat = ((0,p,q),(previous*p,0,0),(previous*q,0,0))
            skew = [[F(mat[i][j]-sign[i]*sign[j]*mat[j][i],2)
                     for j in range(3)] for i in range(3)]
            theta = ((x+w,0,0),(0,x,y),(0,y,w))
            div = -sum(theta[i][1]*skew[i][0]+theta[0][i]*skew[i][1]
                       for i in range(3))
            check(div == -F(1+previous,2)*(p*x+q*y+p*(x+w)), "D38 two frame slots")
    # Test the powers by varying each logarithmic parameter independently.
    check(F(1,2)-F(1,3)==F(1,6) and F(6,5)-F(1,2)==F(7,10), "D38 geometric sums")
    for i in range(4):
        m,e,k,L = [F(int(j==i)) for j in range(4)]  # mu, epsilon, |kappa|, Lambda
        carrier = L+2*m-6*(k+e)
        alpha = e-m/3
        d = alpha-4*carrier/3
        low = alpha-5*carrier/6
        high = k+2*d+2*carrier
        check((m+carrier-L)/6+k+e == m/2, "D38 threshold for the two inputs")
        check(high-low == L/6, "D38 ratio in the lower bound")
        B = m/2+low
        R = F(6,5)*(m+e)+F(4,5)*B
        cost = -3*m/2+5*k+6*e
        check(k-3*m/2+R == (4*B+cost)/5, "D38 weighted mean")
        check(m/2+high == cost-2*L/3, "D38 additive loss")
        tail = 2*alpha-2*carrier/3
        check(m+2*low+high == 2*B+k+tail, "D38 cost of the quadratic tail")
        check(m+2*low+high == low+k-3*m/2+B+R, "D38 intermediate bound")
    print("PASS  D38 time row, Gram derivative, both slots, frequency threshold and costs")

def full_translation_checks():
    # A retained quadratic tail with a return to level zero, (23.3).
    mu = [2**l for l in range(10)]
    d = [F((3*l+1)%5,32*m) for l,m in enumerate(mu)]
    alpha = [F((l+2)%4,m) for l,m in enumerate(mu)]
    rates = [sum(n*a for n,a in zip(mu,d) if n <= m) for m in mu]
    for scale in (1,F(3,8),F(1,1024)):
        w = [min(1,scale*m) for m in mu]
        cost = sum(w[l]*d[l]*rates[l]*sum(a*a for a in alpha[l+1:])
                   for l in range(len(mu)))
        reverse = sum(a*a*sum(w[l]*d[l]*rates[l] for l in range(k))
                      for k,a in enumerate(alpha))
        check(0 < cost == reverse <= sum(a*b for a,b in zip(d,rates))*
              sum(u*a*a for u,a in zip(w,alpha)), "D39 ordered tail")
    for l,m in enumerate(mu):
        R = sum(n*a for n,a in zip(mu[:l+1],d))
        change = sum(d[k]*(mu[k]+R) for k in range(l))
        check(change <= R*(1+sum(d[:l])), "D39 earlier rows")
        check(R*R <= 2*m*sum(n*a*a for n,a in zip(mu[:l+1],d)),
              "D39 retained square sum")
    # The shifted convolution kernel agrees on both sides of the split.
    for sigma in (1/3,1/2,7/8):
        for k in (0,1,7,29):
            for v in range(-12,42):
                theta = 2.0**(-k)
                a = min(1,theta*2.0**v)*2.0**(-sigma*v)
                b = theta**sigma*min(2**((1-sigma)*(v-k)),2**(-sigma*(v-k)))
                check(isclose(a,b,rel_tol=1e-13), "D39 shifted weights")
    # Derive the two off-diagonal entries from the consecutive cutoff
    # values, skew with m, and contract against the mixed second form.
    sign = (-1,1,1)
    for f,c,u,v in ((1,0,(1,0),(0,0)),(2,3,(4,-1),(-3,1)),(5,-2,(1,2),(1,-3))):
        mat = [[0]*3 for _ in range(3)]
        for j in (1,2):
            a,b = u[j-1],v[j-1]
            mat[0][j] = -(f-c)*b
            mat[j][0] = -(c*b+(f-c)*a)
        skew = [[F(mat[i][j]-sign[i]*sign[j]*mat[j][i],2)
                 for j in range(3)] for i in range(3)]
        div = -sum(2*skew[j][0]*u[j-1] for j in (1,2))
        check(div == sum(((f-c)*a+f*b)*a for a,b in zip(u,v)), "D39 cubic trace")
    # For the power map, compute masses by pulling back intervals
    # including intervals meeting a time face. At gamma=0 there is an atom.
    for gamma in (F(0),F(1,4),F(1,2),F(7,8)):
        for m in mu:
            r = F(1,m)
            masses = []
            for i in range(-1,2*m+1):
                lo,hi = F(i,2*m),F(i+2,2*m)
                if gamma:
                    mass = float(min(1,hi))**float(gamma)-float(max(0,lo))**float(gamma)
                else:
                    mass = int(lo <= 0 <= hi)
                masses.append(mass)
            check(isclose(m*max(masses),m**float(1-gamma)), "D39 window power")
    print("PASS  D39 ordered tail, changed rows, shifted weights, cubic trace and window power")

def short_chord_checks():
    from itertools import product
    from math import cos, log1p, sqrt
    # Check the old and truncated minima at both edges and in the interior.
    # Use B constant on unit cells so the integral over each window is exact.
    obstructions = 0
    for r,L in product((2,4,8,16),(0,1,2,3,5,9,16,32)):
        for values in ([F(1)]*max(1,L),[F(1+(3*k+1)%7,3) for k in range(max(1,L))]):
            D = sum(values[:L])/r
            for t in range(L+1):
                def local(d):
                    return min(values[max(0,t-d):min(t+d,L)] or values)
                old = max(F(d,r)*local(d) for d in range(1,r+1))
                short = max((F(d,r)*local(d) for d in range(1,min(r,L)+1)),default=0)
                check(old==max(short,min(values)) and short<=D, "D40 short window")
                check((old<=D)==(min(values)<=D), "D40 exact criterion")
                if L<r and len(set(values))==1:
                    check(old>D and (not L or old==D*r/L), "D40 missing factor")
                    obstructions += 1
    # Compare the two geometric sums for the tail, including an empty
    # short range and intervals much shorter than the chord.
    for length,power in product((0,1,4,9,17,65),range(0,25,3)):
        b = 2**power
        work = [min(b*2**(-n/2),2**(n/2-length))
                if n>=length else 2**(-n/2) for n in range(1,65)]
        check(sum(work)<=8*(1+sqrt(b*2**(-length))), "D40 slope tail")
        check(sum(2**(-n)*x for n,x in enumerate(work,1))<=4*(1+2**(-length)),
              "D40 height tail")
    # Exact Gram correction for a null initial slope. Compute the time row
    # from the product, then check it against the signed coordinate formula.
    indices = range(3)
    def dot(a,b):
        return sum(x*y for x,y in zip(a,b))
    def sharp(a):
        return (-a[0],a[1],a[2])
    def unit(i):
        return [int(k==i) for k in indices]
    jets = 0
    for tilt,x,y,sign,a in product((0,F(1,4),-F(1,4),F(1,1024)),
                                    (0,F(2,5)),(0,-F(1,3)),(-1,1),(F(1,32),F(1,512))):
        ell = (tilt,x,y)
        omega = (F(3,5),F(4,5))
        eps = 1 if tilt>=0 else -1
        v = [a*eps]+[-a*eps*sign*b for b in omega]
        V,U0 = sharp(v),sharp(ell)
        c = 1+dot(v,U0)
        a2 = (1-dot(ell,U0))/c**2
        U = [b/c+a2*w for b,w in zip(U0,V)]
        g = [[sharp(unit(i))[j]+ell[i]*v[j]+v[i]*(ell[j]+v[j])
              for j in indices] for i in indices]
        check(dot(v,V)==0 and c>0 and a2>0, "D40 null slope")
        check(all(dot(g[i],U)==ell[i]+v[i] for i in indices), "D40 vertical projection")
        def frame(X):
            w = [X[i]+a2*V[i]*dot(v,X)/2 for i in indices]
            return [w[i]-U[i]*dot(v,w) for i in indices]
        cols = [frame(unit(i)) for i in indices]
        for i,j in product(indices,repeat=2):
            check(dot(cols[i],[dot(row,cols[j]) for row in g])==sharp(unit(i))[j],
                  "D40 exact Gram factor")
        shift = sign*frame([0]+list(omega))[0]
        check(shift==-a*(abs(tilt)/c+a2*a/2)<0, "D40 failure of face coverage")
        jets += 1
    # Signs of the two leading mass errors and the separated-scale costs.
    check(cos(6/4)>0, "D40 positivity for the squared profile")
    prior = 0
    for M in (4,16,64,256):
        bands = [k for n in range(1,M+1) for k in (2*n+1,2*n+2)]
        check(len(bands)==len(set(bands)), "D40 linear block pairs")
        harmonic = sum(1/n for n in range(1,M+1))
        integrated = sum(log1p(4**n)/n**2 for n in range(1,M+1))
        check(integrated<=2*harmonic and harmonic**2/integrated>prior,
              "D40 square mean and concentrated trace")
        prior = harmonic**2/integrated
    print(f"PASS  D40 short windows ({obstructions} tests of the length factor), tails, "
          f"null time rows ({jets} jets), mass sign and separated scales")

def mass_derivative_checks():
    from math import cos, sin
    for eta in (F(1,17), F(1,32), F(2,81), F(1,127), F(1,512)):
        length = (1//eta).bit_length()-1
        count = {}
        for j in range(1,33):
            r = F(1,2**j)
            d = eta*r
            last = j+length-1
            b = F(1,2**last)
            check(2*d <= b < 4*d and b*b/d < 4*b, "D41 high tail scale")
            for k in range(j,last+1):
                count[k] = count.get(k,0)+1
                check(3*d <= 2*F(1,2**k), "D41 common time in the windows")
        check(max(count.values()) == length, "D41 overlap of frequency intervals")
    # Apply (25.20) to each input separately, including the ball.
    for g in (F(1,3), F(1,2), F(5,7)):
        for j in range(1,21):
            for l in range(23):
                power = g*j-j+min(l,j)+l-(1+g)*l
                check(power == -max(j-l,0)*(1-g)-max(l-j,0)*g, "D41 slice powers")
                if j == l:
                    check((1-2*g)*(-j)+j == 2*g*l, "D41 weight at one scale")
    # Signed time derivative of the linear energy density in (25.23).
    for sign in (-1,1):
        for beta in (sign/64, sign/16):
            for x in (0,0.7,1.2,3.4):
                u, v = cos(beta)*cos(x), -sin(beta)*sin(x)
                du, dv = -sin(beta)*cos(x), -cos(beta)*sin(x)
                check(isclose(-u*du+v*dv,sin(2*beta)/2), "D41 carrier sign")
    # Jet of the modulated standing wave. The terms linear in grad A cancel.
    for lam in (8,64,1024):
        for a,p,q,h in [(1,0,0,0), (0,3,1,0), (-2,1,-3,5), (2,-4,1,-7)]:
            for c,s in [(F(3,5),F(4,5)), (F(-5,13),F(12,13))]:
                grad2 = (p*c-lam*a*s)**2+(q*c)**2
                lap = (h-lam**2*a)*c-2*lam*p*s
                check(grad2-a*c*lap == lam**2*a**2+c**2*(p*p+q*q-a*h),
                      "D41 standing wave derivative")
    print("PASS  D41 frequency windows, slice powers, carrier signs and standing wave jets")

def thin_commutator_checks():
    from math import cos, pi, sin, sqrt
    # Compare the product of projected transitions followed by Gram correction
    # to the ordered quadratic term in (26.15), including nonparallel blocks.
    def ordered(blocks):
        sums = [sum(row[i] for row in blocks) for i in range(3)]
        matrix = [[sum((sum(v[i] for v in blocks[:l])+F(row[i],2))*row[j]
                       for l,row in enumerate(blocks)) for j in range(3)] for i in range(3)]
        for i in range(3):
            for j in range(3):
                projected = sum(sum(v[i] for v in blocks[:l+1])*row[j]
                                for l,row in enumerate(blocks))
                gram = sum(F(row[i]*row[j],2) for row in blocks)
                check(matrix[i][j] == projected-gram, "D42 Gram correction")
                check(matrix[i][j]+matrix[j][i] == sums[i]*sums[j], "D42 signed symmetry")
        return matrix[0]
    rows = [(7,8,4),(3,-2,4)]
    forward, backward = ordered(rows), ordered(rows[::-1])
    check(forward[0] == backward[0] == 50 and forward[1] != backward[1],
          "D42 order of spatial entries on a null sum")
    for i in (1,2):
        blocks = [list(row) for row in rows]
        for row in blocks:
            row[i] = row[0]
        check(ordered(blocks)[i] == 50, "D42 mixed height and velocity")

    # Test both branches of (26.14), including intermediate thicknesses.
    for eta in (1/17,1/32,1/65,1/2048):
        for sigma in (1/3,3/8,1/2,5/8,7/8):
            def weight(n):
                return min(2**(n/2),2**(-n/2)/eta)*2**(-sigma*n)
            power = max(1,eta**(sigma-0.5))
            check(max(map(weight,range(1,60))) <= power*(1+1e-12), "D42 peak weight")
            levels = range(1,45)
            a = [0]+[1/sqrt(j) for j in levels]
            x = [0]+[1/(1+abs(l-18)) for l in levels]
            out = [a[j]*sum(a[l]*x[l]*weight(l-j) for l in levels if l>j) for j in levels]
            check(sum(z*z for z in out) <= power**2*sum(z*z for z in a)**2*sum(z*z for z in x),
                  "D42 two frequency indices")
    # Angular mean of the two products, then the temporal integration by parts.
    # Use k(b)=30 (b-1)^2 (2-b)^2 on [1,2] and composite Simpson quadrature.
    for beta in (-0.19,0.12):
        terms = [2*pi*n/31 for n in range(31)]
        v = sin(beta)*cos(beta)
        mean0 = sum(-v*cos(x)**2 for x in terms)/len(terms)
        meani = sum(v*sin(x)**2 for x in terms)/len(terms)
        check(isclose(mean0,-v/2) and isclose(meani,v/2), "D42 spatial moments")
    for sign in (-1,1):
        h = 1/32
        lhs = rhs = 0
        steps = 256
        for n in range(steps+1):
            z = n/steps
            weight_n = 1 if n in (0,steps) else (4 if n%2 else 2)
            beta = sign*h*(1+z-3)
            lhs += weight_n*sign/h*60*z*(1-z)*(1-2*z)*sin(beta)*cos(beta)
            rhs -= weight_n*30*z*z*(1-z)**2*cos(2*beta)
        check(isclose(lhs,rhs,rel_tol=1e-8) and lhs < 0, "D42 sign at both faces")
    print("PASS  D42 ordered frame, frequency weights, spatial moments and signed time integral")

def thin_form_checks():
    # Frame components have indices (direction, one-form slot, column).
    idx, sign = range(3), (-1, 1, 1)
    def symmetric(u, v, x, y, z):
        return ((x+z, u, v), (u, x, y), (v, y, z))
    def connection(x, y, z):
        return ((0, x, y), (x, 0, z), (y, -z, 0))
    A = [connection(2-c, 1+3*c, -2*c) for c in idx]
    V = symmetric(-3, 2, 5, -7, 1)
    D = [symmetric(c+1, 2*c, 3-c, 1-c, 4*c) for c in idx]
    def trace(X, b):
        return sum(sign[c]*X[c][c][b] for c in idx)
    def curl(X, c, a, b):
        return X[c][a][b]-X[a][c][b]
    for d in idx:
        div = sum(A[c][d][c] for c in idx)
        check(sum(sign[c]*A[c][c][d] for c in idx) == -sign[d]*div,
              "D43 frame divergence")
    # Test the center correction on general trace-free jets. At the
    # identity average a Codazzi jet leaves only the second frame slot.
    first = [[[sum(A[c][a][d]*V[d][b] for d in idx)
               for b in idx] for a in idx] for c in idx]
    second = [[[first[c][b][a] for b in idx] for a in idx] for c in idx]
    k = (-5, 3, 4)
    jet = [[[k[c]*k[a]*k[b]+first[c][a][b]+second[c][a][b]
             for b in idx] for a in idx] for c in idx]
    cyc = ((0,1,2), (1,2,0), (2,0,1))
    for X in (D, jet):
        Y = [[[X[c][a][b]-first[c][a][b]
               for b in idx] for a in idx] for c in idx]
        for b in idx:
            check(trace(Y,b) == sum(sign[c]*curl(Y,c,b,c) for c in idx)
                  + trace(second,b)-trace(first,b), "D43 trace and curl")
            if X is jet:
                check(trace(Y,b) == trace(second,b), "D43 second slot in trace")
                for c,a in ((0,1), (0,2), (1,2)):
                    check(curl(Y,c,a,b) == curl(second,c,a,b), "D43 second slot in curl")
        check(sum(curl(Y,*p)+curl(first,*p) for p in cyc) == 0, "D43 cyclic sum")
    def wedge(X, Y, c, b):
        return sum(sign[a]*(X[c][a]*Y[a][b]-X[b][a]*Y[a][c]) for a in idx)
    L, H, W = D
    R = [[L[c][a]+H[c][a]+W[c][a] for a in idx] for c in idx]
    for c,a,_ in cyc:
        check(wedge(R,W,c,a)+wedge(W,L,c,a)+wedge(H,L,c,a)+wedge(R,H,c,a) == 0,
              "D43 differentiated spatial divergence")
    # Apply the trace and curl to the carrier moments, including the
    # transverse direction. Check the signed stress on single Fourier modes.
    for v in ((0, 1, 0), (0, 0, -1), (0, F(3,5), F(-4,5))):
        J = [[[F(0) for b in idx] for a in idx] for c in idx]
        J[0][0][0] = F(1,2)
        for i in (1,2):
            for b in (1,2):
                J[0][i][b] = F(1,2)*v[i]*v[b]
                J[i][0][b] = J[i][b][0] = -J[0][i][b]
        check([trace(J,b) for b in idx] == [-1,0,0], "D43 signed temporal trace")
        for b in idx:
            check(curl(J,1,2,b) == 0, "D43 spatial curl of carrier")
            for i in (1,2):
                check(curl(J,0,i,b) == v[i]*v[b], "D43 mixed curl matrix")
        for x,y in ((2,-1), (-4,-3), (0,3)):
            for h in (0,1):
                U = symmetric(x,y,h*x*x,h*x*y,h*y*y)
                stress = sum(-trace(J,b)*U[0][b]+sum(U[i][b]*curl(J,0,i,b)
                             for i in (1,2)) for b in idx)
                check(stress == h*(x*x+y*y+(v[1]*x+v[2]*y)**2), "D43 stress sign")
    # Powers of (r, eta, a, M) in (27.24) and (27.25).
    def plus(*terms):
        return tuple(map(sum,zip(*terms)))
    def scale(p,u):
        return tuple(p*x for x in u)
    source, field = (-2,0,3,1), (-1,0,1,0)
    length, area = (1,1,0,0), (2,0,0,0)
    variation = plus(source,field,length,area)
    root = plus(variation,(0,0,-1,0))
    check(root == plus(source,length,scale(F(1,2),area)), "D43 square root variation")
    budget, modulus = (0,1,2,0), (0,0,1,F(1,2))
    check(variation == plus(budget,modulus,modulus), "D43 mass variation")
    for s in (F(1,3), F(3,8), F(1,2), F(7,8)):
        norm = plus(modulus, (-s,0,0,s))
        check(plus(root,(-s,0,0,0)) == plus(budget,norm,(0,0,0,F(1,2)-s)),
              "D43 weighted root variation")
        check(plus(variation,(-2*s,0,0,0)) == plus(budget,norm,norm,(0,0,0,-2*s)),
              "D43 weighted mass variation")
    print("PASS  D43 signed trace, exterior identities, stress and powers")

def face_comparison_checks():
    from math import cos, sin, pi
    from cmath import exp as cexp

    # The absolute time Jacobian is the same on both halves. Check signed
    # first moments against two atomic unit masses with different means.
    for weights in (((F(1), F(4,3)),), ((F(2,5), F(5,4)), (F(3,5), F(7,4)))):
        d, S = F(1,64), F(1,256)
        for sign in (-1,1):
            tau = [sign*d*b-S for _,b in weights]
            check(all(d/2 <= sign*s <= 3*d for s in tau), "D44 time coverage")
            moment = sum(w*(s-sign*d*b) for (w,b),s in zip(weights,tau))
            check(moment == -S, "D44 common time correction")
        for mode in (0,1,-1,2,-2,256):
            def symbol(sign):
                return sum(float(w)*cexp(1j*float(sign*d*b*mode)) for w,b in weights)
            check(isclose(abs(symbol(1)),abs(symbol(-1))), "D44 flat norm at either sign")
            check(abs(1-abs(symbol(1))) <= 2*float(d*mode)**2, "D44 quadratic loss of modulus")
    for eta in (F(1,32), F(1,128), F(1,1024)):
        delta_t, delta_p = eta/4, eta**F(1,2)
        check((delta_t/eta)*eta**2 == eta*delta_t and eta < delta_p,
              "D44 two integrations and spatial tilt")

    # The means below are trigonometric polynomials integrated on the
    # 64th roots of unity. No product has a harmonic as high as 64.
    def close(x,y):
        return isclose(x,y,rel_tol=1e-11,abs_tol=1e-11)
    for u,v in ((1,4), (0.2,0.73), (0.91,2.82)):
        J = [0.,0.,0.]
        for k in range(64):
            t = k*pi/32
            c,s,z,b = cos(t),sin(t),cos(2*t),sin(2*t)
            h, hp, H, Hp = -c-(z+b)/4, s+(b-z)/2, c+z+b, -s+2*(z-b)
            PH, PHp = u*c+v*(z+b), -u*s+2*v*(z-b)
            PPH = u*u*c+v*v*(z+b)
            J[0] += PPH*hp*Hp/64
            J[1] += H*PH**2/64
            J[2] += h*(PH*PHp-PPH*Hp)/64
        exact = (v*v/4-5*u*u/8, (u*u+2*u*v)/4, (u-v)*(u+v/2)/2)
        check(all(close(x,y) for x,y in zip(J,exact)), "D44 tilted periodic means")

    # In null variables use self-adjointness on each linear carrier.
    # Include both null squares and the center density in the stress.
    for eps in (F(1,5),F(1,13)):
        e = float(eps)
        lam = 4.2
        n1, n2 = cos(lam/10), cos(lam/5)
        u,v = (lam/2)**2*n1, lam**2*n2
        K0 = e*lam**3/8
        flat = graph = stress = gap = 0.
        for k in range(64):
            t = k*pi/32
            s,c = sin(t),cos(t)
            A,B = s,e*(s+c)
            H,G = lam*c,e*lam*(c-s)
            Hp,Gp = -lam**2*A,-lam**2*B
            check(close(-(A-B)**2+(A+B)**2,4*A*B), "D44 null contraction")
            # The spatial test annihilates the mean of a quadratic product.
            pAG = v*(A*G+e*lam/2)
            pHB = v*(H*B-e*lam/2)
            pAB = v*(A*B-e/2)
            lower = 2*u*u*(-H*B*B*Hp+G*A*A*Gp)
            raw = lower+4*u*u*(H*A*G*H-G*B*H*G)
            corrected = lower+4*u*n1*(H*H*pAG-G*G*pHB)
            flat += raw/64
            graph += corrected/64
            stress += (corrected+u*u*(A+B)*(B*H*Hp-A*G*Gp))/64
            gap += 16*(u*u*A*B-u*n1*pAB)*(H*H+G*G)/64
        a = 1+2*e*e
        check(close(flat,-4*K0*u*u*(a-2*e)), "D44 time average residual")
        check(close(graph,4*K0*u*(a*v*n1+2*e*u)), "D44 quotient residual")
        # The two center contributions sum to -(a+4*e)*K0*u**2.
        check(close(stress,K0*u*u*(a*(16*n2-1)+4*e)), "D44 stress weight")
        check(close(gap,2*e*lam**2*a*u*(u+v*n1)), "D44 graph and flat norms")
    print("PASS  D44 first moments, both signs, tilted and horizontal norm tests")

def face_propagation_checks():
    from math import cos, sin, pi, sqrt
    from cmath import exp as cexp

    # A mass difference, the change of the square root and its variation.
    for x in range(0, 9):
        for y in range(0, 9):
            check((x-y)**2 <= abs(x*x-y*y), "D45 zero and positive traces")
    for n in (1, 5, 33):
        values = [F(i % 2, 2*n) for i in range(2*n+1)]
        variation = sum(abs(x-y) for x,y in zip(values, values[1:]))
        check(variation == 1 and isclose(sum(abs(sqrt(x)-sqrt(y))
              for x,y in zip(values, values[1:])),sqrt(2*n)), "D45 root variation")
    for pieces in (1, 2, 11):
        for K in (2, 3, 8):
            check(sum(K**i for i in range(1,pieces+1)) <= 2*K**pieces,
                  "D45 accumulated restart bound")
    for sig in (F(1,3), F(1,2), F(7,8)):
        loss = F(1,16)
        rates = (1-sig-loss, sig-loss, F(4,3)+sig-loss, 2-sig-loss)
        check(min(rates) >= F(1,16), "D45 weighted tails")
        for k in range(-16,17):
            exponent = min(0,k)-sig*k+abs(k)*loss
            check(exponent == -abs(k)*rates[0 if k<=0 else 1],
                  "D45 translation weights")
        for v in (0., .01, 1., 6., 2.**24):
            b = ((1+v)**(1+float(sig))-1)/v if v else 1+float(sig)
            p = (.15,.7,.15)
            for j in (1,6,17):
                scales = [2.**(j+k) for k in range(3)]
                m = [a**(-float(sig))*z*sqrt(b/sum(x*x for x in p))
                     for z,a in zip(p,scales)]
                norm = sum(z*z*a**(2*float(sig)) for z,a in zip(m,scales))
                check(isclose(1+v*norm,(1+v)**(1+float(sig))),
                      "D45 Bessel norm")
    for x,y in ((0,0),(3,-4),(1,1)):
        for g,f in ((2+3j,4-1j),(0,1),(1,0)):
            v = x*x+y*y
            flat = (v*f,x*g,y*g,x*g,x*x*f,x*y*f,y*g,x*y*f,y*y*f)
            check(isclose(sum(abs(z)**2 for z in flat),
                          2*v*(abs(g)**2+v*abs(f)**2)), "D45 frozen Hessian")

    # Integrate the three modes independently of the boundary calculation.
    # A quintic transition suffices for this test since its first two
    # derivatives vanish at each end. Use its interior third derivative.
    steps = 4096
    for rho in (0.,1.,7.5,24.):
        modes = (0., rho, -rho)
        totals = [0j]*3
        for i in range(steps+1):
            u = i/steps
            s = (1+u)/8
            c1 = 8*30*u*u*(1-u)**2
            c2 = 8**2*60*u*(1-u)*(1-2*u)
            c3 = 8**3*60*(1-6*u+6*u*u)
            R = (1-cos(s*rho))/rho**2 if rho else s*s/2
            R1 = sin(s*rho)/rho if rho else s
            kernel = c3*R+3*c2*R1+c1*(3*cos(s*rho)+rho**2*R)
            weight = 1 if i in (0,steps) else 2+2*(i%2)
            for k,mode in enumerate(modes):
                totals[k] += weight*cexp(1j*mode*s)*kernel
        check(max(abs(z/(24*steps)-1) for z in totals)<2e-10,
              "D45 signed modes and stationary mode")

    # Periodic coefficients of half the squared norm before the Sobolev
    # multiplier on the single velocity harmonic.
    means = [0.]*6
    for i in range(64):
        x = pi*i/32
        c,s,C,S = cos(x),sin(x),cos(2*x),sin(2*x)
        for k,(df,H,g,dg) in enumerate(((-2*S,-4*C,c,-s),(-s,-c,S,2*C))):
            means[2*k] += 2*g*(g*H-df*dg)/64
            means[2*k+1] += 2*g*(g*dg-df*H)/64
        means[4] += c*((c*c+s*s)*c+2*c*s*s)/64
        # At the second harmonic P_1 has symbol 1, at the first it vanishes.
        means[5] += (C+S)*(s+(S-C)/2)*(-s+2*(C-S))/64
    check(all(isclose(a,b,abs_tol=1e-11) for a,b in
              zip(means,(-3,0,0,-.5,.75,.25))), "D45 exact graph coefficients")
    print("PASS  D45 weighted propagation, three modes, Bessel identity and slope tests")

def codazzi_grid_checks():
    from math import cos, sqrt
    # In the order (negative trace, 01 curl, 02 curl), the symbol
    # J^i xi_i has a transverse kernel as well as the two wave modes.
    def symbol(x,y,v):
        t,u,w = v
        return (-x*u-y*w, -x*t, -y*t)
    for x,y,rho in ((3,4,5),(0,-1,1),(-5,12,13)):
        for eigen,vector in ((0,(0,-y,x)),(rho,(rho,-x,-y)),(-rho,(rho,x,y))):
            check(symbol(x,y,vector)==tuple(eigen*z for z in vector), "D46 three rows")
    check(cos(4/8)/16 > .05, "D46 enlarged annulus inverse")
    # A tilted frame, including its time column.  The difference of
    # the conservative fluxes must be a spatial derivative only.
    frame = ((1,F(1,8),0),(F(-1,9),1,F(1,7)),(F(1,5),0,1))
    def flux(row,v):
        t,x,y = row
        return tuple(t*a+b for a,b in zip(v,symbol(x,y,v)))
    def sub(v,w):
        return tuple(a-b for a,b in zip(v,w))
    U,Z = (1,3,-2),(2,-1,5)
    for i,row in enumerate(frame):
        projected = flux(row,Z) if not i else (2*i,-i,i*i)
        remainder = sub(projected,flux(row,U))
        error = sub(flux(row,sub(Z,U)), remainder)
        check(error == sub(flux(row,Z),projected) and (i or error==(0,0,0)),
              "D46 frozen flux identity")
    check(F(1,3)-F(2,3)/4 == F(1,6), "D46 first grid gain")
    check(1-F(1,4)-F(1,3) == F(5,12) and F(1,3)-F(1,3)/2 == F(1,6),
          "D46 coarse replication and fine cover")
    # Closed windows, including exact hits at the midpoint and faces.
    for lo,hi in ((0,0),(0,1),(1,7),(2,14)):
        k = [n for n in range(-4,12) if 2*n<=hi and lo<=2*n+2]
        check(len(k) <= 2+F(hi-lo,2), "D46 closed cell count")
        for s in range(lo,hi+1):
            check(sum(2*n-4<=s<=2*n+6 for n in k)<=6, "D46 enlarged windows")
    def norm2(v):
        return sum((sqrt(i+1)-sqrt(i))*x*x
                   for i,x in enumerate(sorted(v,reverse=True)))/2
    v = [0.,2.,1.,2.,3.]
    for n in (1,2,5,16):
        check(isclose(norm2(v*n),sqrt(n)*norm2(v)), "D46 repeated coarse cells")
    for n in (1,2,5,9):
        R = 256
        D = R**(2*(n-1))
        d = [D//R**(n-1-i) for i in range(n)]
        check(d[0]**2 == D and d[-1]==D, "D46 range of coherent windows")
        levels = [t**(-.25)/sqrt(n) for t in d]
        check(all(x/2>y for x,y in zip(levels,levels[1:])), "D46 disjoint levels")
        for u in (1.,1.5,2.):
            total = sum(x**u*t**(u/4) for t,x in zip(d,levels))
            check(isclose(total**(1/u),n**(1/u-.5)), "D46 Lorentz power")
    # D is bounded by a constant times lambda^(2/3) and beta/a <= D^(-1/8).
    for m,loss in ((3,0),(2,1)):
        for sig in (F(1,3),F(3,8),F(7,8)):
            a = -F(3,2)*sig-loss
            beta = a-F(1,8)
            check(1+(m-1)*beta <= 0, "D46 series lifetime")
            check(1+m*beta <= a-F(1,4), "D46 smallest coherent amplitude")
            check(3+2*m*beta <= 2*a+F(1,2), "D46 error in integrated mass")
    print("PASS  D46 conservative flux, grid powers, sector levels and scaled errors")

def initial_slope_checks():
    from math import ceil, sqrt
    # The final piece can be full, arbitrarily short, or the only one.
    # Use lambda=2^(3j) and h=2^(-3k), so all thirds are exact.
    delta = F(1,4)
    for j in range(1,16):
        v = 2**j
        r,cap = F(1,v**3),delta/v
        for k in range(16):
            u = F(1,2**k)
            h = u**3
            for mass in (0,cap/128,cap,3*cap,u**2):
                total = h+mass
                n = ceil(total/cap)
                last = total-(n-1)*cap
                check(0<last<=cap and n<=1+total/cap, "D47 closed partition")
                check(min(h/r,n)/v <= (u+total)/delta, "D47 weighted count")
            for exponent in (F(0),F(1,4),F(1,3),F(1,2),F(1)):
                for d in (0,max(0,exponent-F(1,3))/4):
                    # Use the two bounds M h^kappa and N M r^kappa.
                    n = ceil((h+u*u)/cap)
                    ratio = min(1,n*float(r/h)**float(exponent))*float(h/r)**float(4*d)
                    check(ratio<=1+2/delta, "D47 growth of observation measure")
    for k in range(14):
        h = 2.**(-3*k)
        for a in (0.,2**-12,.125,1.):
            # Positive root of m = a^2 h^(2/3) + a^2 h^(1/2) sqrt(m).
            x,y = a*a*h**(2/3),a*a*sqrt(h)
            root = (y+sqrt(y*y+4*x))/2
            check(isclose(root*root,x+y*root) and root*root<=3*x,
                  "D47 absorption of time mass")
    check(F(3,4)+F(1,8)==F(7,8) and F(1,6)-F(1,8)==F(1,24),
          "D47 absolute sums and continuation")
    # Test (31.19) on rectangular plateaux by integrating their actual
    # distribution functions between consecutive height levels.
    for k in (2,3,5,8,12,16):
        lam = 2**(6*k)
        M = 2**(2*k+2)
        lengths = [16**i for i in range(k)]  # cell units
        counts = [M//k+int(i<M%k) for i in range(k)]
        check(sum(counts)==M and 4*lengths[-1]*M==lam, "D47 level groups")
        for p in (1,2,3,4):
            measure,integral = 0.,0.
            for i,(length,count) in enumerate(zip(lengths,counts)):
                measure += count*length/lam
                lower = 2.**(-i-1) if i+1<k else 0.
                integral += (2.**(-i*p)-lower**p)*measure**(p/4)/p
            target = (M/lam)**(p/4)*k**(1-p/4)
            check(target/10<=integral<=2*target, "D47 global Lorentz count")
            if p==4:
                check(isclose(4*integral,M/lam), "D47 ordinary fourth powers")
        for i in range(1,k+1):
            check(16**i/(16**k*sqrt(k)) <= 1/sqrt(k),
                  "D47 variation of each separated slope block")
    print("PASS  D47 last interval, time mass, observation growth, levels and continuation")

def smooth_graph_checks():
    from itertools import product

    indices = range(3)

    def matmul(a,b):
        return [[sum(a[i][k]*b[k][j] for k in indices)
                 for j in indices] for i in indices]

    # (32.3) and (32.28), with both off-diagonal signs and nonzero shifts.
    eye = [[int(i==j) for j in indices] for i in indices]
    vals = (F(-1,16), F(0), F(1,16))
    cases = 0
    for tilt,v,x,y in product((F(-3,4), F(0), F(3,4)), vals, vals, vals):
        ell, q = (tilt,0,0), (v,x,y)
        g = [[(-1 if i==0 else 1)*eye[i][j]+ell[i]*q[j]+q[i]*ell[j]+q[i]*q[j]
              for j in indices] for i in indices]
        d = 1+tilt**2
        det = 1-2*tilt*v-v*v+d*(x*x+y*y)
        H = [[eye[i][j]-d*q[i]*q[j]/det for j in indices] for i in indices]
        H[0][0] = -(1+x*x+y*y)/det
        for i in (1,2):
            H[0][i] = H[i][0] = (tilt+v)*q[i]/det
        check(matmul(g,H)==eye, "D48 normalized inverse")
        S = [[H[i][j] if i*j else (-H[0][0] if i==j else 0)
              for j in indices] for i in indices]
        check(S[0][0]>0 and S[1][1]>0 and S[1][1]*S[2][2]>S[1][2]**2,
              "D48 positive coordinate energy")
        for i in (1,2):
            a = [[-(1+(j==0))*H[i][j]/H[0][0] for j in indices],
                 [int(i==1),0,0],[int(i==2),0,0]]
            check(matmul(S,a)==[[2*H[0][i],H[i][1],H[i][2]],
                                [H[1][i],0,0],[H[2][i],0,0]],
                  "D48 symmetric flux")
            cases += 1

    # (32.12) versus (32.15) and the cubic term of (32.27).
    mid = F(1,2)
    check(mid-mid**3==F(3,8) and mid-mid**5==F(15,32), "D48 transition multipliers")
    check(3*F(3,4)>2 and 2*(-1)-(-1)==-1, "D48 third harmonic")
    # The sum at one input frequency is geometric from the first 4R_k >= |xi|.
    for R,rho in product((1,7,32), (0,F(1,3),1,F(4,3),3)):
        n = int(rho)+2
        for xi in (0,1,R,4*R,4*R+1,11*R,16*R,256*R+1):
            Rk = R
            while 4*Rk<xi:
                Rk *= 2
            weight = (1+xi*xi)**0.5
            d = 2*(n-rho)
            series = sum((Rk*2**k)**(-d) for k in range(24))
            check(0.95 <= series*max(R,weight)**d <= 5**d/(1-2**(-d)),
                  "D48 Fourier tail majorant")
            if rho:
                check(0<2**(-rho)<1, "D48 positive-order summation")
    check(F(7,8)+F(1,6)-1==F(1,24), "D48 coefficient summability")
    # Exponents for the copies, including the horizontal case where the tilt
    # in the Taylor expansion is generated by the datum itself.
    for num,amp,kappa in ((0,F(-1,3),0),(F(1,2),F(-7,12),F(-1,3))):
        check(num+2*amp+F(2,3)==0, "D48 initial slope")
        check(kappa+amp+1>1+2*amp and amp<kappa, "D48 growth versus B squared")
        for m in range(1,17):
            check(-2*amp-2*m<0, "D48 relative order zero error")
            check(sum(F(i-1,4**i) for i in range(2,m+1))<F(1,9),
                  "D48 sign for each unweighted derivative sum")
    check(F(1,4)**2/(1-F(1,4))**2==F(1,9), "D48 infinite sign bound")
    print(f"PASS  D48 {cases} flux matrices, transition, tail, orders and tilt tests")

def higher_energy_checks():
    from itertools import product

    # (33.5). Solve for the fourth jet from the twice differentiated
    # equation. The fourth spatial jets and those with one time slot are zero.
    idx = range(3)
    sign = (-1,1,1)
    jets = 0
    for x,y,z,u,v in product(range(-1,2),repeat=5):
        h = ((x+y,u,v),(u,x,z),(v,z,y))
        def multiply(a,b):
            return [[sum(sign[k]*a[i][k]*b[k][j] for k in idx)
                     for j in idx] for i in idx]
        K = multiply(h,h)
        cube = multiply(K,h)
        trace = sum(sign[i]*K[i][i] for i in idx)

        def fourth(i,j,k,l):
            a,b,c,d = sorted((i,j,k,l))
            if b!=0:
                return 0
            return fourth(1,1,c,d)+fourth(2,2,c,d)-2*cube[c][d]

        def jet(i,j,k,l):
            return fourth(i,j,k,l)-K[i][j]*h[k][l]-K[i][k]*h[j][l]-K[i][l]*h[j][k]
        for a,b in product(idx,repeat=2):
            check(sum(sign[i]*jet(i,a,i,b) for i in idx)==-trace*h[a][b],
                  "D49 graph trace from coordinate derivatives")
            for i,j in product(idx,repeat=2):
                curl = -h[a][j]*K[i][b]+h[a][i]*K[j][b]-h[b][j]*K[i][a]+h[b][i]*K[j][a]
                check(jet(i,a,j,b)-jet(j,a,i,b)==curl, "D49 graph curl")
        jets += 1

    # Through total order 17, test the two extreme orders in each
    # factor and the sum of the interpolation exponents without rounding.
    for total in range(2,18):
        for count in range(2,total+1):
            for d in (F(0),F(1,3*(count-1)),F(1,count-1) if count>=3 else F(1,3)):
                top = total-(count-1)*d
                check(d<1 and total-count+1<top and total-count*d==top-d,
                      "D49 geometric tails and product exponents")
                if count>=3 and d==F(1,count-1):
                    check(top==total-1 and (count-1)*d*2==2, "D49 cubic M weight")
                if d==F(1,3*(count-1)):
                    check(top==total-F(1,3), "D49 recovery M weight")

    # (33.27). Contract the curvature at unit mixed jet, replacing each
    # ordered slot. A linear wave jet with a 2 slot or even time count vanishes.
    h = ((0,1,0),(1,0,0),(0,0,0))
    rows = []
    for s in range(1,16):
        terms = [0]*(s+1)
        for mu,k in product(idx,repeat=2):
            slots = (1,)*(s-1)+(mu,0)
            for i,j in enumerate(slots):
                new = slots[:i]+(k,)+slots[i+1:]
                linear = int(2 not in new and new.count(0)%2==1)
                curvature = sign[k]*(h[k][mu]*h[j][1]-h[k][1]*h[j][mu])
                terms[i] -= sign[mu]*curvature*linear
        check(terms==[1]*(s+1), "D49 derivative slots in the mixed jet")
        rows.append(sum(terms))
        coeff = sum(c*3**i for i,c in enumerate(reversed(rows)))
        check(4*coeff==5*3**s-2*s-5, "D49 differentiated trace at the center")
        if s==2:
            check(coeff==9 and coeff-terms[0]==8, "D49 missing derivative slot")
        check(sum(comb(s,i) for i in range(1,s+1))==2**s-1,
              "D49 differentiated time row")
        m = s+1
        amp = F(-1,3)
        check(3*amp+m==(2*amp+1)+(amp+m-1), "D49 source powers")
        check(2*amp+m-1==amp+(m-F(1,3))-1, "D49 row powers")
    print(f"PASS  D49 {jets} fourth jets, product exponents and {len(rows)} ordered curvature traces")

def scalar_wave_checks():
    from math import sin, cos, exp
    from itertools import product

    # (34.9)-(34.10). Null slopes at two different points.
    # The partial frame Ehat=I-sigma^2 L' du/2 is a null shear.
    # Then pi E_q=I+(sigma*rho-sigma^2/2) L' du.
    du, ray = (-1,1,0), (1,1,0)
    signs = (-1,1,1)
    idx = range(3)
    for rho,sigma in product((F(-2,5),F(0),F(1,7),F(3,8)),repeat=2):
        H = [[signs[i]*(i==j)-rho**2*ray[i]*ray[j] for j in idx] for i in idx]
        C = [[int(i==j)+(sigma*rho-sigma**2/2)*ray[i]*du[j]
              for j in idx] for i in idx]
        eta = [(sigma-rho)*v for v in ray]
        check(sum(s*v*v for s,v in zip(signs,eta))==0, "D50 null normal projection")
        def projected(i,j):
            return sum(C[i][a]*H[a][b]*C[j][b] for a,b in product(idx,repeat=2))
        for i,j in product(idx,repeat=2):
            check(projected(i,j)==signs[i]*(i==j)-eta[i]*eta[j], "D50 normal dyad")
        check(projected(0,1)+projected(1,0)==-2*(rho-sigma)**2, "D50 null cross term")

    for kappa in (F(1),F(6,5),F(4,3),F(3,2),F(2)):
        invb = F(3,2)-1/kappa
        check(F(1,2)<=invb<=1, "D50 spatial Young range")
        for d in (0,1):
            chord = -2-d+2*invb+1
            test = 2-d-2/kappa-1+1
            pulse = -3+d+2/kappa+1
            check(chord==test==-pulse, "D50 density, time change and pulse")
    check(F(1,3)+(F(1,3)-1)/4==F(1,6), "D50 commutator sum")

    # Compact polynomial profile on [5/4,7/4]. Integrate the causal
    # sine and cosine against alpha*k+beta*k' on a uniform mesh.
    def test_time(tau,N):
        ds = 2/N
        rows = []
        for j in range(N+1):
            s = j*ds
            y = 2*(s-1.25)
            u = max(0,y*(1-y))
            k = 26*comb(12,6)*u**6
            kp = 26*comb(12,6)*12*(1-2*y)*u**5
            rows.append((s,cos(tau*s),sin(tau*s),k,kp))
        c = ds*sum(k*x for s,x,y,k,kp in rows)
        b = ds*sum(k*y for s,x,y,k,kp in rows)
        den = c*c+b*b
        check(den>0.25, "D50 profile width")
        alpha,beta = c/den,b/(tau*den)
        for sign in (-1,1):
            moment = ds*sum((alpha*k+beta*kp)*(x+sign*1j*y) for s,x,y,k,kp in rows)
            check(abs(moment-1)<1.e-9, "D50 two temporal moments")
        X,Y = 0.,0.
        kernel = []
        for s,x,y,k,kp in rows:
            weight = ds*(alpha*k+beta*kp)
            H = (y*(1-X)+x*Y)/tau
            Hp = x*(1-X)-y*Y-weight/2
            X += weight*x
            Y += weight*y
            kernel.append((s,k,kp,H,Hp))
        check(kernel[0][3:]==(0,1) and abs(H)+abs(Hp)<1.e-9, "D50 one-sided traces")
        values = []
        for side in (-1,1):
            for r in (0.125,0.5):
                # U(t)=exp(t), h(t)=sin(3t)+1, g=(1+tau^2/r^2)*U-h'.
                total = 0.
                for j,(s,k,kp,H,Hp) in enumerate(kernel):
                    t = side*r*s
                    U,h = exp(t),sin(3*t)+1
                    g = (1+(tau/r)**2)*U-3*cos(3*t)
                    term = (alpha*k+beta*kp)*U+r*r*H*g-side*r*Hp*h
                    total += (0.5 if j in (0,N) else 1)*term
                values.append(ds*total)
        return values

    cases = 0
    for tau in (0.25,1.,2.25,5.):
        coarse,fine = test_time(tau,1024),test_time(tau,2048)
        for a,b in zip(coarse,fine):
            check(abs(b-1)<5.e-6 and abs((4*b-a)/3-1)<2.e-9, "D50 directed identity")
            cases += 1

    # Closed cells for the suprema. Endpoints can be counted twice.
    for origin in range(4):
        cells = [origin+4*j for j in range(-10,11)]
        for t in range(-8,9):
            check(sum(x<=t<=x+4 for x in cells)<=2, "D50 repeated atom")
            check(sum(x-8<=t<=x+12 for x in cells)<=6, "D50 enlarged cell overlap")
            check(sum(x<=t+4 and t<=x+4 for x in cells)<=3, "D50 closed window")
    print(f"PASS  D50 null dyads, source powers, {cases} directed time tests and closed cells")

def separate_observation_checks():
    from itertools import permutations, product
    from math import sqrt, pi
    from cmath import exp

    # (35.6)-(35.7). The sign uses H^(0i)=beta^i/n^2.
    for n,area,beta in product((F(2,3),F(5,4)), (F(1),F(7,5)), (F(-2,7),F(0),F(1,3))):
        rho = n*area
        H = ((-1/n**2,beta/n**2),(beta/n**2,1-beta**2/n**2))
        def time_flux(grad):
            return rho*sum(a*b for a,b in zip(H[0],grad))
        def momentum(grad):
            return area*(grad[0]-beta*grad[1])/n
        dz = (3*beta,3)
        dy = (2*n/area-5*beta,-5)
        check(momentum(dz)==0 and momentum(dy)==2, "D51 prescribed momentum")
        check(7*time_flux(dz)-4*time_flux(dy)==8, "D51 signed pairing")

    # (35.12), (35.21)-(35.22). The choice of fractions tests partial cells.
    masses = (1,4,2,9)
    sizes = (2,1,5,3)
    scores = []
    for order in permutations(range(4)):
        p = 0
        d = [0.]*4
        for i in order:
            d[i] = sqrt(p+masses[i])-sqrt(p)
            p += masses[i]
        check(isclose(sum(d),sqrt(sum(masses))), "D51 total test mass")
        for parts in product((0.,.25,.5,1.),repeat=4):
            check(sum(x*y for x,y in zip(parts,d)) <=
                  sqrt(sum(x*y for x,y in zip(parts,masses)))+1.e-12,
                  "D51 distribution domination")
        scores.append(sum(x*y*y for x,y in zip(d,sizes)))
    levels = sum((2*j-1)*sqrt(sum(m for m,a in zip(masses,sizes) if a>=j))
                 for j in range(1,max(sizes)+1))
    check(isclose(max(scores),levels), "D51 Lorentz maximum and rank formula")

    # (35.23)-(35.24). Integrate the truncated Gaussian on a symmetric mesh.
    from math import exp as real_exp
    for tau in (-8.,-2.,-.25,0.,.5,3.,12.):
        step = 1/256
        total = 0j
        for j in range(-7*256+1,7*256):
            x = j*step
            cutoff = 1.
            if abs(x)>6:
                a = real_exp(-1/(7-abs(x)))
                cutoff = a/(a+real_exp(-1/(abs(x)-6)))
            total += step*exp(-(1+tau*1j)*x*x)*cutoff**2
        check(abs(total-sqrt(pi)/(1+tau*1j)**.5)<1.e-11 and
              total.real>.7*abs(total), "D51 angular kernel")
    for n in range(1,40):
        for i in range(n):
            check(sum((1+n*abs(i-j))**(-.5) for j in range(n))<=5,
                  "D51 sparse row sum")

    # (35.25)-(35.26). Nonnegative principal vector and full-cell comparison.
    for grid in ((0,1,2,3),(-8,1,2,11),(0,14,31,57)):
        w = [sqrt(j+1)-sqrt(j) for j in range(4)]
        mat = [[sqrt(w[i]*w[j]/(1+abs(grid[i]-grid[j]))) for j in range(4)]
               for i in range(4)]
        def multiply(c):
            return [sum(a*x for a,x in zip(row,c)) for row in mat]
        c = [0.5]*4
        for _ in range(100):
            v = multiply(c)
            norm = sqrt(sum(x*x for x in v))
            c = [x/norm for x in v]
        check(max(abs(x-norm*y) for x,y in zip(multiply(c),c))<1.e-10,
              "D51 block eigenvector")
        for shift in (-.5,0,.5):
            values = [sum(sqrt(w[j])*c[j]/sqrt(1+abs(i+shift-grid[j]))
                          for j in range(4))/sqrt(norm) for i in grid]
            weighted = sum(a*x*x for a,x in zip(w,values))
            check(weighted>=2*norm/3-1.e-10, "D51 integrated block lower bound")
            if not shift:
                check(isclose(weighted,norm), "D51 one weight per cell")

    packs = 0
    for kappa in (F(1),F(4,3),F(3,2),F(15,8),F(63,32),F(2)):
        gamma = 2/kappa-1
        if gamma:
            height = -2/(2-kappa)
            check(height*(1-kappa/2)==-1, "D51 small source")
            check(height*(1-kappa)+1==1/gamma, "D51 large source and truncation")
        check(F(1,2)-1/kappa == -gamma/2, "D51 sector norm")
        for scale,weight in ((3,2-2/kappa),(2,1-2/kappa)):
            check(scale-1-2/kappa==weight, "D51 scaled density")

        # Exact integer packing at the transitions in all three minima.
        for M,jump in product((4,5,7,8,15,18,32,65,256,1024),range(23)):
            for N in (max(M,M*16**jump-1), M*16**jump, M*16**jump+1):
                h = min(M//4,1+((N//M).bit_length()-1)//4)
                if gamma:
                    h = min(h,1//gamma)
                B = M//(4*h)
                check(h>=1 and B>=1 and M<=8*h*B<=2*M,
                      "D51 number of pulses")
                check(4*B*sum(16**j for j in range(h))<=N,
                      "D51 available duration")
                check(16**(h-1)*M<=N and (h-1)*gamma<=1,
                      "D51 cost per angular scale")
                # Squared Lorentz contribution divided by sqrt(B).
                value = sum(sqrt(B*16**j)*2.**(-2*j) for j in range(h))
                check(isclose(value,h*sqrt(B)), "D51 amplitude levels")
                packs += 1
    print(f"PASS  D51 current, 24 mass orderings, Gaussian ray, sparse grid and {packs} packings")

def canonical_checks():
    # (36.3)-(36.7), (36.15). Test the two rows with a skew spatial
    # derivative. Constant coefficients satisfy the harmonic identity.
    def dot(u, v):
        return sum(a*b for a,b in zip(u,v))
    def deriv(u):
        return [F(u[(k+1)%len(u)]-u[k-1],2) for k in range(len(u))]
    z, p, f = (4,1,0,-1,2), (0,3,1,5,2), (-1,0,2,1,3)
    y, w, g = (2,-1,3,1,0), (1,-4,0,8,3), (4,2,1,-3,0)
    for beta in (F(-2,5),F(0),F(1,3)):
        n, area = F(5,4), F(7,5)
        c, rho = n/area, n*area
        a00, a01, a11 = -1/c, beta/c, rho/area**2-beta**2/c
        def rows(h, pi, source):
            dx = deriv(h)
            dt = [c*v+beta*d for v,d in zip(pi,dx)]
            flux = [a01*v+a11*d for v,d in zip(dt,dx)]
            check([-a00*v-a01*d for v,d in zip(dt,dx)] == list(pi),
                  "D52 tilted momentum")
            check(flux == [rho*d/area**2+beta*v for d,v in zip(dx,pi)],
                  "D52 spatial flux")
            return dt, [v-b for v,b in zip(deriv(flux),source)]
        zt, pt = rows(z,p,f)
        yt, wt = rows(y,w,g)
        check(dot(zt,w)+dot(z,wt)-dot(pt,y)-dot(p,yt) == dot(f,y)-dot(z,g),
              "D52 density source sign")
        check(dot(z,w)-dot(p,y) == 2*dot(z,w)+a00*(dot(zt,y)+dot(z,yt)),
              "D52 current in terms of heights")

    # (36.9)-(36.10), (36.16). Use rational multipliers at a single mode.
    for r in (1,2,5,10):
        lam = F(r)**6
        for theta in (0,1,2,3,4,5,6):
            v, pi = F(3), F(-7)
            a, b = F(r)**theta, F(r)**(theta-6)
            hv, hp = -b*b*pi, a*a*v
            norm2 = (a*v)**2+(b*pi)**2
            check(v*hp-pi*hv == norm2 == (hv/b)**2+(hp/a)**2,
                  "D52 reciprocal test")
            for h in (1,F(1,2),F(1,5)):
                if h*lam >= 1:
                    check(1/a <= h/b, "D52 derivative of the trace cutoff")
        for l in (F(1,64),F(3,4),F(9)):
            mu = (l*lam)**2
            y1 = 1/(1+mu)
            check((1-y1)**2+mu*y1**2 == mu/(1+mu) and mu*y1 == 1-y1,
                  "D52 quadratic interpolation")

    # (36.20), (36.31)-(36.39). Work in base-two exponents with
    # lambda=2^j and h=2^(-l). Use the largest term for a finite sum.
    blocks = 0
    pairs = [(F(20,3),F(5)),(F(8),F(14,3)),(F(8),F(4)),(F(10),F(9,2))]
    for m,b in pairs:
        a, sigma = 4/m, F(1,2)-2/b
        check(0 <= sigma <= a/6 and a <= 1-2/b, "D52 mixed range")
        check(a/3-(1-a)/2+(1-a-2/b) == sigma-a/6, "D52 Bernstein cost")
        for l in range(21):
            for j in range(49):
                count = max(F(0), F(j-2*l,3))
                upper = min(j-l,count)
                M4 = min(F(2*j,3)-l, max(F(-j,3),-l,F(-2*l,3)))
                check(M4 == upper-F(j,3), "D52 observation count")
                cost = j*(sigma-a/6)+M4/m
                lower = j*(sigma-1/m)+min(j-l,0)/m
                bound = -l*(1/m-sigma)+min((j-l)*sigma,(j-l)*(sigma-a/6))
                check(lower <= cost <= bound and (j > 2*l or cost == lower),
                      "D52 two-sided block estimates")
                if j == l:
                    check(cost == -l*(1/m-sigma), "D52 sharp interval power")
                blocks += 1
    check(F(1,4)+F(3,4)-1 == F(1,4)-F(1,4) == 0, "D52 plane dilation")
    print(f"PASS  D52 shifted flux, trace duality, interpolation and {blocks} mixed blocks")

def retarded_checks():
    # (37.9)-(37.11). This is the density of the source norm raised
    # to m' on a unit interval, constant on each of eight subintervals.
    weights = [0,2,0,0,9,1,0,4]
    mass = [F(0)]
    for value in weights:
        mass.append(mass[-1]+F(value,sum(weights)))
    cdf = [(F(i,8)+m)/2 for i,m in enumerate(mass)]
    def cut(p):
        i = next(i for i in range(8) if p <= cdf[i+1])
        x = (p-cdf[i])/(cdf[i+1]-cdf[i])
        return (i+x)/8, mass[i]+x*(mass[i+1]-mass[i])
    levels = 6
    count = 2**levels
    nodes = [cut(F(i,count)) for i in range(count+1)]
    for n in range(levels+1):
        size = count >> n
        for i in range(0,count,size):
            x0,m0 = nodes[i]
            x1,m1 = nodes[i+size]
            check(x1>x0 and m1>=m0 and x1-x0+m1-m0==F(2,2**n),
                  "D53 cell controls length and source mass including gaps")

    # Partition every possible source interval at the finest depth.
    # At coarser depths the residual consists of at most two partial cells.
    covers = 0
    for left in range(count+1):
        for right in range(left,count+1):
            remain = set(range(left,right))
            for n in range(levels+1):
                size = count >> n
                used = 0
                for start in sorted({i//size*size for i in remain}):
                    cell = set(range(start,start+size))
                    if cell <= remain:
                        remain -= cell
                        used += 1
                check(used<=2 and len({i//size for i in remain})<=2,
                      "D53 maximal cells and boundary remnants")
            check(not remain, "D53 source interval coverage")
            covers += 1

    # (37.12), (37.18), (37.21)-(37.27). Exponents of 2 at length 2^(-l).
    branches = 0
    for m,b,alpha,v,rate in [(F(20,3),F(5),F(1,20),F(10,9),F(3,5)),
                             (F(8),F(14,3),F(3,56),F(14,13),F(5,8)),
                             (F(8),F(4),F(1,8),F(1),F(5,8))]:
        a, sigma, src = 4/m, F(1,2)-2/b, 1-1/m
        check(src-F(1,4)==rate and 1/v==src+alpha==1-sigma,
              "D53 generation and sharp state variation")
        check(1/m-sigma==alpha==F(5,2)-src-2*(1-1/b),
              "D53 pulse and scaled input")
        check(2*(1-1/b)-1-F(1,2)==sigma, "D53 impulse cost")
        for l in range(27):
            for k in range(58):
                fourth = min(F(2*k,3)-l, max(F(-k,3),F(-2*l,3)))
                local = k*(sigma-a/6)+a*fourth/4+l*alpha
                low = sigma*(k-l)
                high = max(-alpha*(k-l),-a*l/12+(sigma-a/6)*(k-l))
                check(local==(low if k<=l else high) and local<=0,
                      "D53 local weight at variation endpoint")
                branches += 1
    gains = [F(1,20), F(3,56)]
    check([t+F(1,12) for t in gains]==[F(2,15),F(23,168)]
          and [t+r for r in gains for t in gains]==[F(1,10),F(29,280),F(29,280),F(3,28)],
          "D53 exponents for the weighted fourth and both mixed norms")
    print(f"PASS  D53 {covers} interval covers, {branches} local weights, variation and forcing")

def normal_jacobi_checks():
    # (38.9)-(38.11). A tilted plane with ell=(0,3/5,0), then a null profile.
    # Retain the shift when computing pi_a both from a' and from the lapse.
    for r in (F(-1,3), F(0), F(2,5)):
        slope, a0 = F(3,5), F(4,5)
        rho = 1+slope*r
        g11 = 1+2*slope*r+r*r
        beta = -r*(slope+r)/g11
        c = rho/g11
        a, da = a0/rho, -a0*slope/rho**2
        pi_a = (-da-beta*da)/c
        check(pi_a == -da and c == 1+beta, "D54 null momentum and shift")
        for v,vt,vx in [(1,0,0),(2,-1,3),(-2,3,1)]:
            w,wt,wx = a*v,a*vt-da*v,a*vx+da*v
            pv = a*a*(vt-beta*vx)/c
            pw = (wt-beta*wx)/c
            check(pw==pv/a+v*pi_a and pv==a*pw-w*pi_a
                  and vt==wt/a+w*da/a**2==c*pv/a**2+beta*vx,
                  "D54 both vertical data maps")
    # (38.14)-(38.21). Reciprocals are ordered as time, space.
    pairs = [(F(3,20),F(1,5)), (F(1,8),F(3,14)), (F(1,8),F(1,4))]
    thresholds = [[F(1,3),F(29,84),F(3,8)],
                  [F(29,84),F(5,14),F(65,168)],
                  [F(3,8),F(65,168),F(5,12)]]
    ranges = []
    for i,(t,x) in enumerate(pairs):
        alpha = t+2*x-F(1,2)
        check(F(1,2)-2*x <= 2*t/3 and 4*t <= 1-2*x,
              "D54 free and forced admissibility")
        for k,(u,y) in enumerate(pairs):
            eta = x+y
            low = 5*eta/6
            slack = 1-t-u-eta/2
            check(low==thresholds[i][k] and slack>=0 and 1-eta+y==1-x,
                  "D54 potential table")
            if (i,k) in ((0,0),(0,2),(2,2)):
                ranges.append((low,eta))
            for sigma in [low,(low+eta)/2,eta,F(1,2)]:
                gain = eta/4 + min(sigma,eta) - eta
                check(eta/4-max(eta-sigma,0)==gain and eta/12+sigma-low>=gain
                      and low-sigma<=0, "D54 low and high form powers")
                check(alpha+u+2*y-F(1,2)+slack+2*gain==2*min(sigma,eta),
                      "D54 sharp potential gain")
            check(F(5,3)*eta-2*low==0, "D54 absolute model threshold")
    check(ranges[0][0]==F(1,3) and ranges[-1][1]==F(1,2)
          and all(a<=c<=b<=d for (a,b),(c,d) in zip(ranges,ranges[1:])),
          "D54 mixed pair coverage")
    # (38.29)-(38.33). Crossing signs and dilation in dimension two.
    for sign in (-1,1):
        a0 = F(4,5)
        potential = a0**2*(2*(1+sign)**2-2*(1-sign)**2)
        check(potential/2==4*sign*a0**2, "D54 height and momentum jets")
    check(-F(3,2)-F(1,2)+2==0 and F(1,3)+F(1,4)-F(1,2)==F(1,12)
          and F(1,3)-1+F(1,10)+F(3,5)==F(1,30), "D54 tests after dilation")
    print("PASS  D54 shifted Jacobi data, nine source pairs, signed jets and scaling")

def smooth_segment_checks():
    # (39.5)-(39.12). On a tilted plane, evaluate the current along
    # q=r(-1,omega,0) and compare its secants with the averaged derivative.
    # The original spatial slope is 3/4 and the chart stretches by 5/4.
    a0 = F(4,5)
    slopes = (F(-1,3),F(0),F(1,4),F(2,5))
    secants = 0
    for omega in (-1,1):
        kappa = F(3,5)*omega
        def current(r):
            scale = a0**2/(1+kappa*r)
            return (scale*r,scale*(F(15,16)+F(25,16)*omega*r))
        for x in slopes:
            for y in slopes:
                if x == y:
                    continue
                dx,dy = 1+kappa*x,1+kappa*y
                for j,t in enumerate((1,omega)):
                    quotient = (current(y)[j]-current(x)[j])/(y-x)
                    tangent = a0**2*t/dx**2
                    check(quotient==a0**2*t/(dx*dy) and
                          quotient-tangent==-(y-x)*kappa*tangent/dy,
                          "D55 signed current remainder and reversed steps")
                secants += 1

    # (39.8). Recover the divergence equation including a shift and forcing.
    for b00,b01,b02 in [(F(-1),0,0),(F(-3,2),F(1,5),F(-2,7))]:
        for f,div in ((0,2),(-1,4),(3,-7)):
            ztx,zty,zxx,zxy,zyy = 3,-4,5,2,-1
            spatial = F(4,3)*zxx+2*F(1,7)*zxy+F(6,5)*zyy
            ztt = ((f-div)-2*(b01*ztx+b02*zty)-spatial)/b00
            check(b00*ztt+2*b01*ztx+2*b02*zty+spatial+div==f,
                  "D55 time row in divergence form")

    # (39.18)-(39.25). Test actual dyadic weights with small and zero
    # slope, changing branches. h=2^(-3n), mu=2^(3j) give exact rationals.
    weights = 0
    for n in (0,1,4,9):
        for E in (F(0),F(1,32)):
            h = F(1,2**(3*n))
            fourth = [min(h*2**(2*j),F(1,2**j)+h+E**2/2**(2*n))
                      for j in range(19)]
            for j,v in enumerate(fourth):
                check(v<=3*F(1,2**n), "D55 common fourth weight")
                for k,w in enumerate(fourth):
                    if j==k:
                        continue
                    gap = abs(j-k)
                    # Raise the weighted factor and the decay to power four.
                    cost = F(2)**(4*(2*j-4*max(j,k)+k))*w/v
                    expected = F(2)**(-4*min(j,k)-(7 if j>k else 10)*gap)
                    check(cost<=expected<=F(2)**(-6*gap),
                          "D55 projected height transfer at either extreme")
                    weights += 1

    # (39.27)-(39.30). The same profile tests all three norms.
    check(F(1,2)-1+1+F(4,3)==F(11,6) and F(3,2)-1==F(1,2),
          "D55 slope scaling and persistence time")
    for t,x,weight,power in [(F(3,20),F(1,5),0,F(1,20)),
                             (F(1,8),F(3,14),0,F(3,56)),
                             (F(1,4),F(0),F(1,3),F(1,12))]:
        check(t+2*x+weight-F(1,2)==power, "D55 simultaneous lower powers")
    for n in range(1,6):
        lam = 2**(3*n)
        measure = F(2**n,lam)
        check(measure==F(1,2**(2*n)) and measure*lam**2/2**(4*n)==1,
              "D55 pulse union and fourth integral")
    print(f"PASS  D55 {secants} current secants, {weights} projected weights and three powers")

def projected_potential_checks():
    # (40.3)-(40.8). Pure powers at the pulse and the time subdivision.
    from math import log, log1p
    for theta in (F(0),F(1,4),F(2,3),F(1)):
        check((1-theta)/2+(1+theta)/2==1 and
              theta/4+(4-theta)/4==1 and
              F(1,4)-(4-theta)/4==-(3-theta)/4<=-F(1,2),
              "D56 time cells and both spatial endpoints")
        check(theta-F(1,2)==5*theta/6-F(1,2)+theta/6 and
              3*theta/4-F(1,2)==5*theta/6-F(1,2)-theta/12,
              "D56 band source in the two pulse regimes")

    # (40.9)-(40.15). Sample every third dyadic index to keep M^4 exact.
    bands = range(13)
    orders = (F(1,3),F(3,8),F(5,12))
    cases = 0
    for t in (0,2,6,11):
        h = F(1,2**(3*t))
        for mass in (F(0),F(1,2**(2*t+10))):
            weight = [min(h*2**(2*n),F(1,2**n)+h+mass) for n in bands]
            W = [2**(10*n)*weight[n] for n in bands]
            for n in bands:
                for m in bands:
                    gap = abs(n-m)
                    v = max(n,m)
                    if n>=m:
                        check(F(1,2**gap)<=weight[n]/weight[m]<=2**(2*gap)
                              and W[m]*2**(9*gap)<=W[n], "D56 weight ratios")
                    for sigma in orders:
                        # Eighth powers in the coefficient inequality.
                        q = 24*((sigma+F(1,6))*n-F(4,3)*v+(F(5,6)-sigma)*m)
                        rate = F(13,12)-sigma if n>=m else F(1,3)+sigma
                        target = -8*min(n,m)-24*rate*gap
                        check(q.denominator==target.denominator==1 and
                              F(2)**int(q)*(weight[m]/weight[n])**2<=F(2)**int(target)
                              and rate>=F(2,3), "D56 raising the two form indices")
                        check(sigma*(n-m)-F(3,4)*max(n-m,0)<=-F(gap,3),
                              "D56 summable form residual")
            for r in bands:
                for l in range(r+1):
                    for n in bands:
                        for m in range(n+1):
                            a,b,_,_ = sorted((r,l,n,m),reverse=True)
                            if a-b>1:
                                continue
                            x,y = (n,m) if n<r-1 else (l,min(r,m))
                            loss = max(0,r-n)+max(0,r-m)
                            check(W[x]*W[y]*2**(9*loss)<=2**12*W[r]*W[l],
                                  "D56 fourth norm choices with multiplicity")
                            cases += 1

    # (40.19)-(40.21). Factor the weights at each edge of the triangle.
    for sigma in orders:
        alpha,d = sigma-F(1,3),2*sigma-F(1,3)
        check((2*alpha>0 and F(1,6)-2*alpha>0)==(F(1,3)<sigma<F(5,12)),
              "D56 both geometric tails in the minimum index")
        for j,k in ((0,0),(1,1),(0,8),(8,0),(5,3),(3,5)):
            r,l = max(j,k),min(j,k)
            for delta in (-d,F(0),d):
                for t in (0,1,12):
                    first = -F(2,3)*t-2*alpha*r-F(r-l,3)+delta*(j-k)
                    second = -2*sigma*t-2*alpha*(l-t)-d*(r-l)+delta*(j-k)
                    check(first==second and d*(r-l)>=delta*(j-k),
                          "D56 weighted matrix and transpose")
        check(F(1,2)+F(1,6)+2*alpha==2*sigma,"D56 transition band power")
    check(2*F(1,2)+F(2,3)==2*F(5,6),"D56 absolute model scaling")

    # (40.24)-(40.42). Tilt signs, disk mass and dyadic height plateau.
    for iota in (-1,1):
        spatial,mixed = 1+iota,-1+iota
        check(2*spatial**2-2*mixed**2==8*iota,"D56 signed momentum jet")
    check(2*(F(1,8)+F(5,12)-F(1,2))+F(1,2)+F(1,4)==F(5,6),
          "D56 two forms and one free height")
    for m in range(48):
        ratio = 2**m
        check(log(2*ratio)<=log1p(ratio**2)<=2*log(2*ratio) and
              isclose(log(2*ratio),(m+1)*log(2)),
              "D56 disk integral and squared height on the plateau")
        check(sum(F(1,m+1) for k in range(m+1))==1 and
              sum(F(1,2**k) for k in range(m+1))<2,
              "D56 disjoint gradient energies and low height cost")
    for b in (0,1):
        check(F(5,6)-b-F(1,12)+F(1,4)==1-b,"D56 fourth height power")
    print(f"PASS  D56 {cases} projected products, endpoint weights, disk and plateau powers")

def ordinary_order_checks():
    # (41.10)-(41.13). At a flat jet, compare full and low Hessians
    # using Lorentzian signs. Each pair has zero contracted trace.
    signs = (-1,1,1)
    def hessian(x,y,z,v,w):
        return ((x+y,v,w),(v,x,z),(w,z,y))
    def pair(a,b):
        return sum(signs[i]*signs[j]*a[i][j]*b[i][j]
                   for i in range(3) for j in range(3))
    jets = [hessian(*data) for data in
            ((0,0,0,0,0),(1,0,0,-1,0),(1,0,0,1,0),(0,0,0,0,3),
             (2,-3,1,0,-1),(0,1,-2,3,1))]
    for low in jets:
        for high in jets:
            total = [[low[i][j]+high[i][j] for j in range(3)] for i in range(3)]
            potential = pair(total,total)
            box_h = -pair(high,high)
            check(potential+box_h==pair(low,low)+2*pair(low,high),
                  "D57 signed pairing discards the high square")
    for a in range(-3,4):
        for d in range(-3,4):
            total = hessian(0,0,0,0,a+d)
            check(pair(total,total)+2*d*d == -2*a*a-4*a*d,
                  "D57 signed mixed jet")
    check(pair(jets[1],jets[1])==0 and pair(jets[1],jets[2])==4,
          "D57 parallel and opposite null profiles")

    # (41.14)-(41.26). Frequency powers in the residual and the dual test.
    low,high,tail = F(1,2),-F(1,3),-F(1,2)
    check((low+low-1,high+low-F(1,6),tail+F(2,3)-F(1,6),
           tail+high+F(5,6),2*high+F(2,3)) == (0,)*5,
          "D57 residuals and normalized commutator")
    check(F(1,4)-F(3,4)==-F(1,2) and F(1,2)+F(1,3)==F(5,6),
          "D57 projected retarded gradient")
    for j in range(31):
        for k in range(31):
            check(-2*k+3*min(k,j)<=j, "D57 source before and after multiplication")

    # (41.28)-(41.39). Full trace maps and the split at an output frequency.
    for angle,c,shift in ((F(1),F(1),0),(F(4,5),F(5,7),F(2,9))):
        for at,ax,v,vt,vx in ((3,2,-1,4,-2),(1,-1,5,0,3),(0,0,2,1,1)):
            w,wx = angle*v,angle*vx+ax*v
            pi = (angle*(vt-shift*vx)+v*(at-shift*ax))/c
            check((c*pi+shift*wx)/angle-at*w/angle**2 == vt,
                  "D57 ordinary velocity and angle correction")
    for b in (0,1):
        delta = b-F(1,2)
        check(min(F(7,12)-delta,F(5,6)+delta)>=F(1,12),
              "D57 summable fourth norm tails at both energy orders")
    powers = [F(0),F(1,6),F(5,6),F(1),F(1,2)]
    a2 = [F((1+3*k)%7,1+k)**2 for k in range(40)]
    for i in range(40):
        bottom = sum(F(2)**(k-i)*a2[k] for k in range(i+1))
        top = sum(F(2)**(i-k)*a2[k] for k in range(i+1,len(a2)))
        check(bottom+top==sum(F(2)**(-abs(i-k))*v for k,v in enumerate(a2)),
              "D57 split low and high squared energies")
        for k in range(len(a2)):
            for b in powers:
                weighted = (2*b-1)*(i-k)-abs(i-k)
                check(weighted<=0 and (i==k or b in (0,1) or weighted<0),
                      "D57 shifted square kernel and one-sided endpoint tails")
    for b in powers:
        check(b-F(5,6)+F(1,2)-F(1,4)==b-F(1,2)-F(1,12),
              "D57 sharp one-band time power")
    for b in (F(5,6),F(11,12),F(1)):
        check(F(1,4)-(1-b)==F(1,12)-(F(5,6)-b)==b-F(3,4),
              "D57 height at the splitting scale")

    # (41.44)-(41.48). At time zero write f_t=sum p_l t^l,
    # E^0=sum e_l t^l. The spatial divergence is (f_t-E^0)'.
    p,e = (7,-2,3,5),(4,3,-1,2)
    for i in range(15):
        for sign in (-1,1):
            r = F(sign,2**(1+i))
            diff = sum(p[l]*r**l/(l+1) for l in range(4))
            avg = sum(e[l]*r**l/(l+1) for l in range(4))
            flux = sum((p[l]-e[l])*r**l/(l+1) for l in range(1,4))
            check(diff+e[0]-avg-flux==p[0], "D57 oriented current average")
        for k in range(15):
            rate = F(2,3) if i>k else F(5,6)
            direct = F(2,3)*i-F(4,3)*max(i,k)+F(1,2)*k
            check(direct==-F(1,6)*min(i,k)-rate*abs(i-k) and rate>F(1,2),
                  "D57 velocity product, both low returns")
    print(f"PASS  D57 {len(jets)**2} signed jet pairs, dual forcing, square kernels and velocity")

def trace_limit_checks():
    # (42.3)-(42.8). Include both velocity signs and the zero plane.
    circle = [(F(1),F(0)), (F(3,5),F(4,5)), (F(-5,13),F(12,13)),
              (F(21,29),F(-20,29)), (F(0),F(-1))]
    profiles = [(0,F(1)),(F(3,5),F(4,5)),(F(-5,13),F(12,13))]
    jets = 0
    for v,c in profiles:
        for p2,d in [(0,F(1)), (F(-3,4),F(5,4)), (F(5,12),F(13,12))]:
            p0 = d*v
            check(1+p2*p2-p0*p0 == (d*c)**2, "D58 normalized time")
        for R in (F(-1,11),F(0),F(1,7)):
            P = v-c*R
            Q = 1-P*P+R*R
            check(Q == (c+v*R)**2 and c+v*R>0, "D58 traveling graph")
            check(c*c*(1+R*R) == 1-P*P-2*P*R*c, "D58 traveling equation")
            for sign in (-1,1):
                root = (-P*R+sign*(c+v*R))/(1+R*R)
                other = (-P*R-sign*(c+v*R))/(1+R*R)
                U = P+root*R
                check(root*sign>0 and root**2+U**2==1, "D58 both speeds")
                # Differentiate the explicit root with R_tau=P_theta.
                def du(x,y):
                    dr = (-R*x-P*y+sign*(R*y-P*x)/(c+v*R)-2*root*R*y)/(1+R**2)
                    return x+root*y+R*dr
                for pt,px,rx in [(1,-3,4),(-4,1,0),(0,-2,-3)]:
                    residual = (1+R**2)*pt-2*P*R*px-(1-P*P)*rx
                    check((du(pt,px)+other*du(px,rx))*(1+R**2)*(1+U*R/root)
                          == residual, "D58 opposite transport")
                    jets += 1

        for C,S in circle:
            mass = mean = 0
            for sign in (1,-1):
                B, A = C+sign*S, c*(sign*C-S)
                G = v*(B*B-1)
                mean += sign*G
                mass += sign*(G+3*v*A*A/(4*c*c)-v*B*B/4)
                for X,Y in circle:
                    # First and second coefficients of the exact PDE residual.
                    p,r,px,rx = A*Y,B*X,A*X,-B*Y
                    check(-c*c*B*Y-c*c*rx==0, "D58 linear wave")
                    check(2*v*A*B-2*v*r*px+2*v*p*rx==0,
                          "D58 signed quadratic residual")
            check(mass==0 and mean==4*v*C*S, "D58 momentum and ordinary mean")
    for s in (F(7,3), F(19,8), F(29,12), F(3), F(23,4)):
        a = 1-s
        check(1+3*a < 2*a and 1+a < 0, "D58 long time residual")
        for b in (2-s-1,2-s,0,1,s-1,s-F(1,2),s,s+2):
            m = max(s,b)
            check((1+b-m>0)==(b>s-1) and (2*a-(a+b-1)>0)==(b<2-s),
                  "D58 necessary range")
            if b<2-s:
                check(0<2*a/(b-s)<1, "D58 negative order modulus")
        for delta in (F(-1),F(-1,2)):
            check((a+delta)+s-1==delta and (a+delta)+1<0,
                  "D58 four-point top order test")
    print(f"PASS  D58 {jets} ray derivatives, quadratic mean, fixed times and trace orders")

def smooth_truncation_checks():
    # (43.9)-(43.11). Check all ordered product patterns at small m.
    products = 0
    for m in range(2,11):
        for cuts in range(1,2**(m-1)):
            edges = [0]+[i for i in range(1,m) if cuts & (1<<(i-1))]+[m]
            k = len(edges)-1
            rho = 1+F(1,3*(k-1))
            sigmas = [y-x+1-F(2,3*k) for x,y in zip(edges,edges[1:])]
            check(1<rho<=F(4,3) and all(rho<t<m for t in sigmas),
                  "D59 two geometric tails")
            check(sum((t-rho)/(m-rho) for t in sigmas)==1,
                  "D59 homogeneous product exponents")
            products += 1
    check(2-1-F(1,3)==2-2*F(2,3)==F(2,3),
          "D59 two kernel costs")
    # Time measures with atoms on cell boundaries, including the last face.
    for width in (2,4,8,16):
        for end in (1,7,16,23,38):
            atoms = {i:1+i%5 for i in range(end+1) if i%3!=1}
            def local_mass(part):
                return max(sum(a for t,a in part.items() if x<=t<=x+width)
                           for x in range(end+1))
            for step in (1,3,7,12):
                parts = [{i:a for i,a in atoms.items() if j<=i<j+step
                          or (i==end==j+step)} for j in range(0,end,step)]
                check(sum(map(len,parts))==len(atoms), "D59 shared endpoints")
                check(sum(map(local_mass,parts))<=min(
                    sum(atoms.values()),len(parts)*local_mass(atoms)),
                    "D59 time mass summation")
    # Dyadic weights with h=2^(-6t), lambda=2^(6i) give integral powers.
    for t in range(9):
        h = F(1,2**(6*t))
        for R in (F(0),h,h*2**(2*t)):
            old = None
            for i in range(11):
                lam = 2**(6*i)
                n4 = min(h*2**(4*i), F(1,2**(2*i))+h+R)
                count = 1+2**(2*i)*(h+R)
                check(min(h*lam**4, lam**3*count)==2**(20*i)*n4,
                      "D59 subdivision and last slab")
                lower = min(h*2**(4*i),F(1,2**(2*i)))
                check(lower==2**(4*i)*min(h,F(1,lam)), "D59 short pulse")
                check(h<=n4<=3*F(1,2**(2*t)), "D59 one twelfth")
                if 2*t>=i:
                    check(lower<=n4<=3*lower, "D59 sharp short branch")
                if old is not None:
                    check(old/4<=n4<=16*old, "D59 weight transport")
                old = n4
                phi = min(h*2**(2*i),F(1,2**(3*t+i))+h)
                check(h<=phi<=2*F(1,2**(4*t)), "D59 fixed data summand")
                check(h*n4<=phi**2+h*R, "D59 squared mass split")
    for s in (F(7,3),F(19,8),F(3),F(399,100),F(16,3)):
        d = int(s)+1-s
        check(d>0 and s+d==int(s)+1, "D59 strict upper gap")
        for i in range(12):
            for j in range(12):
                check(j-i-abs(i-j)<=0, "D59 projected order zero")
                for n in range(12):
                    if j<=n<i:
                        check(-2*d*(i-j)==-2*d*(i-n)-2*d*(n-j),
                              "D59 upper tail through the cutoff")
                    if i<=n<j:
                        check(-2*s*(j-i)<=-2*s*(j-n), "D59 lower tail")
    check(F(4,3)-F(5,6)==F(1,2) and 2*(3-F(7,3))-F(1,3)==1,
          "D59 critical square kernel")
    print(f"PASS  D59 {products} spatial products, atomic observations, tails and data weights")

def continuous_extension_checks():
    # Compare exponents in (44.4)-(44.8), (44.16), (44.21) and (44.24).
    count = 0
    for s in (F(7,3), F(19,8), F(5,2), F(3), F(14,3), F(21,4)):
        r = s-1
        gamma = r-1
        L = 2*(int(r/2)+1)
        theta = min(F(1),2*s-4)
        check(s-F(1,2)-F(4,3)==r-F(5,6), "D60 velocity normalization")
        check(r-1>0 and L>r and gamma+F(1,6)>0, "D60 kernel margins")
        for i in range(12):
            for j in range(12):
                for N in range(i,12):
                    here = (2*s-1)*i-abs(i-j)
                    end = (2*s-1)*N-abs(N-j)
                    check(here<=end-2*r*(N-i) and end<=2*r*N+j,
                          "D60 independent low observations")
                delta = i-j
                trace = r*delta-L*max(delta,0)
                fourth = trace-F(5,6)*delta+F(1,6)*abs(delta)
                decay = -(r-1)*max(-delta,0)-(L-r)*max(delta,0)
                check(max(trace,fourth)<=decay, "D60 coefficient series")
                check((gamma+F(1,6))*i+(F(2,3)-r)*j
                      ==-F(1,6)*j+(gamma+F(1,6))*delta, "D60 trace cost")
                power = (-i+F(j,3) if j<=i else -F(2*i,3))+2*j*(F(7,3)-s)
                check(power<=-theta*i, "D60 data weight at slope order r")
                count += 1
    # (44.14) and (44.30) with signed inputs.
    for t in range(6):
        h = F(1,2**(6*t))
        weights = [min(h*2**(2*j),F(1,2**(3*t+j))+h) for j in range(9)]
        x = [F((-1)**k,k+4) for k in range(9)]
        y = [F(k%3-1,6) for k in range(9)]
        def phi(v):
            return sum(w*a*a for w,a in zip(weights,v))
        for n in range(9):
            z = [(n*a+(8-n)*b)/8 for a,b in zip(x,y)]
            R = phi(z)
            check(R<=(n*phi(x)+(8-n)*phi(y))/8, "D60 segment mass")
            check(h*sum(a*a for a in z)**2<=R, "D60 fourth power closure")
    # The min(mu_j,mu_k) kernel after weighting both slope blocks.
    for j in range(10):
        for k in range(10):
            check(2*min(j,k)-j-k==-abs(j-k), "D60 frame derivative tail")
    print(f"PASS  D60 {count} dyadic tests, segment weights and frame tails")

def distributional_comparison_checks():
    # (45.10)-(45.14) and (45.20). Both signs of elapsed time use |h|.
    for b in (F(0),F(1,6),F(1,2),F(5,6),F(1)):
        check(1+F(4,3)-b==F(7,3)-b>1, "D61 terminal sum")
        for i in range(16):
            for k in range(16):
                check(-abs(i-k)-k==i-2*max(i,k), "D61 scaled velocity")
                check(-abs(i-k)+k<=i, "D61 scaled height")
                check((2*b-1)*(i-k)-abs(i-k)<=0, "D61 endpoint supremum")
    # (45.28)-(45.35). Write H=2^-j and lambda=2^l.
    for gamma in (F(0),F(1,128),F(1,17),F(1,4),F(1,3)):
        r = 1+gamma
        check(1/(1-r/(r+1))==2+gamma, "D61 interpolation power")
        for j in range(40):
            l = min(F(j,2),1/gamma) if gamma else F(j,2)
            check(2*l<=j and gamma*l<=1, "D61 pulse cutoffs")
            check(max(-2*j+l,-2*j,-j,-j-l)<=-2*l, "D61 pulse errors")
    check(sum((1,1,-2))==0 and sum(c**3 for c in (1,1,-2))!=0,
          "D61 zero integral and nonzero cubic integral")

    # Independently expand the physical momentum through degree two.
    # p=(d*v,x,0), d^2=1+x^2, n^2=1-v^2. The first velocity
    # entry of C_p^T(velocity,z) is n*velocity+v*x*z_1.
    count = 0
    for x,d in ((F(0),F(1)),(F(3,4),F(5,4)),(F(-5,12),F(13,12))):
        for v,n in ((F(0),F(1)),(F(3,5),F(4,5)),(F(-12,13),F(5,13))):
            check(d*d==1+x*x and n*n==1-v*v, "D61 rational plane")
            p0 = d*v
            Q = d*d*n*n
            for z1,z2 in ((1,0),(0,-1),(-2,3),(0,0)):
                def momentum(t1,t2):
                    c = n*t1+v*x*z1
                    e = n*t2
                    q1 = (2*x*d*z1-2*p0*c)/Q
                    q2 = (d*d*z1*z1+z2*z2-c*c-2*p0*e)/Q
                    return ((c-p0*q1/2)/(d*d*n),
                            (e-c*q1/2+p0*(3*q1*q1/8-q2/2))/(d*d*n))
                base = momentum(F(0),F(0))
                for L in (F(-1),F(1),F(2,3)):
                    t1 = Q*L
                    t2 = Q*x*z1*L/d-F(3,2)*Q*Q*v*L*L/(d*n)
                    jet = momentum(t1,t2)
                    check((jet[0]-base[0],jet[1]-base[1])==(L,0),
                          "D61 inverse momentum coefficients")
                    count += 1
    print(f"PASS  D61 {count} inverse jets, scaled observations, pulse and loss powers")

def physical_trace_checks():
    # (46.7)-(46.9). Compare with the original law multiplied by Q^{3/2}.
    count = 0
    for x,y,h in ((0,0,1),(F(3,4),0,F(5,4)),(F(-5,12),0,F(13,12)),
                  (F(2),F(-2),F(3)),(F(-4),F(8),F(9))):
        x,y,h = map(F,(x,y,h))
        check(h*h==1+x*x+y*y, "D62 slope radius")
        for w in (F(-1),F(-3,5),F(0),F(5,13),F(1)):
            v = h*w
            Q = h*h-v*v
            for j in range(5):
                u,r,a,b,d = (F(int(i==j)) for i in range(5))
                hx,hy = (a*x+b*y)/h,(b*x+d*y)/h
                ht = (x*u+y*r)/h
                wx,wy = (u-w*hx)/h,(r-w*hy)/h
                divY = (a+d)/h-(x*hx+y*hy)/(h*h)
                wt = w*(x*wx+y*wy)/h+(1-w*w)*divY
                vt = h*wt+w*ht
                check(h*h*vt==2*v*(x*u+y*r)+Q*(a+d)-x*x*a-2*x*y*b-y*y*d,
                      "D62 solved velocity including both contact signs")
                halfQx,halfQy = h*hx-v*u,h*hy-v*r
                check(Q*vt-v*(h*ht-v*vt)==Q*(a+d)-x*halfQx-y*halfQy,
                      "D62 momentum law on strict jets and polynomial extension")
                count += 1

    # (46.30)-(46.34). Start with unit circle pairs, including contact.
    for sina,cosa in ((F(0),F(1)),(F(5,13),F(12,13)),(F(1),F(0)),
                       (F(4,5),F(-3,5))):
        for sind,cosd in ((F(0),F(1)),(F(-3,5),F(4,5)),(F(8,17),F(15,17))):
            sp,sm = sina*cosd+cosa*sind,sina*cosd-cosa*sind
            cp,cm = cosa*cosd-sina*sind,cosa*cosd+sina*sind
            check(sp*sp+cp*cp==sm*sm+cm*cm==1, "D62 unit directions")
            Xs,Xt,Zs,Zt = (sp+sm)/2,(sp-sm)/2,(cp-cm)/2,(cp+cm)/2
            if not sina:
                check(Xs==0 and Zt==cosd>0, "D62 singular pushforward")
                continue
            z = Zs/Xs
            v = Zt-z*Xt
            root = sina/cosd
            M,j1 = v/root,z/root
            check(1+z*z-v*v==root*root and Xs>0, "D62 physical inverse")
            check(M*Xs==Zt and j1+M*Xt==Zs and (1+z*z)*Xs==root,
                  "D62 momentum and energy densities")
            check(j1*j1==z*z/(1+z*z)*(1+M*M), "D62 cone speed")

    # Spatial layers, critical orders and contact neighborhoods.
    for gamma in (F(1,8),F(1,3),F(3,8),F(7,16),F(15,32)):
        check(2*gamma-1<0 and 1-(1-gamma)==gamma, "D62 Hardy and time powers")
        for m in (5,7,8,16,64):
            lo,hi = F(1,2)-F(1,m),-F(1,2)-F(2,m)
            alpha0 = F(1,2)-gamma-(1+gamma)/m
            check((1-gamma)*lo+gamma*hi==alpha0, "D62 layer interpolation")
            critical = F(5,2)-F(1,m+1)
            alpha = (m+1)*(critical-2-gamma)
            check(2*alpha==-2+(m+1)*(1-2*gamma), "D62 two interval bound")
    check(F(1,2)-F(1,3)-F(4,3)/16==F(1,12), "D62 summable layers")
    check(2*F(4,3)/5==F(8,15), "D62 contact neighborhood")
    print(f"PASS  D62 {count} physical jets, current measures, layer and trace powers")

def physical_cone_checks():
    # Rational boundary jets and exact product identities, Section 47.
    count = 0
    for iota in (-1, 1):
        for n, h, v, y in [(F(3,5), F(5,3), F(4,3), F(4,3)),
                            (F(5,13), F(5,3), F(-20,13), F(0)),
                            (F(1), F(1), F(0), F(0))]:
            r = F(3,5) if y else F(1)
            A = h*h
            check(r*r == 1-y*y/A and n*n == 1-v*v/A, "D63 graph margin")
            shift = iota*v*y/A
            speed = shift+n*r
            check(A*(1-speed)*(1-shift+n*r) == (v-iota*y)**2
                  and speed <= 1, "D63 support value and speed deficit")
            for c in (-speed, speed, F(1)):
                for T, N, a in [(1,-1,0), (1,1,0), (-3,5,2)]:
                    e = F(T*T+N*N+a*a, 2)
                    flux = (c-shift)*e+n*r*T*N
                    check(flux == (c-speed)*e + n*r*((T+N)**2+a*a)/2,
                          "D63 directed scalar side density")
                    check((flux == (c-speed)*e) == (T+N == a == 0),
                          "D63 characteristic equality")
                    count += 1

    def dot(x, y):
        return sum(a*b for a, b in zip(x, y))

    def state(t, a, b):
        # Rational points on the open semicircle and hemisphere.
        r = a*a+b*b
        n, w = (1-t*t)/(1+t*t), 2*t/(1+t*t)
        B = ((1-r)/(1+r), 2*a/(1+r), 2*b/(1+r))
        h = 1/B[0]
        z = [h*y for y in B[1:]]
        return n, w, B, h, z, [n*y for y in B], [w*y for y in B]

    samples = [state(F(t,7), F(a,8), F(b,8)) for t, a, b in
               [(0,0,0), (3,1,4), (-2,3,-6), (6,7,2), (-6,-7,-2), (0,-4,2)]]
    for n, w, B, h, z, U, V in samples:
        v, Q = h*w, (h*n)**2
        for l, m, a, b, c in [(3,-7,5,2,-1), (-9,4,1,-8,4)]:
            # Time derivatives from the solved equation and curl.
            H = [[a,b], [b,c]]
            vt = (2*v*dot(z,[l,m])+Q*(a+c)-dot(z,[dot(row,z) for row in H]))/(h*h)
            dU, dV = [], []
            for dv, dz in [(vt,[l,m]), (l,H[0]), (m,H[1])]:
                dh = dot(z,dz)/h
                dw = (dv-w*dh)/h
                dn = -w*dw/n
                dB = [(r-y*dh)/h for r,y in zip([0]+dz,B)]
                dU.append([dn*y+n*dy for y,dy in zip(B,dB)])
                dV.append([dw*y+w*dy for y,dy in zip(B,dB)])
            ij = range(3)
            sp = (1,2)
            du, dv = [sum(d[i][i] for i in sp) for d in (dU,dV)]
            S2 = [[(dV[i][j] if i else 0)+(dV[j][i] if j else 0)
                   for j in ij] for i in ij]
            check(dU[0] == [dot(row,U)-2*dv*x+du*y for row,x,y in zip(S2,U,V)]
                  and dV[0] == [dot(row,V)+du*x for row,x in zip(S2,U)],
                  "D63 row evolution with zero auxiliary derivative")
            for N, W, L, Ht, Z, X, Y in samples:
                s, rho, kap = n*N+w*W, dot(B,L), w*N-n*W
                d, Et = 1-s*rho, Ht/N
                check(4*Et*d >= 2-s-rho, "D63 relative coercivity")
                G = []
                error = -dot(dU[0],X)-dot(dV[0],Y)
                for i in sp:
                    # Physical flux rows divided by the second density.
                    row1 = [N*W*(j == i) for j in ij]
                    row2 = [L[i]*L[j]-N*N*(j == i) for j in ij]
                    G.append(Y[i]-dot(U,row1)-dot(V,row2))
                    error += dot(dU[i],row1)+dot(dV[i],row2)
                x, y = [X[j]-U[j] for j in ij], [Y[j]-V[j] for j in ij]
                form = sum(S2[i][j]*(x[i]*x[j]+y[i]*y[j]) for i in ij for j in ij)/2
                check(error == form-dv*dot(x,x)+du*dot(x,y), "D63 relative error")
                g = [G[i-1]-d*Y[i] for i in sp]
                check(N*N*d*d-dot(g,g)-dot(Z,g)**2 == N*N*(s-rho)**2,
                      "D63 competitor velocity ellipse")
                if d:
                    lift = [W*L[j]+N*kap*(B[j]-rho*L[j])/d for j in ij]
                    t = (s-rho)/d
                    check(G == [d*a for a in lift[1:]] and
                          1-dot(lift,lift) == N*N*t*t and
                          w-dot(B,lift) == t*(W-rho*w), "D63 lifted velocity")
                count += 1
    check(2*(12-4) > 12+2, "D63 localized nonlinear remainder")
    check(F(7,3)-F(1,2)-F(23,12) == -F(1,12) and
          2-F(23,12) == F(1,12), "D63 exact wave concentration")
    print(f"PASS  D63 {count} directed and relative flux tests, rows and powers")


def physical_flow_checks():
    # Exact affine changes of traces, frequencies and density, Section 48.
    def dot(x, y):
        return sum(a*b for a, b in zip(x, y))

    def mat(A, x):
        return tuple(dot(row, x) for row in A)

    def tr(A):
        return tuple(zip(*A))

    def mm(A, B):
        return tuple(mat(tr(B), row) for row in A)

    def outer(x, y):
        return tuple(tuple(a*b for b in y) for a in x)

    def add(A, B, c=1):
        return tuple(tuple(x+c*y for x, y in zip(a, b)) for a, b in zip(A, B))

    def gram(t):
        return add(mink, outer(t, t))

    def inverse(t):
        raised = mat(mink, t)
        return add(mink, outer(raised, raised), -F(1)/(1+dot(t, raised)))

    ident = ((1,0,0),(0,1,0),(0,0,1))
    mink = ((-1,0,0),(0,1,0),(0,0,1))
    count = 0
    for a,b in [(F(0),F(0)), (F(1,3),F(-1,2)),
                (F(-1,2),F(3,4)), (F(3,5),F(0))]:
        # det(D)=d and z=(d^2-1)^(1/2) times a rational unit vector.
        d, r = (1+a*a)/(1-a*a), 2*a/(1-a*a)
        n, v = (1-b*b)/(1+b*b), d*2*b/(1+b*b)
        x, y = 3*r/5, 4*r/5
        p = (v,x,y)
        u, w = v*x/(d*d), v*y/(d*d)
        A, B, C = 1+x*x/(1+d), x*y/(1+d), 1+y*y/(1+d)
        chart = ((n,0,0), (A*u+B*w,A,B), (B*u+C*w,B,C))
        rev = ((1/n,0,0),(-u/n,C/d,-B/d),(-w/n,-B/d,A/d))
        check(mm(tr(chart),mm(mink,chart)) == gram(p) and
              mm(rev,chart) == ident and n > 0, "D64 chart and inverse")
        check(A*C-B*B == d and n*n*d*d == d*d-v*v, "D64 volume")
        for jet in [(F(0),F(0),F(0)),(F(1,75),F(1,70),F(-1,90))]:
            P = tuple(t+s for t,s in zip(p,jet))
            q = mat(tr(rev),jet)
            check(q[0]*n == jet[0]-u*jet[1]-w*jet[2] and
                  mat(tr(chart),q) == jet, "D64 ordinary velocity shift")
            Q = 1+dot(mat(mink,P),P)
            transformed = mat(tr(rev), P)
            H = mm(chart,mm(inverse(P),tr(chart)))
            check(Q>0 and mm(H,mm(tr(rev),mm(gram(P),rev))) == ident,
                  "D64 normalized inverse")
            # Multiply both densities by sqrt(Q).
            flux = tuple(Q*z/(n*d) for z in mat(H,transformed))
            check(flux == tuple(z/(n*d) for z in mat(chart,mat(mink,P)))
                  and d*flux[0] == -P[0], "D64 current and time face")
            for tau in (F(1), F(1,17), F(1,1024)):
                for xi in [(0,0), (-2,5), (2048,-512)]:
                    z = ((C*xi[0]-B*xi[1])/d, (A*xi[1]-B*xi[0])/d)
                    new = (n*tau)**-2+dot(z,z)
                    old = tau**-2+dot(xi,xi)
                    check(old/(d*d) <= new <= old/(n*n), "D64 scaled trace weights")
                    count += 1
            for a0, step in [(F(1,4),F(-1,3)), (F(-1,2),F(2,3))]:
                dx = (F(2,7),F(-3,8))
                t0 = mat(chart,(a0,0,0))
                k = mat(chart,(step,*dx))
                check(tuple(c+e for c,e in zip(t0,k)) == mat(chart,(a0+step,*dx)),
                      "D64 composition of translation and time shift")
        for sign in (-1,1):
            for i,j in [(3,4),(0,-5),(-4,3)]:
                e,f = F(i,5),F(j,5)
                V = (-sign*u+n*(C*e-B*f)/d, -sign*w+n*(A*f-B*e)/d)
                check(dot(V,V)+dot(p,(sign,*V))**2 == 1,
                      "D64 two oriented characteristic rims")
                X = (sign,3*e/4,3*f/4)
                R = F(5,4)
                for cap in (F(0),F(1,50),F(1,1000)):
                    s = dot(p,X)
                    excess = max(abs(s)-cap*R, F(0))
                    step = min(abs(s)/R,cap) * (-1 if s>0 else 1)
                    dp = tuple(step*k/R for k in X)
                    check(dot(dp,dp) <= cap*cap and abs(s+dot(dp,X)) == excess,
                          "D64 exact cap minimizer")
                    check(abs(s)*min(abs(s),cap*R) <= s*s-excess**2
                          <= min(s*s,2*abs(s)*cap*R), "D64 enlargement powers")
                    count += 1
    for m, r, gain in [(F(20,3),F(5),F(1,20)), (F(8),F(14,3),F(3,56))]:
        check(1/m+2/r-F(1,2) == gain and
              F(4,3)+2/r+1/m == F(11,6)+gain, "D64 time and transition powers")
        check(1-(1-2/r)+1/m-gain == F(1,2), "D64 low velocity power")
    check(F(1,3)-F(1,2)**2 == F(1,12), "D64 moment determinant")
    check(F(4,3)+F(1,4)+F(1,3) == F(11,6)+F(1,12), "D64 fourth norm")
    print(f"PASS  D64 {count} scale and cone cases, affine maps, density and time powers")


def interior_checks():
    # Section 49. Rational jets with an exact value of sqrt(Q).
    jets = [(0,0,0,1), (F(-3,5),0,0,F(4,5)),
            (1,F(3,5),F(4,5),1), (F(5,4),F(-3,4),1,1),
            (F(-3,4),F(5,4),F(-1,2),F(3,2))]
    count = 0
    for jet in jets:
        v, x, y, root = map(F,jet)
        A, Q = 1+x*x+y*y, root**2
        check(A-v*v == Q and Q>0, "D65 strict jet")
        M, inv = v/root, root**3/A
        check(A*M*M == v*v*(1+M*M), "D65 inverse momentum")
        for dv,dx,dy in [(1,0,0),(0,1,0),(0,0,1),(F(4,7),-2,3)]:
            droot = (-v*dv+x*dx+y*dy)/root
            dM = (dv*root-v*droot)/Q
            check(inv*dM+v*(x*dx+y*dy)/A == dv, "D65 shift and momentum differential")
            for sign in (-1,1):
                # Differentiate the spatial current with z_t = grad v.
                xx,xy,yy = F(-3,5),F(2,7),F(7,8)
                div = ((xx+yy)/root -
                       (x*(x*xx+y*xy-v*dx)+y*(x*xy+y*yy-v*dy))/root**3)
                R = div-dM
                solved = (2*v*(x*dx+y*dy)+Q*(xx+yy)
                          -x*x*xx-2*x*y*xy-y*y*yy)/A
                check(sign*dv == sign*solved-sign*inv*R, "D65 oriented density")
                count += 1

    # Raise the sharp high output bound to the twelfth power.
    c = F(1,16)
    for H in [F(1),F(1,8),F(1,64),F(1,4096)]:
        for tau in [H,(1+H)/2,F(1)]:
            for b in [F(0),F(1,3),F(1,2),F(5,6),F(1)]:
                check(H*(1/tau+c/H) <= 1+c, "D65 low source cost")
                check(H**36*tau**(-int(12*b)) <= H**(28-int(12*b)),
                      "D65 two successive cutoff derivatives")
                for freq in [c/H,2*c/H,1/H,64/H]:
                    scaled = (tau**-2+freq**2)**int(6*b)
                    high = (1+freq**2)**8*c**-16*H**(16-int(12*b))
                    check(scaled <= 2**6*high, "D65 sharp high output split")
                    count += 1
                check(F(7,3)-b>1 and F(7,3)-b > 1-b, "D65 step and source powers")
    check(F(1,9)<F(1,6) and F(4,9)+F(1,18)==F(1,2),
          "D65 multiplier endpoint")
    for m,r,gain in [(F(20,3),F(5),F(1,20)),(F(8),F(14,3),F(3,56))]:
        source = F(-2,3)+1+1+F(1,2)
        check(source==F(11,6) and F(4,3)+2/r+1/m==source+gain,
              "D65 sharp mixed source power")
    print(f"PASS  D65 interior comparison, {count} oriented jet and frequency cases")


def local_graph_checks():
    # Section 50. Homogeneous powers after z=(x-y)/R in dimension two.
    for gamma in (F(1,3),F(7,20),F(3,8)):
        check(1-2*gamma > -1 and 1-(2-2*gamma)/2 == gamma,
              "D66 low derivative in L-infinity on the rescaled ball")
        check(2-4+(2+2*gamma) == 2*gamma and 1+gamma-1 == gamma,
              "D66 squared local difference and global scaling")
        check(gamma+1-(1+gamma)==0, "D66 concentrated velocity data")
    check(1/(1+F(1,3)) == F(3,4), "D66 central height primitive")

    # Exact polynomial jet. Check the time entry and both spatial entries
    # after subtracting a fixed tangent plane at an arbitrary earlier time.
    count = 0
    def graph(t,x,y):
        return (3*t*t+t*x+2*t*y+x*y+5*x*x-7*y*y+2,
                6*t+x+2*y, t+y+10*x, 2*t+x-14*y)
    a,b,c = F(-2,7),F(1,3),F(-4,11)
    base = graph(a,b,c)
    for R in (F(1),F(1,16),F(1,513)):
        check(R**3/R == R**2, "D66 physical test density")
        for s in (F(-1),F(-2,5),F(0),F(1,7),F(1)):
            for z,w in [(F(0),F(0)),(F(1,3),F(-2,5)),(F(4),F(0))]:
                raw = graph(a+R*s,b+R*z,c+R*w)
                height = (raw[0]-base[0])/R-base[1]*s-base[2]*z-base[3]*w
                model = graph(s,z,w)
                check(height==R*(model[0]-2) and
                      all(raw[j]-base[j]==R*model[j] for j in (1,2,3)),
                      "D66 fixed plane and ordinary pair")
                count += 1

    # The elapsed central velocity points from the shifted foot to the tip.
    for v,x,y in [(0,0,0),(F(-3,4),0,0),(2,2,0),(1,F(1,2),F(-2,5)),
                  (F(-4,3),F(-3,2),F(3,8))]:
        v,x,y = F(v),F(x),F(y)
        A = 1+x*x+y*y
        Q = A-v*v
        for sign in (-1,1):
            V = (-sign*v*x/A,-sign*v*y/A)
            lift2 = V[0]**2+V[1]**2+(sign*v+x*V[0]+y*V[1])**2
            check(Q>0 and lift2==1-Q/A and lift2<1, "D66 strict drift margin")
            for h in (F(1),F(2,7),F(1,256)):
                for fraction in (F(0),F(1,2),F(1)):
                    u = h*fraction
                    foot = (sign*h*v*x/A,sign*h*v*y/A)
                    check(all(foot[i]+h*V[i]==0 for i in (0,1)) and
                          2*h-u < 4-u, "D66 causal step inside the scaled domain")
                    gap = F(1,2**24)
                    rho = (h+min(4,h+gap))/2
                    check(h<rho<min(4,h+gap), "D66 prior agreement collar")
                    count += 1
    for vx in (F(-1), F(-3,5)):
        check(vx**2+(2+2*vx)**2 == 1, "D66 tilted plane extremes")
    print(f"PASS  D66 scaled traces and causal feet, {count} rational cases")


def square_sum_checks():
    """Check the D67 scalings, affine subtraction and lattice normalization."""
    from math import log, pi
    count = 0
    for R in (F(1,128), F(2,5), F(1), F(7,2), F(32)):
        for freq in (F(0), F(1,37), 1/R, F(13,3), F(256)):
            z = R*freq
            for s in (F(2), F(7,3), F(19,8), F(3), F(17,4)):
                # Raise squared Fourier weights to the common denominator.
                n = s.denominator
                a = int(n*(s-2))
                K = ((z/R)**2)**n * (1+z*z)**a
                lo = freq**(2*n)
                hi = R**(2*a)*freq**(2*(a+n))
                check(max(lo,hi)<=K<=2**a*max(lo,hi), "D67 two frequency regimes")
                for j in (0,1,2):
                    b = int(n*(s-j))
                    physical = (R**(1-j)*R)**(2*n)*(1+freq**2)**b
                    unit = R**((2-j)*2*n)*(1+z*z)**b
                    check(physical<=max(1,R**(-2*b))*unit, "D67 time derivative factor")
                    count += 1

        alpha, beta, d = F(2,3), F(1,7), F(1,2)
        nodes = ((d,0),(-d,0),(0,d),(0,-d))
        def height(x,y):
            return 1/R+alpha*x+beta*R*(x*x+y*y)
        for i,j in ((0,0),(-3,1),(4,-2)):
            h = sum(height(i+x,j+y) for x,y in nodes)/4
            px,py = alpha+2*beta*R*i,2*beta*R*j
            for x,y in ((0,0),(F(-2,3),1),(2,F(5,7))):
                residual = height(i+x,j+y)-h-px*x-py*y
                check(residual==beta*R*(x*x+y*y-d*d), "D67 centered quadratic")
                count += 1

    # A large dyadic annulus tests the 2*pi period in (51.15).
    for u,v in ((0,0),(-.5,.25),(.375,-.375)):
        mass = 0.0
        for i in range(-65,66):
            for j in range(-65,66):
                radius2 = (i+u)**2+(j+v)**2
                if 32**2<=radius2<64**2:
                    mass += 1/((2*pi)**2*radius2)
        check(abs(mass-log(2)/(2*pi))<.002, "D67 shifted annular mass")
    for A in (F(0), F(1), F(23,2)):
        for q in (F(1), F(1,17), F(1,2048)):
            error = q/(32*(A+1))
            check(error<F(1,4) and (2*(A+1)+error)*error<=q/8 and
                  7*q/8-q/8==3*q/4, "D67 uniform strict margin")
    for t in (F(-1), F(-2,7), F(0), F(1,3), F(1)):
        for u in (F(-1), F(-7,8), F(0), F(1)):
            steps = (t,u) if abs(u-t)<=1 else (t,F(0),u)
            check(all(abs(a-b)<=1 for a,b in zip(steps,steps[1:])) and
                  (len(steps)-1)*(6+2)<=16, "D67 propagation through zero")
    print(f"PASS  D67 {count} rational scaling and affine cases, lattice mass and restart")


def general_comparison_checks():
    """D68 mixed exponents, physical weights and two acceleration tests."""
    from math import cos, pi, sin, sqrt
    for m,r,alpha,power,time_left in (
            (F(20,3),F(5),F(1,20),F(9,20),F(1,10)),
            (F(8),F(14,3),F(3,56),F(25,56),F(1,14))):
        check(1/m+2/r-F(1,2)==alpha and power==F(1,2)-alpha and
              power+1+1/m+2/r==2 and 1/m-alpha==time_left,
              "D68 time gain and physical dilation")
    for slope in (F(3,2),F(2),F(4)):
        check(1-slope**2+slope**2==1 and 1-slope**2<0,
              "D68 strict planes with inadmissible midpoint")
    for n in (2,4):
        beta = 1-F(1,n)
        check((n-1)*(1-beta)==beta, "D68 highest input in the spatial embedding")
    check(F(3,8)+F(1,8)==F(1,2) and F(3,4)*F(8,3)==2 and
          F(4,3)-2+1==F(1,3), "D68 derivative and test conjugacy")
    count = 0
    for a in (F(0),F(1,4),F(1,2),F(3,4),F(7,8),F(1)):
        n,k = a.denominator,a.numerator
        for R in (F(1),F(1,3),F(1,64)):
            for xi in (F(0),F(1,11),F(1),F(3),F(512)):
                # Powers of the squared slope weight in physical frequency.
                z = xi*R
                physical = (1+xi**2)**(-k)
                unit = R**(-2*n)*(R*R+z*z)**(-k)
                check(unit==R**(-2*n-2*k)*physical, "D68 ordinary slope weight")
                check((1+z*z)**(-k)<=(R*R+z*z)**(-k), "D68 input comparison")
                if z:
                    check((R*R+z*z)**(-k)<=z**(-2*k), "D68 increment comparison")
                count += 1
        loss = a-F(3,4)
        check(-F(3,4)*(1+a)+a==(a-3)/4 and
              (loss>0)==(1-a<F(1,4)), "D68 distinction between the two input weights")
        for scale in (2,7,16):
            radius,mu = F(scale**4),F(1,scale**3)
            check(radius**3*mu**4==1 and radius*mu==scale,
                  "D68 disk normalization")
            for nu in (F(0),1/radius,mu,F(1)):
                check((nu+mu)/(nu+1/radius)<=mu*radius,
                      "D68 disk test with ordinary input")
                count += 1

    v0 = F(1,8)
    for d in (F(1,16),F(1,32)):
        def acceleration(x,y):
            v = v0+d*y
            return (-d*(1-v*v)*y+2*v*d*d*x*x)/(1+d*d*x*x)
        for t in (F(0),F(1,8),F(1,3),F(1),F(2),F(7)):
            x,y = (1-t*t)/(1+t*t),2*t/(1+t*t)
            check(x*x+y*y==1 and
                  (acceleration(x,y)+acceleration(x,-y))/2==2*v0*d*d/(1+d*d*x*x),
                  "D68 mean acceleration even part")
        N = 128
        mean = sum(acceleration(cos(2*pi*j/N),sin(2*pi*j/N)) for j in range(N))/N
        check(abs(mean-2*v0*d*d/sqrt(1+d*d))<1.e-13, "D68 periodic mean")
    # Test (46.3) with slope d*(p,q) and spatial Hessian d*diag(l,0).
    for p,q,l,r,s in ((1,-2,3,1,5),(-1,3,0,2,0),(0,0,1,0,0)):
        def numerator(d):
            return (2*(v0+d*l)*d**2*(p*r+q*s)+
                    (1+d*d*(p*p+q*q)-(v0+d*l)**2)*d*l-d**3*l*p*p)
        second = (numerator(1)+numerator(-1))/2
        check(second==2*v0*(p*r+q*s-l*l), "D68 compact perturbation coefficient")
    print(f"PASS  D68 {count} weight and disk cases, mixed powers and acceleration signs")


def weighted_comparison_checks():
    """D69 variable radii, radial weights, disk scaling and cubic means."""
    from math import cos, expm1, log, pi
    lip = F(1,6)
    ratio = (1+lip/8)/(1-lip/8)
    check(ratio == F(49,47) and (1+ratio)/8 < F(1,2), "small balls cover")
    check(F(1,2)+(1+lip/2) < 2 and 1/(1+lip) == F(6,7), "near and far pairs")
    check((24+F(1,4))*8 == 194 and 2**(-2/3)<1, "dyadic packing")
    h = F(1,3)
    check(2*(1-F(3,4))-2*h*F(3,4) == 0 and 2+2*h == F(8,3),
          "scale of the density and far kernel")
    check(F(8,3)/8 == h and F(1,8)+F(3,8) == F(1,2), "difference product")
    s = F(3,4)
    check(2*1-1-2*s == -F(1,2) and
          2*max(h,F(2,8))-1-2*s == -F(11,6), "two radial integrability powers")
    for i in range(1,16):
        b = F(i,16)
        for lam in [F(1),F(2),F(16)]:
            # Split the integral of min(1,(t*lam)^2) at t=1/lam.
            c = 1/(2*b)+1/(2-2*b)
            val = lam**2*(1/lam)**(2-2*b)/(2-2*b)+(1/lam)**(-2*b)/(2*b)
            check(isclose(val,c*lam**(2*b)), "same interpolation factor")
    for b in [F(0),F(1,4096),F(1,16),F(1,4)]:
        a = 1-b
        check(2-b == 1+a and a*(1-s) == a/4, "physical and conversion powers")
        check(-s+a*(1-s) == (a-3)/4 and -s*(1+a)+s*a == -s,
              "disk powers at both boundaries")
        for k in [0,1,4,16,64,120]:
            nu = 2.0**(-k)
            ell = log(1/nu)
            loss2 = 1+(-expm1(-2*b*ell)/(2*b) if b else ell)
            model = 1+(min(ell,1/b) if b else ell)
            # Exact integral of r/(nu^2+r^2)^a on the unit ball.
            length = log((1+nu**2)/nu**2)
            radial = nu**(2*b)*expm1(b*length)/(2*b) if b else length/2
            check(model/3 <= loss2 <= 1.001*model and loss2/4 <= radial <= loss2,
                  "uniform loss through order zero")
    n = 32
    for degree,mean in [(1,0),(3,F(3,4))]:
        total = 0
        for j in range(n):
            t = 2*pi*j/n
            total += (cos(t)+cos(2*t))**degree - cos(t)**degree
        check(abs(total/n-mean)<1.e-12, "two harmonics in the conversion")
    print("PASS  D69 variable radii, endpoint loss, disk powers and conversion")


def second_datum_checks():
    """D70 coordinate fluxes, variational tensor and the observation length."""
    from math import atan
    ij = range(2)
    count = 0
    # Rational parametrizations of the two square roots in (57.1).
    for a in [F(0), F(-1,3), F(2,5)]:
        pi, r = 2*a/(1-a*a), (1+a*a)/(1-a*a)
        for x,y in [(F(0),F(0)), (F(1,4),F(-1,5)), (F(-1,2),F(2,3))]:
            z = x*x+y*y
            p = [2*x/(1-z),2*y/(1-z)]
            rho = (1+z)/(1-z)
            v, H = pi*rho/r, r*rho
            Q = 1+sum(t*t for t in p)-v*v
            A = [r*t/rho for t in p]
            check(Q == (rho/r)**2 and pi*v-H == -rho/r, "graph lapse density")
            check(H-1 >= 0 and (H-1)**2 >= pi*pi*(rho*rho-1),
                  "energy on a shrinking disk")
            check(all(v*A[j] == pi*p[j] for j in ij), "energy flux")
            h = rho/r**3
            b = [pi*t/H for t in p]
            C = [[r/rho*(int(i==j)-p[i]*p[j]/rho**2) for j in ij] for i in ij]
            check(C[0][0]*C[1][1]-C[0][1]**2 == r*r/rho**4,
                  "rank of the spatial Hessian")
            for l,m,n in [(1,0,0),(0,1,0),(0,0,1),(3,-2,5)]:
                S = [[l,m],[m,n]]
                q = [F(3,4),F(-2,5)]  # spatial derivative of pi
                def grad(i, d, e):
                    return d*q[i]+sum(e[j]*S[i][j] for j in ij)
                pt = [grad(i,h,b) for i in ij]
                pit = sum(grad(i,b[i],C[i]) for i in ij)
                check(v*pit+sum(A[i]*pt[i] for i in ij) ==
                      sum(q[i]*p[i]+pi*S[i][i] for i in ij), "H flux divergence")
                for i in ij:
                    stress = p[i]*pit+sum(S[j][i]*A[j] for j in ij)
                    stress += q[i]*v+pi*pt[i]-grad(i,v,A)
                    check(stress == pit*p[i]+pi*pt[i], "spatial momentum flux")
                # Hessian blocks of a trial F, including mixed coefficients.
                d, e, G = F(2,3), [F(-1,2),F(7,5)], [[2,1],[1,-4]]
                variation = d*pit+sum(e[i]*pt[i]-b[i]*grad(i,d,e)-
                                      h*grad(i,e[i],G[i]) for i in ij)
                tensor = sum((d*C[i][j]-h*G[i][j])*S[i][j] for i in ij for j in ij)
                check(variation == tensor, "momentum variation with curl constraint")
                count += 1
            # The arctangent passes the variation equation, but fails (57.13).
            check(r*(-2*pi/r**4)+2*(pi/r)/r**2 == 0, "extra density ODE")
    for t in [-.001,-.1,-1.,-10.]:
        check(t-atan(t)<0, "radial height sign")
    for j in [0,1,5,9]:
        radius = F(2**(3*j))
        check(radius**2*(radius**-2)**2 == radius**-2, "squared L2 correction")
        check(radius**(3-4) == F(1,2**j)**3, "cubed homogeneous slope scaling")
        for step in [1,F(3,2)]:
            length = step/radius
            if length > 1:
                continue
            cost = F(1,2**j) + length * 2**(2*j)
            check(length <= cost**3 <= 12*length, "short time product balance")
    print(f"PASS  D70 {count} rational jets, variation, radial sign and time powers")


def documents():
    names = ["AGENTS.md","STATE.md","README.md","notes/notation.md","work/D01-waves.md",
             "work/D01-forms.md","work/D01-graph.md","work/D01-audit.md","work/D02.md",
             "work/D02-01.md","work/D02-audit.md","work/D03.md","work/D03-scalar.md",
             "work/D03-stability.md","work/D03-flow.md","work/D03-audit.md","work/D04.md",
             "work/D04-chart.md","work/D04-cone.md","work/D04-data.md","work/D04-pairs.md",
             "work/D04-audit.md","work/D05.md","work/D05-weight.md","work/D05-trace.md",
             "work/D05-pairs.md","work/D05-audit.md","work/D06.md",
             "work/D06-graph.md","work/D06-flow.md","work/D06-correction.md",
             "work/D06-tests.md","work/D06-audit.md","work/D07.md",
             "work/D07-angle.md","work/D07-labels.md","work/D07-spacetime.md",
             "work/D07-determinant.md","work/D07-audit.md","work/D08.md",
             "work/D08-frame.md","work/D08-chord.md","work/D08-current.md",
             "work/D08-tests.md","work/D08-audit.md","work/D09.md",
             "work/D09-disk.md","work/D09-recovery.md","work/D09-tilt.md",
             "work/D09-increments.md","work/D09-tests.md","work/D09-column.md",
             "work/D09-annulus.md","work/D09-audit.md","work/D10.md",
             "work/D10-oneforms.md","work/D10-profiles.md","work/D10-comparison.md",
             "work/D10-sharpness.md","work/D10-sets.md","work/D10-sampling.md",
             "work/D10-audit.md","work/D11.md","work/D11-energy.md",
             "work/D11-increments.md","work/D11-translations.md","work/D11-tests.md",
             "work/D11-audit.md","work/D12.md","work/D12-chord.md","work/D12-averages.md",
             "work/D12-propagation.md","work/D12-transfer.md","work/D12-source.md",
             "work/D12-tests.md","work/D12-audit.md","work/D13.md","work/D13-dispersion.md",
             "work/D13-recovery.md","work/D13-count.md","work/D13-profile.md",
             "work/D13-comparison.md","work/D13-packets.md","work/D13-measures.md",
             "work/D13-audit.md","work/D14.md","work/D14-energy.md","work/D14-limit.md",
             "work/D14-covariant.md","work/D14-tests.md","work/D14-audit.md","work/D15.md",
             "work/D15-chord.md","work/D15-disk.md","work/D15-average.md",
             "work/D15-sharpness.md","work/D15-audit.md","work/D16.md",
             "work/D16-energy.md","work/D16-blocks.md","work/D16-retarded.md",
             "work/D16-completion.md","work/D16-tests.md","work/D16-trace.md",
             "work/D16-audit.md","work/D17.md","work/D17-geometry.md",
             "work/D17-traces.md","work/D17-potential.md","work/D17-solution.md",
             "work/D17-sharpness.md","work/D17-products.md","work/D17-orders.md",
             "work/D17-audit.md","work/D18.md","work/D18-segment.md",
             "work/D18-derivative.md","work/D18-vertical.md","work/D18-sharpness.md",
             "work/D18-frequency.md","work/D18-endpoints.md","work/D18-limits.md",
             "work/D18-audit.md","work/D19.md","work/D19-construction.md",
             "work/D19-momentum.md","work/D19-orders.md","work/D19-summation.md",
             "work/D19-geometry.md","work/D19-dependence.md","work/D19-audit.md",
             "work/D20.md","work/D20-uniqueness.md","work/D20-defect.md",
             "work/D20-comparison.md","work/D20-residual.md","work/D20-orders.md",
             "work/D20-sharpness.md","work/D20-direct.md","work/D20-audit.md","work/D21.md",
             "work/D21-flux.md","work/D21-chart.md","work/D21-traces.md",
             "work/D21-restart.md","work/D21-domain.md","work/D21-contact.md",
             "work/D21-audit.md","work/D22.md",
             "work/D22-data.md","work/D22-assembly.md","work/D22-lifespan.md",
             "work/D22-scales.md","work/D22-bounds.md","work/D22-increments.md",
             "work/D22-reference.md","work/D22-audit.md","work/D23.md",
             "work/D23-stability.md","work/D23-blocks.md","work/D23-mixed.md",
             "work/D23-forms.md","work/D23-endpoints.md","work/D23-cones.md",
             "work/D23-momentum.md","work/D23-audit.md","work/D24.md",
             "work/D24-theorem.md","work/D24-waves.md","work/D24-bootstrap.md",
             "work/D24-variation.md","work/D24-limit.md","work/D24-physical.md",
             "work/D24-audit.md","work/D25.md","work/D25-orders.md",
             "work/D25-audit.md","work/D26.md","work/D26-audit.md","work/D27.md",
             "work/D27-audit.md","work/D28.md","work/D28-audit.md","work/D29.md",
             "work/D29-audit.md","work/D30.md","work/D30-tests.md",
             "work/D30-audit.md","work/D31.md","work/D31-audit.md","work/D32.md",
             "work/D32-audit.md","work/D33.md","work/D33-audit.md",
             "work/D33-tests.md","work/D34.md","work/D34-audit.md",
             "work/D34-tests.md","work/D35.md","work/D35-audit.md","work/D36.md",
             "work/D36-audit.md","work/D37.md","work/D37-audit.md","work/D38.md",
             "work/D38-audit.md","work/D39.md","work/D39-audit.md","work/D40.md",
             "work/D40-audit.md","work/D41.md","work/D41-audit.md","work/D42.md",
             "work/D42-audit.md","work/D43.md","work/D43-audit.md","work/D44.md",
             "work/D44-audit.md","work/D45.md","work/D45-audit.md","work/D46.md",
             "work/D46-audit.md","work/D47.md",
             "work/D47-audit.md","work/D48.md",
             "work/D48-audit.md","work/D49.md",
             "work/D49-audit.md","work/D50.md",
             "work/D50-audit.md","work/D51.md",
             "work/D51-audit.md","work/D52.md",
             "work/D52-audit.md","work/D53.md",
             "work/D53-audit.md","work/D54.md",
             "work/D54-audit.md","work/D55.md",
             "work/D55-audit.md","work/D56.md",
             "work/D56-audit.md","work/D57.md",
             "work/D57-audit.md","work/D58.md",
             "work/D58-audit.md","work/D59.md",
             "work/D59-audit.md","work/D60.md",
             "work/D60-audit.md","work/D61.md",
             "work/D61-audit.md","work/D62.md",
             "work/D62-audit.md","work/D63.md",
             "work/D63-audit.md","work/D64.md",
             "work/D64-audit.md","work/D65.md",
             "work/D65-audit.md","work/D66.md",
             "work/D66-audit.md","work/D67.md",
             "work/D67-audit.md","work/D68.md",
             "work/D68-audit.md","work/D69.md",
             "work/D69-audit.md","work/D70.md",
             "work/D70-audit.md","work/D71.md"]
    for name in names:
        p = ROOT/name
        check(p.is_file(),name)
        text = p.read_text(encoding="utf8")
        for url in re.findall(r"\]\(([^)\s]+)\)", text):
            dest = url.split("#")[0]
            if dest and not dest.startswith("https://"):
                check((p.parent/dest).is_file(),f"{name} -> {url}")
        check(text.count("$$")%2==0, name+" display delimiters")
        for chunk in text.split("$$")[::2]:
            check(chunk.count("$")%2==0, name+" inline delimiters")
        nums = re.findall(r"\\tag\{(\d+)\}",text)
        check([int(k) for k in nums]==list(range(1,len(nums)+1)),name+" tags")
    print("PASS  local links and equation labels")
    review("D01", 4, 800)
    review("D02", 2, 420)
    review("D03", 4, 580)
    review("D04", 5, 600)
    review("D01-D04", 12, 2400)
    review("D05", 4, 500)
    review("D06", 5, 500)
    review("D07", 5, 450)
    review("D08", 5, 550)
    review("D09", 8, 790)
    review("D10", 7, 630)
    review("D11", 5, 645)
    review("D12", 7, 800)
    review("D13", 8, 820)
    review("D14", 5, 460)
    review("D15", 5, 580)
    review("D16", 7, 580)
    review("D17", 8, 620)
    review("D18", 8, 690)
    review("D19", 7, 635)
    review("D20", 8, 675)
    review("D21", 7, 720)
    review("D22", 8, 860)
    review("D23", 8, 875)
    review("D24", 7, 625)
    review("D25-orders", 1, 100)
    review("D30-tests", 1, 140)
    review("D33-tests", 1, 95)
    review("D34-tests", 1, 230)
    import manuscript
    manuscript.validate()

def review(note, parts, minimum):
    out = ROOT/"review"
    reader = (out/f"{note}.html").read_text(encoding="utf8")
    check('class="katex-error"' not in reader and "@@F" not in reader,"formulas")
    check(len(re.findall('class="katex"', reader))>=minimum, "rendered math")
    check(not re.search(r'<(?:script|link|img)[^>]+(?:src|href)="https?://', reader), "offline reader")
    tex = (out/f"{note}.tex").read_text(encoding="utf8")
    check(tex.count(r"\section*{")==parts and tex.count(r"\end{document}")==1, "TeX sections")
    pdf = (out/f"{note}.pdf").read_bytes()
    pages = len(re.findall(rb"/Type\s*/Page\b",pdf))
    check(pdf.startswith(b"%PDF-") and pages>0 and pdf.rstrip().endswith(b"%%EOF"), "PDF")
    if note in ("D04","D01-D04","D05","D06","D07","D08","D09","D10","D11","D12","D13","D14","D15","D16","D17","D18","D19","D20","D21","D22","D23","D24"):
        check(b"/Outlines" in pdf, "PDF outline")
        check(len(re.findall('id="p[0-9]+"', reader))==parts, "reader navigation")
    print(f"PASS  {note} review files ({pages} PDF pages)")

if __name__ == "__main__":
    arithmetic()
    disk()
    propagation()
    stability()
    chord()
    physical_charts()
    general_data()
    fixed_time_powers()
    fixed_time_identities()
    coarse_scales()
    coarse_jets()
    angular_powers()
    angular_identities()
    frame_chord()
    recovery()
    oneform_comparison()
    codazzi_translations()
    thin_averages()
    dispersion_from_data()
    smooth_energies()
    scalar_observations()
    scalar_half_order()
    jacobi_comparison()
    two_smooth_graphs()
    constructed_flow()
    distributional_comparison()
    physical_domains()
    physical_assembly()
    physical_stability()
    endpoint_chain()
    manuscript_estimates()
    wave_concentration()
    dispersion_checks()
    frame_current_checks()
    form_average_checks()
    frozen_system_checks()
    coordinate_recovery_checks()
    projected_average_checks()
    scalar_trace_checks()
    oneform_lorentz_checks()
    exact_wave_checks()
    reconstruction_checks()
    source_increment_checks()
    full_translation_checks()
    short_chord_checks()
    mass_derivative_checks()
    thin_commutator_checks()
    thin_form_checks()
    face_comparison_checks()
    face_propagation_checks()
    codazzi_grid_checks()
    initial_slope_checks()
    smooth_graph_checks()
    higher_energy_checks()
    scalar_wave_checks()
    separate_observation_checks()
    canonical_checks()
    retarded_checks()
    normal_jacobi_checks()
    smooth_segment_checks()
    projected_potential_checks()
    ordinary_order_checks()
    trace_limit_checks()
    smooth_truncation_checks()
    continuous_extension_checks()
    distributional_comparison_checks()
    physical_trace_checks()
    physical_cone_checks()
    physical_flow_checks()
    interior_checks()
    local_graph_checks()
    square_sum_checks()
    general_comparison_checks()
    weighted_comparison_checks()
    second_datum_checks()
    documents()
    print("Scope: arithmetic and file consistency. Mathematical review is separate.")
