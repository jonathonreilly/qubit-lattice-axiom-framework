# A claim to break

File F = record/ym4d-fresh-attack-astra63/build.md (55,000 lines; read only the ranges below and what they cite).
The folder is (SSD)/Mac Storage/Work/Codex/ym4d/review-b.

Claim (Theorem 539, formula (1126), F L18381-18393), for G = SU(2) only:
on every aligned rectangular Wilson torus D (sides >= 2Q in physical units, same bare coupling as the supplied Q-cube), given the
level-j block field within physical distance r of a region of M unit cells, plus any readings farther away, the conditional law
of the whole finer history in the region is within mean total variation C M exp(-c d_j^delta r) of ONE kernel that reads only the
nearby level-j field, the same kernel on every such torus; C, c, delta do not depend on the cutoff N or on D.

The chain, as the file presents it:
1. Hypotheses on the November construction, F L8069-8100, and the schedule condition S, (493) L8092, (509) L8423. The release source is in
   _releases/OpenAI-YM-20261104/lean/ (Lean 4; read it, do not compile it).
2. Base estimate: Lemmas 172, 173 (L8050-8080), Lemma 174 to Corollary 179 (L8128-8252), Lemmas 180-182 (L8255-8325), Theorem 183 (L8329-8372).
3. Theorem 191, (517), L8602-8625, with Lemmas 186-190 before it (L8440-8600).
4. Change of box at fixed coupling: Lemma 198 and Theorems 201, 203, 204, (524)-(534), Lemmas 205-208, Theorems 209-212, (535)-(543), L8725-9050.
5. Lemma 213, Theorem 214, (544)-(545), L9053-9075; (472), Lemma 160, L7725-7760.
6. Shrinking collars, (670), L10925-10945; pinned tags, Lemma 319, L12215-12235 (its first assertion only).
7. The local experiment (974), Lemma 455, L16037-16064; Lemma 458, (979), L16128-16146; Lemma 460, (981), L16157-16183;
   Theorem 461, (982), L16185-16201; Lemma 463, L16210-16212.
8. Theorem 537, (1119)-(1120), L18284-18352; Lemma 538, (1124)-(1125), L18356-18377; Theorem 539, L18381-18393.
(833) and Corollary 375 (L13697-13730) are only for groups that are not simply connected.

Two other notes in record/library/ claim to have checked parts: check-2453-s68-72-fable.md (step 3) and check-witness-reselection-carbon.md (step 4).
Their line numbers belong to older snapshots of F. Use them as you like; sample them, do not trust them.

# Corrections to the claim after the first two readings (23 December)

Neither reading broke the claim. A third reader should use this sharper wording:
- It holds for levels j >= j_* with N > j, and for r_* <= r <= the shortest side of D (F L16185, L18389). Shorter r only as in F L18393.
- The error is an average under D's own law, block randomness included (F L18391). Nothing is claimed for a prescribed block field.
- The kernel is common to all boxes D at the same N, j and Q on a shared chart. It may change with N. Only the constants are uniform in N.
- Q is one fixed supplied period, large compared with R_0 >= 20 (F L16157). The constants may depend on Q.
- D has the bare coupling of the Q-cube itself. Then Theorem 210 can start from (519), F L8637, and Lemma 198 with its edited Lean files is not needed.
- The proof of Lemma 460 (F L16176) pins tags together with the strong error bound. It cites the pieces (F L8602, L12228) but does not write out the combination. It holds:
  on clean cells the tag masses are uniform and independent of the links; elsewhere the pins are copied in both replicas.
- Taken as given: the release's history and schedule statements (F L8085-8108, L8412-8425), read in Lean source but not compiled.
