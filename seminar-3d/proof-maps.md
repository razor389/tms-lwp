# Six maps of the endpoint argument

These Mermaid diagrams are the source for the flowcharts in the [lecture notes](seminar.html). A solid arrow means that the next step uses the preceding output. Where several arrows enter a box, all those inputs matter. Section numbers refer to the [review draft](../tex/endpoint.html). In the offline reader, follow a box to the discussion in the notes.

## The proof on a smooth graph

The short-interval estimates begin with a given solution. The uniform bound in Proposition 5.1 is an output of this part of the argument.

```mermaid
flowchart TD
    %% map route
    %% link input = The plane underneath the oscillation
    %% link phase = The vertical correction
    %% link wave = How many directions have nearly equal phases?
    %% link frame = Why repeated projection saves a derivative
    %% link avg = A convolution that moves with the frame
    %% link compare = Choosing a scalar wave at one good time
    %% link mass = Measure the cost of an interval before counting it
    %% link prior = The two traces at the midpoint
    %% link smooth = A common interval for smooth solutions
    %% link rough = One solution and two solutions
    input["§2 · Given smooth graph<br/>Normalize a tangent plane"]
    input --> phase["§3 · Coarse rays<br/>Correct the phase"]:::wave
    input --> frame["§5 · Project a frame<br/>Control divergence and curl"]:::geo
    phase --> wave["§§3–4 · Scalar waves<br/>Data, wave error, dispersion"]:::wave
    frame --> avg["§6 · Chord averages<br/>Recover a spatial trace"]:::geo
    wave --> compare["§7 · Compare with a wave gradient<br/>Spatial output estimates (7.10)"]:::result
    avg --> compare
    compare --> mass["§8 · Sum time intervals<br/>Bound the integrated norm (8.2)"]
    mass --> prior["§8 · Return to initial energy (8.5)<br/>Conclude Proposition 5.1"]:::result
    prior --> smooth["§9 · Common smooth lifespan<br/>Higher energy estimates"]
    smooth --> rough["§§10–13 · Comparison, strong limits,<br/>uniqueness and localization"]:::result
    classDef wave fill:#e4f1ed,stroke:#006855,color:#14463c
    classDef geo fill:#fff0e4,stroke:#aa4825,color:#71351e
    classDef result fill:#19394a,stroke:#19394a,color:#fff
```

## The two parts of the ambient commutator

The tangential part supplies an algebraic curvature identity. The normal part becomes a differential identity for the second fundamental form. The trace condition enters separately.

```mermaid
flowchart TD
    %% map gauss
    %% link flat = How flat space produces curvature
    %% link gauss = How flat space produces curvature
    %% link cost = Working backwards from the energy
    %% link cod = How flat space produces curvature
    %% link trace = Which curvature?
    %% link div = What it means for a form to resemble a wave
    %% link curl = What it means for a form to resemble a wave
    flat["Ambient derivatives commute"]
    flat --> gauss["Tangential part · Gauss<br/>Curvature is a minor of Θ"]:::geo
    flat --> cod["Normal part · Codazzi<br/>Covariant derivative<br/>of Θ is symmetric"]:::geo
    trace["Minimality<br/>The trace vanishes"]:::wave
    gauss --> cost["Commuted equations<br/>Cubic sources (9.17)"]:::result
    cod --> curl["Curl of a column<br/>Only frame errors"]:::result
    cod --> div["Divergence of a column<br/>Only frame errors"]:::result
    trace --> div
    classDef wave fill:#e4f1ed,stroke:#006855,color:#14463c
    classDef geo fill:#fff0e4,stroke:#aa4825,color:#71351e
    classDef result fill:#19394a,stroke:#19394a,color:#fff
```

## What the scalar construction must deliver

The corrected eikonal identity and the operator bound have distinct jobs. In particular, small pointwise defects need the paired operator bounds before they give a small integrated wave error.

```mermaid
flowchart TD
    %% map optics
    %% link root = Rays, separation and the inverse map
    %% link fixed = The first operator estimate worth reproducing
    %% link defect = The vertical correction
    %% link area = How many directions have nearly equal phases?
    %% link data = The first operator estimate worth reproducing
    %% link residual = The first operator estimate worth reproducing
    %% link disp = How many directions have nearly equal phases?
    %% link goal = Choosing a scalar wave at one good time
    root["Coarse rays and corrected phase (3.4)"]
    root --> defect["Two scalar defects<br/>(3.18)"]:::geo
    root --> fixed["Fixed-time operators<br/>(3.20) and (3.21)"]:::wave
    root --> area["Angular area<br/>(4.3)"]:::geo
    defect --> residual["Integrated wave error<br/>(3.6)"]:::wave
    fixed --> residual
    fixed --> data["Full trace control<br/>(3.7)"]:::wave
    fixed --> disp["Spacetime bounds<br/>(4.2)"]:::wave
    area --> disp
    data --> goal["Compare at the time chosen by the curl<br/>Use the current on both sides of that time"]:::result
    residual --> goal
    disp --> goal
    classDef wave fill:#e4f1ed,stroke:#006855,color:#14463c
    classDef geo fill:#fff0e4,stroke:#aa4825,color:#71351e
    classDef result fill:#19394a,stroke:#19394a,color:#fff
```

## The spatial output estimate

The point of the recovery and commutator estimates is to make the remaining average accessible to scalar waves. This diagram suppresses the small variable-profile terms in (7.8), which are absorbed with the comparison error.

```mermaid
flowchart TD
    %% map transfer
    %% link start = What is being localized?
    %% link chord = A convolution that moves with the frame
    %% link test = Recovering a trace from an average
    %% link main = Choosing a scalar wave at one good time
    %% link error = Recovering a trace from an average
    %% link wave = Choosing a scalar wave at one good time
    %% link diff = Choosing a scalar wave at one good time
    %% link done = Where the three quarters of a derivative enter
    start["One-form on a time interval<br/>Energy and forcing on the whole interval"]
    start --> chord["Projected chord (6.4)<br/>Commute the frame"]:::geo
    start --> test["Frozen wave test (6.9)<br/>Recover spatial convolution"]:::geo
    chord --> main["Main averaged form<br/>Choose data using the curl"]
    test --> main
    test --> error["Recovery error<br/>Project and apply Bernstein"]
    main --> wave["Wave gradient<br/>Use dispersion (4.2)"]:::wave
    main --> diff["Difference from the wave<br/>Use energy and absorb"]:::wave
    wave --> done["Spatial output (7.1)<br/>Apply to the frame components for (7.10)"]:::result
    diff --> done
    error --> done
    classDef wave fill:#e4f1ed,stroke:#006855,color:#14463c
    classDef geo fill:#fff0e4,stroke:#aa4825,color:#71351e
    classDef result fill:#19394a,stroke:#19394a,color:#fff
```

## Closing the two estimates

The assumed smallness on a smooth interval allows both branches to start. The first absorption estimates the integrated slope in terms of that assumed size. The second replaces the assumed size by the size of the initial slope.

```mermaid
flowchart TD
    %% map energy
    %% link trial = An energy norm and an integrated norm
    %% link bounds = Where the three quarters of a derivative enter
    %% link count = Measure the cost of an interval before counting it
    %% link first = Integrated control on a smooth interval
    %% link traces = The two traces at the midpoint
    %% link source = A convolution that moves with the frame
    %% link second = The two traces at the midpoint
    %% link finish = A common interval for smooth solutions
    trial["Given smooth solution<br/>Small slope size ε on J"]
    trial --> bounds["Spatial output (7.10)<br/>On each short interval"]:::wave
    bounds --> count["Count by integrated mass<br/>Sum in frequency (8.1)"]:::wave
    count --> first["First absorption (8.2)<br/>Slope integral at most C ε²"]:::result
    trial --> traces["Thin averages (6.8)<br/>Two midpoint traces"]:::geo
    trial --> source["Commute the averages<br/>Bound the forcing (6.5)"]:::geo
    source --> second["Second absorption (8.5)<br/>Only initial size and a quadratic error remain"]:::result
    traces --> second
    first --> second
    second --> finish["Proposition 5.1 and first exit<br/>Control by the initial slope"]:::wave
    classDef wave fill:#e4f1ed,stroke:#006855,color:#14463c
    classDef geo fill:#fff0e4,stroke:#aa4825,color:#71351e
    classDef result fill:#19394a,stroke:#19394a,color:#fff
```

## Construction, comparison and uniqueness

Smooth solutions can be restarted by smooth uniqueness. Approximation transfers this identity to the constructed continuous flow before one compares it with an arbitrary distributional solution.

```mermaid
flowchart TD
    %% map cauchy
    %% link bound = A common interval for smooth solutions
    %% link diff = One solution and two solutions
    %% link high = How a low norm controls a strong limit
    %% link cutoff = How a low norm controls a strong limit
    %% link restart = Uniqueness by moving the restart time
    %% link tangent = Uniqueness by moving the restart time
    %% link agree = Uniqueness by moving the restart time
    %% link local = From one plane to all bounded data
    %% link finish = From one plane to all bounded data
    bound["§9 · Smooth family on one interval"]
    bound --> high["High norms<br/>Each solution separately"]:::geo
    bound --> diff["§10 · Cone estimate<br/>Pairs in low energy"]:::geo
    high --> cutoff["§11 · Sum cutoff differences (11.3)<br/>Construct a continuous flow near a plane"]:::result
    diff --> cutoff
    cutoff --> restart["§12 · Restart (12.2)<br/>By strong approximation"]:::wave
    tangent["§12 · Competitor<br/>Momentum gives a tangent"]:::wave
    restart --> agree["Agreement on cones<br/>One-sided comparison (12.3)"]:::result
    tangent --> agree
    local["§13 · Subtract a plane<br/>Solve in each cell"]:::geo
    local --> finish["§13 · Identify overlaps and sum<br/>Theorem 1.1 for bounded data"]:::result
    agree --> finish
    cutoff --> local
    classDef wave fill:#e4f1ed,stroke:#006855,color:#14463c
    classDef geo fill:#fff0e4,stroke:#aa4825,color:#71351e
    classDef result fill:#19394a,stroke:#19394a,color:#fff
```
