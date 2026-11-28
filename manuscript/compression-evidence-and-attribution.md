# Deterministic Compression: Evidence and Attribution

A critical record of node experiments, controls and source binding

Thomas Michael Chilzer Jr.

Independent researcher

10 November 2026

Research manuscript and computational record. Not peer reviewed.


## 1. Question and evidentiary standard

The engineering objective is compression caused measurably by the verified modular node relationships, with no learned probabilities, frequency-based predictor, probability mixer or statistical entropy coder. Determinism alone is insufficient to meet this restriction: a probability model can itself be deterministic. Exact counts used to measure archive size or enumerate a legal set are not automatically statistical predictors.

This paper synthesizes recorded experiments through 9 November 2026. It does not report a new full enwik9 run. Published sizes below are records from preserved project reports and machine results, qualified by the controls actually performed. A new full-file benchmark remains reserved for the researcher.

A node contribution must concern original recoverable source information. Generated plane values that were never source bytes do not constitute compressed source. Required comparisons retain the same container, reconstruction path and all side costs, disable node coding, and separately disable coordinated triples while retaining individual-node alphabets. Equivalent tables are valid representations of finite constraints; agreement with them limits claims of a special arithmetic implementation advantage.


## 2. Chronology of the engine branches

Branch | Full enwik9 bytes | Interpretation

Earlier statistical branch | 193,794,301 (recorded local best) | Historical frequency/range-coded branch; outside present no-statistics objective.

Determinate V1 | 545,106,224 | Deterministic source representation; no breakthrough.

Determinate V2 | 543,414,899 | 54.3414899% of input; modest improvement, much attributable to general literal coding.

Prediction rebuild | 312,936,918 | 31.2936918% of input; all 15 archive frames selected causal byte history.

The earlier statistical result is a recorded local benchmark, not a newly repeated decode audit in preparing this dossier. The V2 report records 63,522 bytes of net node-related saving against its internal control, while local node commands cover 148,313 source bytes. The large overall difference between branches is not a measure of node contribution.

The complete research chronology includes word-context, XML routing, nibble-template, dual-quartet, quartet-network and node-scaling experiments. Several used adaptive statistical backends during that historical phase. They remain useful historical controls, but do not demonstrate a no-statistics engine. Original reports are preserved without retroactively changing their experimental status.


## 3. What the 31.29% archive actually does

An archive frame is a separately described chunk of a larger archive. Its header identifies a representation and payload boundaries so the decoder can reconstruct that chunk. Frame boundaries are a container design choice; a frame is not a prime plane or node.

Causal byte-history representation means that encoder and decoder maintain identical information derived from bytes already processed. At a given position, that history supplies candidate next bytes or repeated spans. The archive stores the commands, ranks and literals needed to select or correct the reconstruction. Causal means the decoder does not need an unavailable future source byte to build its current history.

All fifteen frames in the audited archive chose that byte-history representation; zero chose a node representation. The recorded reconstructed source comprises 745,092,860 bytes from copy reuse, 111,089,287 from candidate ranks, and 143,817,853 literal bytes. These categories total one billion. The architecture can be deterministic without probabilities while still belonging to the established family of history-based prediction and reuse methods.

Therefore this archive demonstrates effective deterministic byte reuse and prediction under the project restriction, but it does not establish compression caused by the three-node coupling. It also does not demonstrate semantic understanding. The original substitution of this benchmark for the intended node engine was scientifically misleading; the present record keeps the two claims separate.


## 4. Full-run audit: size, speed and integrity

Recorded quantity | Value

Original source length | 1,000,000,000 bytes

Archive including wrapper | 312,936,918 bytes

Native archive payload/container | 312,936,703 bytes; wrapper 215 bytes

Compression elapsed | 193.631 seconds

Verification elapsed / overall elapsed | 171.656 / 367.877 seconds

Peak process memory | 170,672,128 bytes (162.77 MiB)

External resource observations | 1,541; one OS engine thread and one logical CPU recorded

The six-minute observation refers approximately to the combined compression and verification run. Compression alone is recorded at about 3.23 minutes. These are local measured times on the original environment, not a cross-machine speed record. The GUI is a separate process/thread concern; the resource audit concerns the engine.

Source SHA-256: 159b85351e5f76e60cbe32e04c677847a9ecba3adc79addab6f4c6c7aa3744bc. Engine executable SHA-256: eedab83e2a8f84826df967b14f67013a937cf803a0482c518d1901a45b96c3af. The executable size recorded in that audit is 338,944 bytes. Adding it to the archive gives 313,275,862 bytes, excluding research runtime and other packaging dependencies.

The prior audit records a fresh full decode taking 159.621 seconds and a matching source ZIP hash check. These are existing audit results, not reruns made while creating this dossier. See NOS-Full-Enwik9-Audit-2026-11-08.md and prediction-rebuild/full-run-audit.json. No Hutter Prize eligibility or competitive standing is inferred from these numbers.


## 5. Earlier prediction tests and controls

Experiment | Selected recorded result | Qualification

Word context, 4 MB | 2,288,721 direct; 2,288,533 with hint | Small hint effect; historical adaptive coding.

XML routing, full matched run | 209,467,092 routed; 209,422,195 plain | Routing was larger by 44,897 bytes.

Production nibble template, 4 MB | 881,357 baseline; 903,590 early basic | Template increased total archive size.

Ten-quartet network, 2 MB | 1,273,050 vs prior 1,286,731 | Ordinary-clock control was 1,272,839, smaller.

Source-aligned confirmation, 16 MB | 4,093,879 to 4,049,554 | 44,325-byte gain with statistical backend; no prime attribution.

The residual second-guess tests showed small improvements that fell within shuffled controls on confirmation. Dual-quartet and scaling experiments likewise did not isolate a prime-specific causal effect. Clock or shuffled structures often performed comparably. The appropriate conclusion concerns the tested hypotheses; it is not a proof that every possible node binding fails.

A synthetic coordinate test did demonstrate cheaper representation when source fields were deliberately restricted to the node-compatible alphabet: 24,576 to 23,712 bytes. Five real one-million-byte tests chose raw representation, each totaling 1,007,814 bytes in that format. This separates a valid constrained-alphabet benefit from an unestablished fit to ordinary text. Exact detailed configurations remain in the archived original reports.


## 6. Guarded node-alphabet compression

The 9 November residual experiment applied fixed node-derived legal alphabets to deterministic decision-bit channels. A source field inside the selected legal set is represented by rank; an unsupported field is preserved as a paid exception. Profiles, XOR mappings, membership masks, ranks, tails, framing and padding are counted. Complete source-containing laboratory archives were decoded and hash-checked.

Confirmation, 1 MB original source | Complete archive bytes

Original history archive | 423,208

Node format | 420,393

Matched format with node coding disabled | 426,630

Node format with coordinated triples disabled | 420,397

The node format is 2,815 bytes smaller than the original archive and 6,237 bytes smaller than the disabled format. The coordinated-triple marginal is only four bytes. An equivalent direct legal-set table ties the node result; a simpler cost-only bit-run control reaches 408,352 bytes and is better. The much larger original-to-node difference must not be described as cross-node prediction gain.

These results establish a narrow guarded-alphabet experiment with reversible source recovery. They do not establish a full enwik9 ratio, a language-semantic predictor, or a general second-stage compressor for the already completed 31.29% archive. See NOS-Node-Source-Binding-2026-11-09.md and node-source-research result files.


## 7. Can already-decoded source supply an alignment?

The next experiment tested four mappings: an earlier decoded block prefix, its suffix, a fixed zero template, and an explicitly transmitted mapping. A two-bit selector identifies the mapping kind; profile selection and all exceptions remain paid. Prior-source mappings are causal because the decoder has the preceding block before reconstructing the new block.

Confirmation, 1 MB original source | Complete archive bytes

Original history engine | 418,124

Explicit mappings only | 415,522

Prior-source plus explicit | 415,010

Zero-template plus explicit | 413,971

Prior-source, zero and explicit | 413,969

Full format, coordinated triples disabled | 413,970

Rotated node patterns | 413,994

The prior-source option saves 512 bytes relative to explicit mappings alone. But once the stronger fixed-zero control is retained, the additional source observation saves two bytes. The triple marginal is one byte. Discovery showed zero bytes of incremental gain beyond the zero-template control.

The single byte-saving witness is in the literal-byte channel of the 185M source slice, at channel bit offset 132,096. A preceding 42-bit suffix maps an aligned fourteen-plane triple. One legal field and 23 exceptions yield 1,014 payload bits, rounded to 127 bytes, versus 1,025 bits rounded to 129 bytes. The legal source field equals the previous suffix exactly; it does not use the nontrivial alternate node state. Ordinary repetition can explain this witness.


## 8. Source-linked transitions: negative result

For the implemented affine class alphabets, XOR differences of legal words lie in the legal difference set. A transition test predicts the current field as the previous decoded field XOR a ranked legal difference. A mismatch stores the full source field. The predecessor is always available before the target choice. A matched control retains the coding format but disables the source link.

Confirmation, same 1 MB pair | Complete archive bytes

Original history engine | 418,124

Source-linked node transitions | 420,062

Previous-source link disabled | 413,845

Source-linked, coordinated triples disabled | 420,062

Rotated difference patterns | 420,108

Plain unchanged-field repetition | 420,277

Nonzero changes only (post-result diagnostic) | 421,492

The source link adds 6,217 bytes relative to its matched control, and the coordinated triples give no marginal gain. The nonzero-change variant was introduced after inspecting confirmation results, so it is a diagnostic rather than an untouched holdout.

Discovery slices were 500 KB each at source offsets 115M and 515M. Confirmation slices were 500 KB each at 185M and 785M. Other residual tests used different stated offsets. These are fixed deterministic slice experiments; their offsets are not claimed absent from every earlier project investigation. Do not combine unlike slice baselines as if they were one matched experiment.


## 9. The missing source-to-node rule, precisely

Let H be the already reconstructed source prefix. A causal binding computes a node observation N(H) and predicts a set A(H) of allowed next source values. The decoder must compute the same set before reading the choice. A source value inside A(H) can be encoded by rank; any other value needs an explicit reversible exception.

A node theorem says which internal combinations are legal. A source-to-node rule says why an actual external field should lie in those combinations often enough to save total bits. These are different assertions. Two files can share exactly the same prefix H and then have different next bytes. A node state computed only from H is identical in both cases, so it cannot certify one continuation without a source restriction or an encoded distinction.

For example, a deterministic XML parser may know that a closing tag repeats a previously decoded open tag, under specified syntax. That is an actual source restriction. A node would contribute only if it additionally reduces a still-unknown choice after the parser and other available facts are held fixed. Merely attaching a clock phase to the already-known tag does not add source information.

A candidate proposal should specify: (1) the target original-source field; (2) what the decoder already knows; (3) the exact arithmetic mapping; (4) the predicted legal set; (5) every setup and exception cost; and (6) the matched controls. A guarded prediction need not fit every input, but its complete archive must demonstrate a net gain. No useful general rule of this kind has yet been established in this record.


## 10. Conclusions and research acceptance criteria

The mathematics provides real, exactly testable relationships among the specified modular plane states. The evidence does not support the claim that those relationships produced the 31.29% full-file result. Later experiments establish at most a small constrained-alphabet effect; the tested causal source links are weak or negative. This is the current scientific result, including its limitations.

The next engine should not be released merely because a generic branch improves its ratio. A release candidate should restore source bytes exactly, satisfy the one-engine-thread requirement under external observation, expose meaningful telemetry, and demonstrate the paid marginal contribution of nodes on fixed confirmation data. No learned probability models or statistical coders should be introduced into that candidate.

A useful development ledger reports input length, full archive length, matched node-disabled length, coordinated-triple-disabled length, equivalent-set control, ordinary repetition/structure control, elapsed compression and decode time, peak memory, and exact source hash. It also identifies whether the rule exploits full phases, projected class alphabets or transitions.

Primary prior-art context for byte-history prediction includes Charles Bloom's LZP1 variants (2011), https://cbloomrants.blogspot.com/2011/05/05-20-11-lzp1-variants.html , and the PPP Predictor Compression Protocol, RFC 1978 (1996), https://www.rfc-editor.org/info/rfc1978/ . These references position a family of techniques; they do not establish identity between an implementation here and any one historical codec.

Local references: NOS-Determinate-V2-Report.md; NOS-Prediction-Rebuild-2026-11-08.md; NOS-Full-Enwik9-Audit-2026-11-08.md; NOS-Node-Source-Binding-2026-11-09.md; NOS-Decoded-Observation-Tests-2026-11-09.md; NODE-RESEARCH-CONTRACT.md. Earlier experiment reports are indexed by their descriptive titles in the evidence manifest.