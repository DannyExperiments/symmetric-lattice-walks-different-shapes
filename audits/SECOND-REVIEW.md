# Independent proof and source review of #130 / Q4070

**Verdict. High confidence.** The packet answers Belmans–Galkin–Mukhopadhyay Question 6.10 in fixed dimension three and proves its full stated family bound. The checked source defines shape by a bijective real-linear map of Newton polytopes and equality of periods by equality of all origin-return probabilities. The packet proves pairwise affine inequivalence under a stronger set of walk hypotheses. [Definitions 6.4, Proposition 6.3 and Question 6.10](https://arxiv.org/pdf/2610.08348v1#page=18)

## Checked slice diagram, first counterexample

| Height (h) | (e=(+,+)) | (e=(+,-)) |
| --- | --- | --- |
| (+1) | Triangle ((0,0),(3,0),(0,3)) | Hexagon ((-2,0),(0,-2),(1,-2),(1,0),(0,1),(-2,1)) |
| (0) | Steps ((1,0),(-1,0)), both in the hull's section | Same two steps in the same section |
| (-1) | Negatives of the top triangle vertices | Negatives of the top hexagon vertices |

The coordinate convention here is ((x,z,h)) with (h) the exponent of the variable (y). The top steps are exactly the nine independent choices of one digit from ({0,(1,0),(0,1)}) and one signed doubled digit. Convexifying gives (3T) and (T-2T) respectively. The section at zero height is ((3/2)(T-T)) in both. The six and twelve extreme points give the first separation without using the general edge-ratio argument.

## Algebra and support

For any fixed choice of signs, signed digit-pair expansions are injective: reducing both coordinates modulo 2 determines the first unsigned digit pair because the three options have distinct residues. Subtract its signed value and divide by two to apply the same reasoning to the remaining positions. Hence there are exactly (3^r) different top points; two layers of that size and the two distinct middle steps establish uniformity and absence of zero steps. Negating the complete exponent vector exchanges heights ±1 and the two middle steps. With (e_0=+), the three top steps ((0,0,1),(1,0,1),(0,1,1)) are present. Their differences and one original step generate the integer lattice. In particular the variance in every nonzero real direction is positive. A two-step return consists of a step and its negative and a three-step return uses ((1,0,1),(0,0,-1),(-1,0,0)), proving period one.

At time (m), an expanded monomial can return to height zero only if the two outer layers are used equally often. Pair their horizontal polynomials as (AA^*), which is unchanged by independently swapping each factor with its reciprocal. Summing over every possible number of outer pairs gives equal horizontal Laurent polynomials for the height-zero slice after (m) steps, with the same normalization for all signs. Hence their ((x,z)) constant terms, the origin-return probabilities, agree for every (m).

## Affine separation for all sign choices

Take (a) and (b) to be the positive and negative dyadic sums, with (S=a+b=2^r-1). Both outer layers are the exposed parallel end faces, since the two extra sites at height zero are already in the section
[
	frac12((aT-bT)-(aT-bT))=	frac S2(T-T).
]
For (b=0) they are triangles. For (a,b>0), the outward normal directions of (T) and (-T) are disjoint and collectively consist of three opposite pairs. In each of these directions one summand exposes an edge, the other a vertex. In all other directions both expose vertices. Thus the top hull has six edges, with one length-(a) and one length-(b) multiple of the corresponding triangle-edge length in each parallel pair. The upper and lower hexagons are the only facets with six vertices. In fact a supporting functional with a nonzero horizontal part restricts to a nonconstant functional on each end face and can therefore expose at most two vertices there. Its full contact set has at most four vertices. Consequently an affine equivalence must carry a hexagonal end face to such an end face and preserves the length ratios of parallel segments. Its common ratio (max(a,b)/min(a,b)), together with fixed total (S), determines the unordered pair. The parity condition (e_0=+) selects the member with (a) odd, and binary uniqueness determines the sign pattern. This yields exactly (2^{r-1}) inequivalent shapes at each fixed (r).

## Inherited method

The source's equations (47)–(48) use the same two-layer constant-term identity for examples whose supports share a square. Reciprocal switching of direct sums is also a classical homometric-set construction. The consequence verified here is changing the exposed faces of a symmetric aperiodic walk while preserving all periods, with an affine invariant separating the family. The proof does not establish minimal dimension. [Source equations](https://arxiv.org/pdf/2610.08348v1#page=18) · [Averkov–Langfeld](https://arxiv.org/abs/1412.7676)
