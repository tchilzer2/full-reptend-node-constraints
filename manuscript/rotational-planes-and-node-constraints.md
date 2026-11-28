# Rotational Planes and Deterministic Node Constraints

Definitions, proofs, exact constructions and limits

Thomas Michael Chilzer Jr.

Independent researcher

10 November 2026

Research manuscript and computational record. Not peer reviewed.


## 1. Scope and notation

A decimal plane is defined here for a prime p greater than 5 for which the multiplicative order of 10 modulo p is L(p)=p-1. Such a prime is called full reptend in base 10. The phrase rotational plane is a project-specific name for this finite modular orbit, not a claim about a physical plane.

At integral tick t and fixed local offset d(p), define r(p,t)=10^(t+d(p)) mod p, taking the representative in {1,...,p-1}. Define the Explorer reading s(p,t)=p+r(p,t). A Hit occurs when s(p,t) is divisible by 3. On a Hit, the class bit b(p,t) is 1 when s(p,t) is divisible by 6 and is 0 otherwise. An Explorer-nine observation is the distinct predicate 9 divides s(p,t).

A node is a finite specified roster of these planes, retained only at ticks when every plane is a Hit. Its joint period is T=lcm(p-1). A full state means the complete tuple of remainders or an equivalent global phase; a class word is only the projected bit tuple. Multiple phases can project to the same class word. Unless stated otherwise, individual plane offsets are zero. When whole-node offsets are used, the local phase is global tick plus node offset modulo that node period.

All exact numbers in Sections 5-10 are finite construction records drawn from the corresponding archived reports and verification JSON files. The proofs in Sections 2-4 do not depend on a finite prime search. The companion evidence paper separates source compression from savings in representing internal node states.


## 2. Long division, rotation and complementary halves

Long division has the exact recurrence 10r = p a + r_next, where a=floor(10r/p) is a decimal digit and r_next=10r mod p. Thus advancing one tick shifts the recurring reciprocal digits. The rotated length-L block, interpreted as an integer, is B=(10^L-1)r/p. Its repeating decimal equals r/p exactly; B/10^L is only its finite truncation.

Proposition 1 (half-turn). If L=p-1 and h=L/2, then 10^h is congruent to -1 modulo p. Proof: 10^h has order 2 because 10 has order L. In the field modulo an odd prime, the only element of order 2 is -1. Therefore r(t+h)=p-r(t).

Write the length-L block as A*10^h+C. The complementary half-block identity is A+C=10^h-1, the classical Midy phenomenon. Substitution into the block formula gives pA=(10^h+1)r-p. This algebra connects a statement about decimal halves to a statement about the remainder.

If m divides 10^h-1 and is coprime to p, both A and C are divisible by m exactly when 2r is congruent to p modulo m. For m=3 this is equivalent to 3 dividing p+r, the Hit predicate. For m=9 this is a different condition from Explorer-nine, which tests p+r itself. A paper must identify which nine-condition it uses; their names do not make them interchangeable.

These identities belong in the established literature on periodic decimals and Midy properties. The NOS contribution to be assessed is the particular filtering, linking, constructions and possible source application, rather than the general complementary-half identity.


## 3. A symmetry theorem and its consequence

Theorem 2 (no singleton under Hit-only filtering). For a nonempty node of full-reptend odd primes, with any fixed offsets, each admissible tick t has a distinct admissible partner t+T/2 modulo T. Their class words differ in at least one position.

Proof. Let v2(n) be the exponent of 2 dividing n. At least one local period p-1 has maximal v2 among the roster. For those maximal periods, T/(p-1) is odd, so a shift T/2 is congruent to (p-1)/2 modulo p-1. For all other local periods it is congruent to zero. Thus some planes undergo a half-turn and the others are unchanged.

On a half-turned plane the two Explorer readings are p+r and 2p-r, whose sum is 3p. If one reading is divisible by 3 then so is the other. Their quotients by 3 sum to p, which is odd. Exactly one quotient is even, so exactly one reading is divisible by 6. Therefore every plane remains a Hit and at least one class bit flips. The partner tick is distinct because T is positive and even. Fixed offsets do not affect the argument.

Corollary. Adding more planes under this same filter cannot yield a nonempty one-state node. Two states are an attainable minimum, not an empirical accident of eleven planes. The theorem does not rule out selecting a state through an extra observation; that observation must be available to a decoder or its cost must be transmitted.

For two planes whose periods have unequal v2, the half-joint-period shift flips only the maximal-v2 class. It pairs matching and mixed states. This explains a broad balance law; finite search is still needed for particular equal-v2 exceptional pairs.


## 4. Exact composition and finite verification

Two local phases a modulo m and b modulo n can coexist if and only if a and b agree modulo gcd(m,n). A compatible pair merges to one residue modulo lcm(m,n) through the generalized Chinese remainder theorem. Repeated merging enumerates compatible node phases without iterating every tick of a huge least-common-multiple period.

A candidate plane can be checked by a phase coset. If the previous node fixes a modulo g=gcd(T,p-1), candidate remainders are 10^a*(10^g)^j modulo p. Finding an explicit witness for every required outcome proves full support for that query. Failure to find an outcome proves absence only after exhausting the relevant orbit; an early-exit witness method cannot establish a missing outcome.

A canonical phase modulo T is not an unbounded epoch. Integer cycle counters or a normalized accumulation state require an additional definition. Likewise, a two-word class alphabet need not imply only two full phases. Every certificate should state which object is counted.

Full-reptend eligibility can be checked by factoring p-1 and requiring pow(10,(p-1)/q,p) != 1 for every prime factor q, together with primality. An independent verifier should regenerate Hit phases for manageable component periods, CRT-merge them, and compare exact ticks, class words and Explorer readings. The dossier includes an additional small arithmetic checker; it is explicitly narrower than the archived exhaustive searches.


## 5. Early constraints and the first million-plane study

Finite search | Recorded result

First 1,001 full-reptend primes; largest 23,687 | 11,000,688 local phases; 500,500 unordered zero-offset pairs. Only (7,19) is always mixed.

Pair offsets in that roster | 5,652,416 inequivalent cases. For (7,19): offsets 0,4 mixed; 1,3 matching; 2,5 empty.

Adding one plane to (7,19) | Among 999 candidates only 109 selects its orientation.

Adding to (7,19,109) | Among 998 candidates only 17,29,61 restrict the tested class relationship.

First million full-reptend primes | Roster ends at 44,201,869. Five-base addition scan: 4,999,981 candidates.

Other bounded searches | 3,601,014 anchored pair-offset cases; 110,596 nested-period pairs with multipliers 2 through 16.

The pair (7,19) has joint Hit ticks 2,8,11,17 modulo 18, with opposite class bits. The triple (7,19,109) has only class words 100 and 101: the first pair orientation is fixed while the third class varies. The quartet (7,17,29,109) has period 3,024 and 24 joint Hits, all mixed; every three-plane subset has a unanimous witness.

The million-plane report records 217 exceptional base/candidate rows, with largest exceptional prime 178,417 (roster index 6,073). The assertion that later candidates have full support applies to those five fixed bases and their specified readouts. It is not a universal assertion about every combination of primes or every possible observable. See NOS-Million-Plane-Research.md and its archived verification and witness tables.


## 6. Six-plane relay and selecting its phases

For the ordered roster S=(7,19,109,17,29,61), T=15,120. The following four full phases project to two class words. The Explorer-nine observation on 109 distinguishes a different partition from the class on 17.

Tick | Class word | b(17) | Explorer-nine(109)

1,457 | 100001 | 0 | 1

6,497 | 100001 | 0 | 0

9,017 | 100101 | 1 | 1

14,057 | 100101 | 1 | 0

Adding 379 or 433 preserves the first and third original phases; adding 811 preserves the second and fourth. Adding 97 preserves 1,457 and 6,497 but yields four full phases over its larger period; 577 preserves 9,017 and 14,057, also with multiple full phases. This is an example of the distinction between an original-phase selection and a full-phase count.

No single addition from the tested million-prime roster selects just one original S phase. Two additions do: (97,379) selects original phase 1,457, (97,811) selects 6,497, (577,379) selects 9,017, and (577,811) selects 14,057. Their periods are 30,240; 90,720; 60,480; and 181,440, respectively. Each remains paired by Theorem 2.

Further relations include b(113)=b(17), b(337)=1-b(17), and Explorer-nine(541)=1-Explorer-nine(109) in the tested construction. These extra readings are redundant coordinates; they must not be counted as independent saved bits. See NOS-Larger-Linked-Builds.md and NOS-Residual-Research.md.


## 7. The three eleven-plane cores

The following rosters use the exact order in the archived Three-Node-Verification.json. Binary strings below refer to that order, with 1 meaning divisibility of the Explorer by 6.

Core | Ordered primes

7-based | 7, 19, 109, 17, 29, 61, 97, 379, 3137, 7057, 1153

17-based | 17, 113, 337, 193, 2017, 257, 433, 541, 1297, 487, 4051

Separate 23-based | 23, 229, 571, 181, 2971, 11287, 1621, 1783, 30781, 26731, 46171

Core / period | Two ticks | Two class words

7 / 846,720 | 107,297; 530,657 | 10000110111; 10000110110

17 / 10,886,400 | 3,667,177; 9,110,377 | 10111111111; 10111011111

23 / 1,015,740 | 161,512; 669,382 | 00100011001; 01110001101

The 7 core varies only at 1153; the 17 core varies only at 257. In the separate 23 core four bit positions vary together. One orientation bit determines those four bits, but the phrase four predictable bits describes a constrained internal alphabet, not four free bits saved on every external source character.

Eleven is a construction size, not a universal node constant. Removing the prime 23 from its named core preserves the same two states and period; the 23 label records the search lineage. The archived build history also describes removal of 419 from an earlier twelve-plane construction. Minimality must be stated for a particular roster, filter and search scope.


## 8. Coupled cores and fourteen-plane extensions

Use whole-node offsets (0,52,040,1,835) for the 7-, 17- and separate 23-based cores. Their compatible joint period is 15,926,803,200. Exactly two global ticks are recorded: 7,596,879,137 and 15,560,280,737. Both fix the 7-core and 23-core orientation while the 17-core orientation varies. The same three cores with zero offsets have no compatible joint state.

The 7 core can be extended by (257,2113,2483713), the 17 core by (86017,1990657,147457), and the separate 23 core by (30097,16417,1217).

Extension | Period | Two ticks / varying plane

7-based fourteen | 37,255,680 | 17,888,417; 36,516,257 / 2483713

17-based fourteen | 696,729,600 | 166,963,177; 515,327,977 / 147457

23-based fourteen | 16,251,840 | 7,271,692; 15,397,612 / 1217

Whole-node offsets (0,52,040,312,875) couple the fourteen-plane extensions at period 1,019,315,404,800. The two global ticks are 161,111,448,737 and 670,769,151,137. The separating observation is the class on 147457 in the shifted 17-based extension. Again, zero offsets give no joint state.

Independently choosing one of two states in each node gives eight triples. The specified coupling permits two. A direct fixed-width description therefore changes from three rank bits to one, conditional on the coupling and all setup being known. This is a genuine finite alphabet constraint. Charging arbitrary source-specific offsets or mappings can consume or exceed those two bits.


## 9. Smaller builds and bounds on interpretation

Seven-plane construction | Period | Two ticks

7,19,109,17,29,97,379 | 6,048 | 1,457; 4,481

17,113,337,193,2017,433,1297 | 36,288 | 2,089; 20,233

23,17,113,337,193,2017,2113 | 44,352 | 2,089; 24,265

The third seven-plane construction shares six planes with the 17-based lineage; it is not the separate 23-based eleven-plane core. With offsets (0,632,632), the three seven-plane builds have joint period 399,168 and ticks 1,457 and 201,041. There are 21 listed positions but only 15 distinct primes. Independence must not be inferred by counting repeated positions.

Bounded subset searches in the archived seven-plane study tested 210 anchored seven-plane subsets in each eleven-plane core. The 7 and 17 cores each supplied three two-state anchored subsets; the separate 23 core supplied none, with best count 124. Testing 1,716 anchored seven-subsets in its fourteen-plane extension also found none with two states. These are finite exclusions, not nonexistence theorems.

The 17-based build begins with (17,113,337), period 336, and 18 phases covering six nonunanimous class words. Subsequent filtered constructions reach two states at five planes and then move through larger periods. Intermediate growth does not supply a universal per-plane information gain. See NOS-17-Node-Research.md, NOS-Three-Nodes-11-and-14.md and NOS-Seven-Plane-Completion.md.


## 10. Accumulation, carries and the special terminal rotation

Decimal exponent rotation and additive accumulation are different clocks. In the additive clock, n increments by one and divmod(n,p) returns a whole-cycle count q and remainder a. Thus 8/7=1+1/7 exactly: the integer part records one completed additive cycle. The display 1.142857 is a six-place approximation to 1.142857142857..., not the exact rational value.

Adding eight finite strings 0.142857 gives 1.142856. This difference is essential when interpreting a final all-nine value. For a full length-L repeating block, truncation differs from the exact rational by r/(p*10^L). The all-nine string 0.999... with finitely many digits is below 1; the infinite recurring value equals 1. A STOP convention must specify whether it records a terminal display, an exact rational completion, an additive carry or a decimal-orbit event.

For a fixed six-digit 1/7 truncation, the discrepancy after multiplying by 7 is 10^-6, and accumulating k such cycle discrepancies gives k*10^-6 under that operation. An early conceptual coefficient of 0.000002 belongs to a different asserted operation and is not interchangeable with this calculation. The residual audit documents the distinction.

A separate ledger can accumulate decimal remainders: S(t)=sum of r(j) for 0<=j<t with r(0)=1. Since r(j+1)=10r(j) mod p, telescoping gives 9S(t)=r(t)-1 mod p. Across one full orbit the remainders are a permutation of 1,...,p-1, so their sum is p(p-1)/2. For p=7 the sequence 1,3,2,6,4,5 sums to 21. Normalized carries floor(S/p) can be logged, but they are derived clock information if the decoder already reconstructs that same clock.


## 11. Which clock guarantees survive a change of model?

In an additive plane r=n mod p, the remainder zero is now possible. A positive multiple of p is an exact additive STOP. Simultaneous zero-offset STOP for distinct primes occurs at their product, rather than at the least common multiple of decimal orbit lengths. A synchronized terminal event may therefore be far rarer than a local terminal display.

More fundamentally, the sparse decimal Hit alphabet does not carry over to additive remainders. For p=1 mod 6, remainders 2 and 5 are Hits with opposite classes. For p=5 mod 6, remainders 4 and 1 do the same. The ordinary CRT then realizes any selected class combination for distinct primes at an additive time. Thus an eleven-prime additive Hit system can support all 2^11 class combinations. It cannot inherit the decimal two-state constraint without further restrictions.

For zero-offset additive completion across the 32 distinct primes in the eleven-plane cores, the previous audit reports a product approximately 1.872455674596659*10^87. The decimal whole-node offsets also need not be consistent as additive congruences: shared prime 17 encounters incompatible residue conditions for offset 0 versus 52,040. A different normalized clock remains a separate proposal, requiring its own definitions and proof.

A byte-update recurrence r_next=(256r+byte) mod p is another model again. Because 256=16^2, pure multiplication by 256 cannot traverse the full nonzero multiplicative group of an odd prime. Extra coset identity and the possible zero state matter. Decimal full-reptend guarantees cannot simply be assigned to byte-history residues.

A guaranteed internal coincidence pays a source bit only when it resolves a source choice that the decoder would otherwise have to read, under a specified reversible mapping. Counting a special rotation alone does not quantify source savings.


## 12. Other explored relationships and information accounting

The wave/reversal audit found that the reversed six-digit block 758241 represents 758241/999999=69/91. Adding 1/7 gives 82/91, leaving a gap 9/91. Accumulating that gap first crosses an integer at the eleventh step; at thirteen steps it equals 9/7. These exact arithmetic statements should be separated from proposed wave or physical interpretations.

The coordinate experiment built 256 distinct CRT coordinates using six added planes, including 23,47,59,167,179,263, over period 107,351,892,481,680. An injective representation of 256 source values still requires eight bits in a fixed-length universal choice unless a known restriction removes some values. Rich internal coordinates are not by themselves compression.

The linked-build study records 13,999,871 addition tests across fourteen named bases and 1,214 independent exception checks. Examples extend the 7-based core through 257,3137,491,7057 and 1153. These establish reproducible ways to restrict modular states; the original construction tables are preserved rather than silently generalized to arbitrary source alphabets.

A legal set of M outcomes can be ranked in ceil(log2(M)) fixed bits. This is enumerative representation, a standard coding principle, and needs no learned probabilities. Total cost must also include legal-set choice, offsets, masks, profile identifiers, exceptions, tails, padding and framing. If a mask is selected after seeing an unknown source field, the decoder must receive or independently derive that mask.

The central unresolved issue is the causal source-to-node rule. A useful proposal names the already-decoded observation, the upcoming source field, the exact permitted set supplied by the node, and the exception path. The exactness of a node relation guarantees correctness inside its alphabet, not membership of arbitrary external text in that alphabet.


## 13. Relation to prior work and limitations

Periodic decimal rotation and complementary block sums are established number theory. Joseph Lewittes, Midy's Theorem for Periodic Decimals (2006), arXiv:math/0605182, treats periodic-decimal block-sum properties. John H. Castillo, Gilberto Garcia-Pulgarin and Juan Miguel Velasquez-Soto, Structure of associated sets to Midy's Property, arXiv:1110.3308 (2011; revised 2012), studies associated arithmetic sets. These works provide context, not verification of the NOS node rosters.

Thomas M. Cover, Enumerative Source Encoding, IEEE Transactions on Information Theory 19(1), 73-77 (1973), gives established context for ranking constrained source sets. The present manuscripts do not claim that enumerating a finite alphabet is a new coding method. The candidate contribution is the verified family of particular modular constraints and any future demonstrated application to source decisions.

Research priorities are: independently verify the construction certificates; determine equivalence or distinction from known modular constraint constructions; investigate a concrete causal source binding; and test complete reversible archives against matched disabled and simple structural controls. Additional plane counts alone do not resolve the source-binding problem.

Sources: https://arxiv.org/abs/math/0605182 ; https://arxiv.org/abs/1110.3308 ; https://isl.stanford.edu/~cover/papers/transIT/0073cove.pdf . Local provenance: all NOS reports named in this manuscript are preserved in Evidence Archive.zip and indexed in source-manifest.csv. No assertion of independent peer review or exhaustive literature priority is made.