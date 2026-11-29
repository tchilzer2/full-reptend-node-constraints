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


## 14. Structure of the recorded nodes, relation to earlier work, and open problems

Added 28 November 2026. Every number in this section is printed and checked by `verify/check_structure.py`
(standard library, about two seconds) and `verify/search_small_nodes.py` (about one minute). Offsets are zero
throughout this section. N(R) is the number of admissible ticks of roster R modulo T(R) = lcm(p-1).

### 14.1 The Hit and the class bit read directly from the digits

Proposition 14.1 (digit form). Let S_t be the sum of the first t digits of the repeating block of 1/p, and d_t the
t-th digit. Then tick t is a Hit exactly when S_t is congruent to p+1 modulo 3. On a Hit, the class bit is 1
exactly when d_t is odd.

Proof. Long division gives 10^t = p*q_t + r_t, where q_t is the integer formed by the first t digits. Since 10 is
congruent to 1 modulo 3, q_t is congruent to S_t and 10^t to 1. A Hit means r_t is congruent to -p, so
1 = p*(q_t - 1) modulo 3, and since p*p is congruent to 1, q_t is congruent to p+1. For the class bit: 10^t is
even, so q_t + r_t is even, and q_t has the parity of its last digit d_t. On a Hit, p + r_t is divisible by 6
exactly when r_t is odd (p is odd), so exactly when d_t is odd.

Check. The script tests all 255,602 ticks of the 175 full-reptend primes below 3,000. Example, 1/7 = 0.142857...:
the prefix sums are 1, 5, 7, 15, 20, 27. The ones congruent to 2 (= 7+1 modulo 3) are at t = 2 and t = 5, which are
the two Hit ticks of plane 7. The digits there are 4 (even, class 0) and 5 (odd, class 1).

The ingredients are classical: casting out threes and the long-division identity. This is exactly how 3, 6 and 9
enter the construction: as congruences that hold because 10 is congruent to 1 modulo 3 and modulo 9. In another
base b, the Hit part holds whenever b is congruent to 1 modulo 3, and the class part whenever b is even.

### 14.2 One plane

Proposition 14.2. Plane p has (p-1)/3 Hit ticks per period if p is congruent to 1 modulo 3, and (p+1)/3 otherwise.
Proof: t -> 10^t mod p runs through 1, ..., p-1 once, so the count is the number of multiples of 3 between p+1 and
2p-1. The script checks this for all 175 primes above. Plane 7 is the only plane with exactly two Hit ticks, so {7}
alone already has N = 2. This matters for 14.5.

### 14.3 Joint counts compared with the independence estimate

If the planes behaved independently, a roster would have about T * prod(h_p/(p-1)) admissible ticks, where h_p is
the per-plane count from 14.2.

Roster | planes | T | independence estimate | observed N
---|---|---|---|---
(7, 19, 109, 17, 29, 61) | 6 | 15,120 | 25.00 | 4
(7, 19, 109, 17, 29, 97, 379) | 7 | 6,048 | 3.33 | 2
7-based core | 11 | 846,720 | 5.76 | 2
17-based core | 11 | 10,886,400 | 70.92 | 2
23-based core | 11 | 1,015,740 | 6.26 | 2
7-based extension | 14 | 37,255,680 | 9.47 | 2
17-based extension | 14 | 696,729,600 | 168.11 | 2
23-based extension | 14 | 16,251,840 | 3.71 | 2

In every case the observed count is below the estimate, by factors from about 1.9 to about 84. The estimate would be
exact if the periods p-1 were pairwise coprime (Chinese remainder theorem). Here every p-1 is even and most share
factors of 3, so the planes are correlated. The exact count is given by the standard finite Fourier expansion

N(R) = T * sum over all (k_p) with sum_p k_p/(p-1) an integer, of prod_p F_p(k_p),

where F_p is the normalized discrete Fourier transform of plane p's Hit indicator. The all-zero term is the
independence estimate. Theorem 2 accounts for part of the remaining terms. Explaining the size of the gap for these
rosters is open (14.7).

### 14.4 Every plane's period divides the joint period

In all three 11-plane cores, T is smooth and every p-1 divides T:

- 7-based core: T = 846,720 = 2^7 * 3^3 * 5 * 7^2.
- 17-based core: T = 10,886,400 = 2^8 * 3^5 * 5^2 * 7.
- 23-based core: T = 1,015,740 = 2^2 * 3^5 * 5 * 11 * 19.

So the planes that can join a core without changing its period are exactly the full-reptend primes p with (p-1)
dividing T. There are 22 such primes for the 7-based core, 30 for the 17-based core and 19 for the 23-based core,
and each core uses 11 of them. For the 7-based core the 22 are 7, 17, 19, 29, 61, 97, 109, 113, 181, 193, 337, 379,
433, 491, 541, 577, 1153, 2017, 3137, 7057, 8821 and 84673.

Each of the other 11 was added to the 7-based core on its own:

- 113, 337, 433, 541, 2017 and 8821 each leave the two ticks 107,297 and 530,657 unchanged.
- 181, 193, 491, 577 and 84673 each leave no admissible tick.

All six compatible planes together still leave exactly those two ticks. So there is a 17-plane two-state node at
the same period. All 22 together leave none. A plane that keeps the same two ticks is consistent with the core but
adds no further restriction.

The recorded 14-plane extensions enlarge the period: by 2^2 * 11 for the 7-based core, by 2^6 for the 17-based core
and by 2^4 for the 23-based core. So at a fixed period, the size of a node is bounded by its candidate list, and a
larger node needs a larger period. Within that limit, which candidates are compatible is not yet predicted.

### 14.5 Minimal two-state rosters

Because {7} alone has N = 2 (14.2), "a node resolves when N = 2" does not by itself explain why the recorded
constructions use 7 or more planes. A sharper notion: call R minimally resolving if N(R) = 2 and removing any one
plane leaves N > 2.

Removing each plane in turn shows that none of the recorded 7-plane and 11-plane cores is minimally resolving:

- (7, 19, 109, 17, 29, 97, 379): removing 97 still leaves 2.
- 7-based core: removing 7, 61 or 1153 still leaves 2.
- 17-based core: removing 257, 487 or 4051 still leaves 2.
- 23-based core: removing 23 still leaves 2.

Removing planes one at a time while N stays 2 reduces the cores to these minimally resolving rosters:

- 8 planes from the 7-based core: 19, 109, 17, 29, 97, 379, 3137, 7057 (T = 84,672).
- 5 planes from the 17-based core: 17, 113, 337, 193, 2017 (T = 4,032).
- 10 planes from the 23-based core: the core without 23 (T = 1,015,740).

These results depend on the removal order, so smaller minimal sub-rosters may exist.

An exhaustive search covered the 28 full-reptend primes between 11 and 400 (excluding 7) and all rosters with T at
most 2,000,000. It found no two-state roster of 2 or 3 planes, and exactly one of 4 planes: (17, 19, 97, 193), with
T = 576 and admissible ticks 204 and 492. These ticks are T/2 apart, as Theorem 2 requires, and the roster is
minimally resolving.

A wider check with no limit on the period (`verify/check_small_rosters.py`, plane 7 excluded) gives:

- **Pairs.** All 15,051 pairs of full-reptend primes below 3,000 have at least 8 admissible ticks. The minimum, 8,
  occurs only at (17, 97). No pair is empty.
- **Triples.** All 171,700 triples of full-reptend primes below 1,700 have at least 4 admissible ticks. The
  minimum, 4, occurs only at (17, 97, 193) and (19, 61, 181).

Conjecture 14.3. No roster of two or three full-reptend primes other than 7 has exactly two admissible ticks. So
4 is the smallest number of planes in a two-state node, other than the single plane {7}.

Where a proof is hard. Take the pair case with q - 1 = 2(p - 1), for example (97, 193). Then 10^(p-1) is
congruent to -1 modulo q, and the joint count is exactly twice the number of Hit ticks c of plane p for which
10^c mod q is a Hit of plane q. A two-state pair would need exactly one such c among about p/3 candidates. In
the 17 such pairs below 20,000, the share of plane p's Hits that land on Hits of plane q is never below 0.30,
close to the 1/3 that equidistribution predicts. A proof for all p needs a uniform bound showing that the
remainders of one prime are evenly spread with respect to a mod-3 condition coming from another prime. That is a
mixed exponential-sum problem, of the kind studied for multiplicative orders and Lehmer-type questions
(Shparlinski and others). The available bounds do not cover the smallest cosets, so the general case is open.

### 14.6 Relation to earlier work

Item | Status
---|---
Full-reptend primes, cyclic numbers, period p-1 | Classical (OEIS A001913; Artin's conjecture, proved by Hooley in 1967 assuming the generalized Riemann hypothesis)
Complementary halves sum to 99...9; digit sum 9(p-1)/2 | Classical (Midy, 1836; Lewittes, arXiv:math/0605182)
Per-plane Hit count (14.2) | Elementary consequence of the above
Digit form of the Hit and the class bit (14.1) | Ingredients classical; not found stated in this form in the literature searched
Theorem 2 (half-period pairing of admissible ticks) | Follows from the Midy half-turn; not found stated for joint Hit sets
Node rosters, exact joint counts, divisibility structure (14.4), minimal rosters (14.5) | Computational results of this work, with certificates and scripts; no match found
Size of the gap from independence (14.3) | Open
Position or time codes built from several periods combined by the Chinese remainder theorem | Established in engineering: ranging codes built from component codes of coprime lengths, the robust Chinese remainder theorem (Xia and coauthors), multi-track absolute encoders, l-sequences (Goresky and Klapper). We have not identified a synchronization task where a node does better than these.

"Not found" and "no match found" refer to the searches made for this manuscript, not to an exhaustive survey.
Pointers to earlier statements are welcome and will be credited.

### 14.7 Open problems

1. Explain the gap between the independence estimate and the observed counts in 14.3, starting with the Fourier
   terms that come from the shared factors 2 and 3 of the periods.
2. Prove Conjecture 14.3: no two-state roster of 2 or 3 planes other than {7}. The pair case with
   q - 1 = 2(p - 1) is the natural first step. Then find the smallest minimally resolving roster of each size.
3. The 7-based core reduces to 8 planes by the greedy rule, and the 17-based core to 5. Is there a smaller minimal
   roster inside the 7-based core? If not, what makes the 7-based family need more planes?
4. Predict which candidates with (p-1) dividing T are compatible with a given core (6 of 11 for the 7-based core)
   without computing every joint set.
5. Repeat 14.4 and 14.5 with nonzero offsets.