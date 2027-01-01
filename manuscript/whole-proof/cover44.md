# Which of the 422 pending pairs actually use both inputs?

[Review 42](guide42.md) selected pairs of direct inputs whose reachable supplier sets are incomparable, even though a third input of the same caller already reaches the union. There were 449 such pairs at 62 callers, with 27 pairs already assigned both local roles. The additional 422 were missing at least one. A supplier here means one of the 81 earlier selected declarations. The test makes no claim of full coverage of the proof.

**All 449 pairs now have both input roles and one covering role.** A role identifies the use in the current declaration only. If several inputs cover the union, the table follows the earlier rule of choosing the smallest identifier. That is a reproducible choice, without logical priority. Only 135 pairs have a unique covering input. A cover can depend on the same suppliers at other parameters or use them differently.

## How to read a row

- Find the caller and its two inputs in [the pair table](receipts/covered44.csv). The [earlier table](receipts/edges42.csv) supplies existing roles and ranges. [New ranges and line hashes](receipts/anchors44.csv) locate the added readings. [Caller notes](meet44.csv) explain the new sites.
- I read 376 additional caller–endpoint incidences and another 49 caller–cover incidences. The 425 readings at 54 sites comprise 69 applications, 94 relays, 62 projections, one bundle, one type occurrence, 86 locally unused components and 112 **nested** components. The last label separates a clause retained inside a forwarded packet from a clause discarded at the local step. A line can anchor the destructuring of a hypothesis or identify the premise slot. It need not name every nested constant. Older labels are frozen.
- An application specializes a theorem or local premise. A relay supplies it as an argument. A projection takes a component from a supplied record. A bundle is assembled in the conclusion. An unused entry can occur in the elaborated type. Even a named theorem may be handed on without applying it locally. A packet may be both projected and sent on in full. For the packet itself the projection takes precedence. For a field inside it, a visible use takes precedence over the nested label.
- [The checker](cover44.py) reads 168 distinct source spans, verifies their hashes and the caller edges, checks explicit theorem names at their anchors, and recomputes the covering sets. These checks test the addresses and structural counts. They do not independently verify the semantic readings.

## Eight pairs with two applications

| Caller | Pairs | What meets |
|---|---:|---|
| 1174365 | 2 | The Hodge–Tate sandwich supplies a valuation bound. Resolution feeds the level construction. The M1 result enters there as well. One of the two pairs links the sandwich to the extraction of resolution, the other to the level lemma. |
| 1177752 | 2 | Flag height gives a premise of the intersection argument. The I6 assertion enters the other conjunct. Pairing each with flag height gives two different relationships. |
| 1195351 | 2 | The trivial flag proof is passed to the volume construction alongside comparison. Existence of the good tower is a separate conjunct. |
| 1195353 | 2 | The family and pair comparison are used in the same output call. The comparison of inputs is also used upstream to construct the pair comparison. |

All eight were among the 422. They count co-occurrences in proof bodies. In particular, two conjuncts returned side by side do not establish a new composition. At 1190302 alone there are 112 incomparable pairs with covers. The proof selects the first two Hilbert–Samuel components and two components of the Zhang package. Many other names arise from the conjunction carried along. At 1195831 the degree projection survives while other fields are skipped. These examples explain why a path count cannot stand in for a list of ideas.

## What remains in this graph

[Screening counts](receipts/screen44.csv) include incidental coverage of other pairs when an endpoint repeats. Of 9,147 pairs with equal reachable sets, 1,709 now have both roles. Of 1,829 with one strict inclusion, 1,173 do. Thus **8,094 of 11,425** pairs outside the original 330 still lack at least one role. The missing work reduces to **2,118 distinct caller–input incidences at 588 sites**. This is separate from the 21,918 pairs in the [other projection](meeting38.md), the 34 compatibility checks and the historical populations. None of these role assignments supplies an earlier application.
