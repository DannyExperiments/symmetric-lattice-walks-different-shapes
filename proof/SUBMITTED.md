# Q4070: symmetric walks with identical returns and different shapes

## Source and result

Belmans, Galkin and Mukhopadhyay, *Can one hear the shape of a lattice
random walk?*, [arXiv v1, printed p. 18, Question 6.10](https://arxiv.org/pdf/2610.08348v1#page=18):

> Can one hear the shape of a symmetric lattice random walk?

No. For every integer r≥2 we construct 2^(r−1) walks on Z³ with identical
origin-return probabilities at every time, whose step polytopes are
pairwise not even affinely equivalent. All walks have uniform probabilities
on their distinct nonzero step vectors, are symmetric, and their support
generates Z³. They are also aperiodic. The r=2 case already gives one
six-vertex polytope and one twelve-vertex polytope.

## The walks

Use Laurent variables x,z for the first two coordinates, and y for height.
Write A* for the polynomial obtained by inverting x,z in A. Let

    T = conv{(0,0),(1,0),(0,1)}.
    P_j = 1 + x^(2^j) + z^(2^j)   for 0 ≤ j < r.
    A_e = product over j of P_j if e_j=+1, and P_j* if e_j=−1.
    W_e = (y A_e + y^(−1) A_e* + x + x^(−1)) / (2·3^r + 2).

Use all signs e with e_0=+1. Each monomial of A_e occurs once:
equality of two exponent vectors implies equality of the lowest digit
pairs by reducing modulo 2, since the three digit vectors (0,0),(1,0),
(0,1) remain distinct with either sign. Subtract those digits and divide
by 2, then repeat. There are exactly 3^r choices. Height ±1 separates the
two copies of the support and height zero contains only the two stated
steps. Thus W_e is uniform on nonzero distinct lattice vectors. It is
invariant under inversion of all three variables, hence symmetric.

The height-one steps include (0,0,1),(1,0,1),(0,1,1), in (x,z,y) coordinates.
Their generated group is Z³. There is a two-step return from symmetry and
a three-step return via (1,0,1),(0,0,−1),(−1,0,0). Their gcd is one.

## Return probabilities

The origin return at time m equals the constant term of W_e^m. First
take its y-constant term. In the multinomial expansion the yA_e and
y^(−1)A_e* factors must be selected equally often. The resulting
Laurent polynomial in x,z is

    1/(2·3^r+2)^m · sum_{j=0}^{floor(m/2)}
      [m!/(j! j! (m−2j)!)] (A_e A_e*)^j (x+x^(−1))^(m−2j).

But A_e A_e* = product_j P_j P_j*, independent of e. Thus already
the projected formal polynomial after taking the y-constant term is
the same for every sign pattern. Taking the x,z-constant term proves
equality at every m.

## Pairwise inequivalent step polytopes

Write a=sum_{e_j=+1}2^j and b=sum_{e_j=−1}2^j. Their sum S=2^r−1 is
fixed. The height-one face is aT−bT by the Minkowski-sum property of
support polytopes (with positive coefficients there is no cancellation).
The height-minus-one face is its negative. The convex hull of just
these two faces has section at height zero equal to
((aT−bT)−(aT−bT))/2=(S/2)(T−T). That section contains both (1,0)
and (−1,0), since S≥3. The two middle-height steps therefore add no
new points to the polytope.

For b=0 the top and bottom are triangles, and the full polytope has
six vertices. For a,b>0 the top and bottom each have six vertices:
the three outward normals of T and their negatives are all distinct;
exposure in any one of those six directions gives one edge in one
summand and a vertex in the other. In any other direction both
summands expose vertices. Thus the six edges come in three parallel
pairs, each with the ratio of longer to shorter length equal to
max(a,b)/min(a,b). The full polytope has twelve vertices: each vertex
at the top or bottom remains a vertex of its exposed height face,
and there are no vertices outside those two planes.

In the twelve-vertex case the two hexagons are the only facets
with six vertices. Indeed, any supporting functional not constant in
x,z exposes at most an edge on each height face, so its exposed face
has at most four vertices. An affine identification of two such
polytopes therefore maps one height hexagon onto one of the two
height hexagons of the other. It preserves ratios of lengths of
parallel segments, so the unordered pair {a,b} is recovered from
the common ratio and the fixed S. Every subset of powers of 2
has a different sum; exactly one sign pattern representing {a,b}
has e_0=+1 (since a is odd and b even). This proves pairwise affine
inequivalence, and in particular the real-linear inequivalence asked
in the source. The argument does not claim dimension 3 is minimal.

## Prior art and verification

- The [source itself, Eq. (47)–(48), p. 18](https://arxiv.org/pdf/2610.08348v1#page=18)
  already uses reciprocal-factor switching in one horizontal variable to
  give two symmetric walks **with the same shape** and different weights.
  That period identity is credited here, not presented as new. The step
  beyond that example is using two horizontal variables and sign choices on
  positive triangular factors to change the shape and classify the whole
  family, while keeping uniform probabilities and aperiodicity.
- The graph-walk examples in the source's Theorem 6.9 have distinct shapes
  but are not symmetric; they do not answer Question 6.10.
- The [arXiv record](https://arxiv.org/abs/2610.08348) has only v1.
  Searches for the paper title, the exact question, and symmetric
  distinct-shape walks via reciprocal Laurent factors did not find a
  subsequent answer or this construction. This is a scoped priority
  check, not certified priority or peer review.
- The analytic proof is for all r and times. The included exact integer
  replay verifies the finite construction, extreme slice polygons and
  small-step returns separately. No Lean formalization is claimed.
