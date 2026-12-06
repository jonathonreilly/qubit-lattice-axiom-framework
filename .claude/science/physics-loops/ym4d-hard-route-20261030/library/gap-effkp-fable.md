# Row 2195: gap-effkp-fable

Author: Claude Fable 5.2 (high), lead subagent, 2026-12-05. Twin of row 2194; I did not read its output.
Research text. One author. No other model has checked it. It grants no status.
Files: `ym4d-effkp-fable/` (`EffKP.lean`, `lean-run1.log`, `cert.py`, `cert2.py`, `cert2.out`, `guide.py`, `guide.out`).

## 0. Result in short

- **Theorem B (written proof; arithmetic kernel-checked).** Sup-norm class. For every real $|\beta|\le 7/10$, every plaquette sign, every even rectangular 4-torus with periods $\ge 26$, every row-2159 forest gauge and extension, and every family of gauge-invariant complex $K_X$ on connected link sets with $\|K_X\|_\infty\le\varepsilon e^{-\kappa|X|}$, $\varepsilon=10^{-22}$, $\kappa=352$ ($|X|$ = number of links), the gauge-fixed polymer gas of $\prod dU\,\exp(\sum_p(\beta_p/2)\operatorname{tr}U_p+\sum_XK_X)$ satisfies Kotecký–Preiss with $a(\gamma)=c_1|\Lambda(\gamma)|$, $c_1=16/10^4$, and slack: the incompatible sum is at most $(1465/1600+10^{-3})\,a(\gamma_0)$.
- **Proposition A (written proof; arithmetic kernel-checked).** A narrow class at $|\beta|\le4/5$: hard-core activities whose plaquette-character coefficients are dominated by Wilson coefficients at the endpoint coupling $816009490/10^9$. KP holds at $\varepsilon=3\cdot10^{-4}$, $\kappa=11/2$.
- **At $816009490/10^9$:** only $\varepsilon=0$ (rows 2186/2187). No lemma with $\varepsilon>0$ in either class.
- **K3 (kernel-checked arithmetic, written scope):** the open-walk pricing of Theorem B fails at $4/5$.
- **Step 0 finding:** no source on file hands over an effective action in the form "bare plaquette term at $|\beta|\le0.82$ plus small local $K_X$". Balaban's small-field action is the Wilson action of a background field at weak coupling plus local terms.

## 1. Step 0: the class, and what the weak side hands over

**Sources read.** A reader subagent (Claude Fable low) made the index digest; I spot-checked the quoted index rows and read the Balaban lines below myself. I did not read the TeX of the Sussman–Alpoge account, only its index.

- **Balaban (primary text read: `~/ym4d-papers/cmp119.txt` on the Mac mini, lines 566–600 and 736–800 only).** The $k$-th density is a sum over admissible sequences of localization domains $\{\Omega_j\},\{\Lambda_j\},\{S_j\}$ of an operation $T_k$ applied to $\exp A_k$ (his (2.18)). The action is $A_k=-\frac1{g_k^2}A(U_k)+E_k(U_k)+R_k(U_k)+B_k(U_k,\mathbf A)-E_k$ (his (2.23), lines 786–790). It "depends on the gauge field variable $V$ … through the background field $U_k(V)$" (lines 782–784). $T_k$ integrates gauge and fluctuation fields on large-field regions (lines 741–770). I did not read the norm or decay statements for $E_k$; I state none.
- **Sussman–Alpoge account (Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text), index only, `library/sa-index/`.** Activities are a requirement, not an output: `chunk-01.md:119` (source 1153–1157) "Small-field integration must furnish summable activities"; `chunk-04.md:20` (3910–3925) "uniform incompatibility majorant with complex-domain room"; `chunk-04.md:91` (4747–4762) local energies "holomorphic on a common source ball … decay beyond entropy", input $\kappa>\kappa_{\rm ent}$; `chunk-04.md:136` (5072–5078) a norm "controlling exponential locality"; `chunk-05.md:79` (5729–5736) activities "simultaneously gauge invariant". No numerical $\kappa$ appears in these rows.
- **Release.** `library/gap-band-ledger-opus.md:136`: the weak end is a scalar, "y_F … finite but existential", lower bound $2^{2800}$. `library/gap-openai-rg-read-luna.md:86`: the theorem "does not expose … an explicit cutoff-by-cutoff effective-action flow bound". Rows 2093/2094 state no handover object or norm.
- `library/lit-balaban.md` ports background-field bounds only ("no Balaban text reached", line 6).

**What this shows.** The weak side's output has four structures: a background field $U_k(V)$ (a non-local function of the block field), a large-field/small-field split with integrations left over on large-field regions, boundary terms with fluctuation fields, and analyticity on a complex neighbourhood. Its leading term has coupling $1/g_k^2$ large. None of the sources gives the action at an effective $\beta\le0.82$.

**The class I prove for (Theorem B).** $\mathcal S(\beta_0;\varepsilon,\kappa)$: densities $\prod_pe^{(\beta_p/2)\operatorname{tr}U_p}\exp\sum_XK_X(U)$ with $\beta_p=\pm\beta$, $|\beta|\le\beta_0$, $X$ over finite link sets connected through common endpoints, $K_X$ a continuous complex gauge-invariant function of the links of $X$, $\|K_X\|_\infty\le\varepsilon e^{-\kappa|X|}$. A plaquette set is the link set of its sides. This is the brief's class with the sup norm.

**What the class keeps and leaves out.** Kept: arbitrary local gauge-invariant terms (extended loops, non-polynomial, complex), exponential locality. Left out, with reason: (i) background-field non-locality: $A(U_k(V))$ is not a sum of small local terms in $V$ unless expanded, and no source gives that expansion with bounds; (ii) large-field regions and leftover integrations: their activities are not small in sup norm relative to a Wilson factor; (iii) auxiliary/fluctuation fields; (iv) analyticity: not needed, the sup norm on the real group is weaker than the RG norm, so a bound in the RG norm implies mine. Theorem B is a landing pad only for a handover whose non-Wilson part is sup-small and local. No source on file shows the weak side reaches that form.

**Is this the obvious class?** Yes. The method is not the obvious one (Mayer expansion plus the bare majorant): that fails, see §7. The new tool is a Haar bound with frozen links (Lemma 1).

## 2. Falsifier and kill rule (fixed before the runs)

1. Guide (float, `guide.py`): at $\beta=7/10$ compute the open-walk rate $5q$, $q=x_ce^{2\Pi'}$, with row 2165's prices. Criterion: $5q<1$ passes; $5q\ge1$ at $7/10$ is K3 for this pricing and I fall back to Proposition A only. Result: $5q=0.965$ at $7/10$, $1.028$ at $18/25$ (`guide.out`). Guide only.
2. Kill rule: no proved lemma with $\beta_0\ge7/10$, $\varepsilon>0$ ends the row with the failing step named.

## 3. Setting

Notation of rows 2116, 2159, 2165: $r=I_2(\beta)/I_1(\beta)$, $y=\beta/4$, $b_k=(k+1)I_{k+1}/I_1$, $w_\beta=1+h=1+\sum_{k\ge1}b_k\chi_k$, $t_0=25/24\ge y/r$ for $|\beta|\le1$, $g(s)=2^st_0^{s-1}/(s+1)!$, $\rho=25/36$. Four link colours; a selected pair of colours; the 6-regular graph $G$ on selected links, one edge per plaquette; the mark of a walk is the mod-2 sum of the unselected sides of its faces. A forest $T$ of row 2159 or an extension; $E'$ = retained links.

**Atom form.** Put $g_X=e^{K_X}-1$. Then $\prod_X(1+g_X)=\sum_{\mathcal Y}\prod_{Y\in\mathcal Y}\rho_Y$, the sum over families of pairwise link-disjoint *atoms*, where $\rho_Y=\sum\prod_{X\in\mathcal X}g_X$ over finite sets $\mathcal X$ with connected overlap graph and union $Y$. Each $\rho_Y$ is gauge invariant and depends on the links $L(Y)=Y$ only.

**Polymers.** Expand $\prod_p(1+h_p)$. Objects are atoms and faces. Two objects are adjacent when they share a retained link. A polymer $\gamma=(\mathcal Y,S)$ is a connected component. Its activity is $w(\gamma)=\int\prod_Y\rho_Y\prod_{p\in S}h_p\,dU$; by the forest identity (row 2159, "falsifier i", valid for any gauge-invariant integrand) the gauge-fixed integral equals this integral over all links. Two polymers are compatible when they share no retained link and their atoms share no link. The partition function is the hard-core polymer gas of these activities. Pure polymers ($\mathcal Y=\emptyset$) are exactly the bare polymers, with $|w|\le M_\beta(S)$ (row 2165). Put $\Lambda(\gamma)=E'(\gamma)\cup L(\mathcal Y_\gamma)$ and $a(\gamma)=c_1|\Lambda(\gamma)|$.

## 4. Lemma 1: the two-colour walk bound with frozen links

**Statement (PROVED, written).** Fix the selected pair. Let $L$ be a link set (the links of the atoms), $L_s,L_u$ its selected and unselected parts. Let $S$ be a face set and $k:S\to\{1,2,\dots\}$. Put $\Phi_k(U_L)=\int\prod_{p\in S}\chi_{k_p}(U_p)\prod_{l\notin L}dU_l$.

(a) $\Phi_k\equiv0$ unless every link outside $L$ that meets $S$ lies in at least two distinct faces of $S$ and has even total label.

(b) Otherwise, with $|\beta|\le1$,
$$\prod_p b_{k_p}\,\sup_{U_L}|\Phi_k|\ \le\ \sum_{W}\ \prod_{v\notin L_s}g(s_v)\ \prod_\ell\frac{[\,4\,t_0^{o(\ell)}\,r^{|\ell|}\,]^{h_\ell}}{h_\ell!}.$$
$W$ runs over multisets of walks on $G$ whose traversal counts are $k$. A walk is either closed, cyclically non-backtracking and through free nodes only ($o=0$), or open, non-backtracking, with both ends at nodes of $L_s$ and all interior nodes free ($o=1$). No walk passes through a node of $L_s$. $s_v$ is the number of visits at the free node $v$.

**Proof.** (a) For a free link in one face only, its Haar integral of $\chi_k$, $k\ge1$, is zero. For odd total label, the substitution $U_l\to-U_l$ changes the sign.

(b) Condition on all unselected links and on $U_L$. Follow rows 2097 and 2116 ("Two link colours"). Each character is $\chi_{k_p}(g_vA_pg_w^{-1}B_p)$ with unitary $A_p,B_p$; realise it on $k_p$ fundamental strands with symmetrizers next to each node on both sides. At a free node with $2s$ strand ends the Haar integral is $\sum_P|\epsilon_P\rangle\langle\epsilon_P|/(s+1)!$ (row 2097, "exact vertex projector"); a pair inside one block vanishes. At a node of $L_s$ nothing is integrated: the strand keeps the fixed unitary $g_v$, which joins its $X$-side index to its $Y$-side index. Expand the symmetrizers on the $X$ paths and on the $Y$ paths as averages over permutations $\pi,\pi'$. For fixed $(P,\pi,\pi')$ the contraction is a product of traces of products of unitary $2\times2$ matrices, each of modulus at most 2. The index loops are of three kinds: closed $X$-loops of $(P,\pi)$, closed $Y$-loops of $(P,\pi')$, and loops through frozen strand ends. A loop of the third kind crosses from one side to the other only at frozen strand ends, and it does so at least twice, because an open path has two distinct ends. Each frozen strand end is crossed once. So there are at most $E_f/2$ such loops, $E_f$ the number of frozen strand ends. Hence the modulus is at most $2^{L^c(P,\pi)}2^{L^c(P,\pi')}2^{E_f/2}$ with $L^c$ the number of closed walks. The two averages are equal, and $(\mathbb E2^{L^c})^2\le\mathbb E4^{L^c}$. Relabelling slots at a free end of each edge absorbs $\pi$ (edges with both ends frozen carry no pairing). This gives
$$\sup|\Phi_k|\le2^{E_f/2}\sum_P4^{L^c(P)}\prod_{v\ \rm free}\frac1{(s_v+1)!}.$$
A pairing tuple determines the multiset $W$; at most $\prod_pk_p!/\prod_\ell h_\ell!$ tuples give the same $W$ (row 2097, same count; open walks change nothing in it). Now $\sum_{v\ \rm free}2s_v=2K-E_f$, so $\prod(s_v+1)!^{-1}=2^{-K+E_f/2}\prod q(s_v)$, $q(s)=2^s/(s+1)!$. With $E_f=2\,\#\{\text{open}\}$ every walk, open or closed, gets the factor 4. Next $b_kk!/2^k=y^kA_{k+1}/A_1\le r\,y^{k-1}$, so $\prod_pb_{k_p}k_p!/2^{k_p}\le r^K t_0^{K-F}$. Finally $\prod q(s_v)\,t_0^{K-F}=\prod g(s_v)\,t_0^{N_{\rm free}+E_f/2-F}$, and by (a) each occupied free node has two distinct faces, so $2F\ge2N_{\rm free}$ and the exponent is at most $E_f/2=\#\{\text{open}\}$. $\square$

**What it does not show.** It keeps no information at frozen nodes. It was not compared with the full text of rows 2097/2101 beyond the passages cited. Its normalisation check: a face with both selected sides frozen and $k=1$ gives $4t_0r\ge4y=\beta\ge|b_1\chi_1|$.

## 5. Theorem B

### 5.1 Inputs cited (not redone)

- **(F1)** Row 2165, "The full rooted price": for $x$ with $\alpha(25x^2)^3<1$, the closed walks through a selected node, with weight $4x^{|\ell|}$ (period convention of row 2118) times their own visit product, have total at most $S(x)$; through an unselected link, counted with incidence, at most $2S(x)$ (row 2159, (2)).
- **(F2)** Row 2165, "the same block price at both kinds of root": the minimal zero-mark multisets of closed walks through a given link have total at most $P(x)=Z+UH/(1-2U)$ when $2U<1$.
- **(F3)** Row 2165, final display, with its remark "a fixed rational choice": if $P_0\ge P(x)$, $2U(x)<1$ and $r(\beta)e^{(1147/360)P_0}\le x$, then $\sup_e\sum_{S\ni e}M_\beta(S)e^{P_0|E'(S)|}\le P(x)$ in every stated gauge. Checked by row 2166 (Claude Opus 5.5) at $0.782008$; I use it at $7/10$ with other rationals.
- The multiplicity and exponential-series conventions of rows 2159 ("Full KP in each gauge") and 2165.
- Monotonicity of $r$ in $|\beta|$ and the Bessel series enclosures of row 2165, "Bessel check".

### 5.2 Constants (all in `EffKP.lean`)

$r(7/10)\le R_U=1715331/10^7$. Pure part: $c_1=16/10^4$, $x_1=17241/10^5$, $P(x_1)\le P_1=1465/10^6$. Mixed part: $\eta=1/5000$, $A^*=\Pi''=10^{-6}$, $P_c=16/10^4$, $\chi'=c_1+P_c+A^*+\Pi''$, $u_c=2\chi'+8\eta$, $x_c=4323/25000$, $S(x_c)\le S_c=27619/10^6$, $\Pi'=5847/10^5$, $q=9719/50000$ ($5q=0.9719$), $G=173$, $\kappa_3=\chi'+2\eta+2G<347$, $C_\eta\le41\cdot10^{15}$.

### 5.3 Statement

Let $|\beta|\le7/10$ and let the atoms satisfy $\sup_l\sum_{Y\ni l}\|\rho_Y\|_\infty e^{\kappa_3|Y|}\le\mathcal A_0:=10^{-22}/8$. Then for every polymer $\gamma_0$
$$\sum_{\gamma\not\sim\gamma_0}|w(\gamma)|e^{a(\gamma)}\le(P_1+C_\eta\mathcal A_0)\,|\Lambda(\gamma_0)|<\tfrac{1466}{1600}\,a(\gamma_0).$$
The hypothesis holds when $\|K_X\|_\infty\le\varepsilon e^{-\kappa|X|}$ with $\varepsilon=10^{-22}$, $\kappa=352$ (Lemma 2). Consequences, as for row 2165's KP at unit markers: $Z\ne0$, the connected logarithm converges absolutely, pinned cluster sums are at most $e^{a}$. I did not derive marker radii above one.

### 5.4 Lemma 2 (Mayer step; PROVED, written)

Let $\omega(X)=\|g_X\|_\infty e^{\kappa_3|X|}$ and suppose $\sup_l\sum_{X\ni l}\omega(X)e^{a|X|}\le a$. Then $\sup_l\sum_{Y\ni l}\|\rho_Y\|_\infty e^{\kappa_3|Y|}\le a$.

*Proof.* $|Y|\le\sum|X|$, so the left side is at most the sum of $\prod\omega$ over connected finite sets $\mathcal X$ with a member through $l$. Fix $X_0\ni l$ and explore $\mathcal X$ breadth-first: at each link of each discovered $X$ choose a set of new members through that link. The record determines $\mathcal X$. By induction on depth the sum over records below $X$ is at most $\prod_{l'\in X}\exp(\sum_{X'\ni l'}\omega(X')e^{a|X'|})\le e^{a|X|}$. Sum over $X_0$. $\square$

With $\|K_X\|\le\varepsilon e^{-\kappa|X|}$, $\varepsilon\le\ln2$: $\|g_X\|\le2\varepsilon e^{-\kappa|X|}$. Connected link sets of size $n$ through a link number at most $(14e)^{n-1}$ (each link has 14 neighbours). For $\kappa-\kappa_3-a\ge4$ the sum is at most $2\varepsilon e^{-4}/(1-14e^{-3})\le2\varepsilon/16=a$. `final7` checks $16+14e\le e^4$ from $2718/1000<e<27183/10000$ and $\kappa_3+4+a\le352$.

### 5.5 Proof of Theorem B

**Step 1: configurations.** By Lemma 1 with $L=L(\mathcal Y)$, $|w(\gamma)|\le\prod_Y\|\rho_Y\|\sum_W{\rm wt}(W)$, over walk multisets $W$ with face set $S$ that satisfy: open ends in $L_s$; no walk through $L_s$; total mark inside $L_u$; every free link of $S$ in at least two distinct faces. Call $(\mathcal Y,W)$ a configuration.

**Step 2: canonical decomposition.** Let $O$ be the open walks, $C$ the closed walks, $U(O)$ all unselected sides of faces of open walks, $L'_u=L_u\cup U(O)$. Then $\mu(C)\subset L'_u$. Split $C$, by a fixed rule, into minimal nonempty sub-multisets with mark inside $L'_u$. Those with zero mark are *bare blocks* (minimal zero-mark, as in row 2165). The others are *anchored blocks*. A *skeleton component* is a connected component of atoms and open walks under "the walk ends in the atom". Each contains an atom and is link-connected. Its frozen set is the unselected links of its atoms and of its open-walk faces. The polymer is a family of skeleton components, anchored blocks and bare blocks, connected through shared retained links (a quotient of a connected graph is connected).

**Step 3: prices.** Walk steps carry fugacity $x_c$ (closed) or $q$ (open); see Step 5.
- *Atoms and skeleton components, atom-rooted.* Start at an atom $Y\ni e_1$. At each selected link of $Y$ choose a multiset of open walks ending there: at most $e^{G(1+\mathcal A)}$, where $G=25q/(1-5q)\ge4t_0\sum_{m\ge1}6\cdot5^{m-1}q^m$ and the far end lies in a known atom (factor 1) or a new one (factor $\mathcal A$). Induction on depth with $\mathcal A\le\mathcal A_0\le1$ gives total at most $\mathcal A:=\sup_e\sum_{Y\ni e}\|\rho_Y\|e^{\kappa_3|Y|}$.
- *Skeleton components through a given link $m$ of theirs.* Weight the component by $e^{\eta|{\rm Links}|}$ in the atom-rooted sum. A connected link set through two links with base points $x,y$ has at least $\|x-y\|_1$ links. So the sum is at most $\mathcal A\sum_{e_1}e^{-\eta\|x-y\|_1}\le4\coth(\eta/2)^4\mathcal A\le C_\eta\mathcal A\le A^*$ (`final7`; $\coth u\le1/u+u/3$ is a written fact).
- *Anchored chains.* Let $K_u$ be the frozen set of the skeleton components known so far. Encode an anchored block $\mathfrak b$ with a known owner link $b\in\mu(\mathfrak b)\cap K_u$ as a chain: a first walk of $\mathfrak b$ odd at $b$; then repeat: let $m=\min(\mu(\mathfrak c)\setminus K_u)$ for the current sub-multiset $\mathfrak c$. If there is no such $m$, stop; then $\mu(\mathfrak c)\subset L'_u$ and $\mathfrak c=\mathfrak b$ by minimality. If $m\in L'_u$, $m$ lies in unknown skeleton components: discover them through $m$ (step D); $K_u$ grows. Otherwise $m\notin L'_u$, so $\mu(\mathfrak b)\not\ni m$ and a walk of $\mathfrak b\setminus\mathfrak c$ is odd at $m$: append the least one (step W). The link $m$ is a function of the record so far, so the record is decodable. Sum over all formal chains: first walk $\le2S_c$, each W step $\le2S_c$, each D step $\le e^{A^*}-1\le2A^*$. Total $\le2S_c/(1-2S_c-2A^*)\le\Pi'$ (`mixed7walk`).
- *Anchored blocks with no known owner, met at a retained link $e$.* Same chain, first walk through $e$; at least one D step occurs before the stop, because $\mu(\mathfrak b)\ne\emptyset$ lies in frozen sets all unknown at the start. Total $\le2S_c\cdot2A^*/((1-2S_c-2A^*)(1-2S_c))\le\Pi''$ (`mixed7walk`).
- *Bare blocks through a link:* $\le P(x_c)\le P_c$ by (F2) (`mixed7fug`).

**Step 4: exploration.** Plant a skeleton component at an atom link $e_1$. Process every retained link of every discovered object once: choose multisets of new bare blocks, new skeleton components and ownerless anchored chains through it (series $\le e^{P_c+A^*+\Pi''}$). Process every unselected link of every discovered skeleton component once, retained or not: choose a multiset of anchored chains owned there ($\le e^{\Pi'}$). Completeness: after the exploration stops, an undiscovered object sharing a retained link with a discovered one would be a skeleton component, a bare block, or an anchored block (with or without known owner); each case was offered. So every configuration whose polymer has an atom through $e_1$ has a record. Multiplicities are as in rows 2159/2165: identical walks inside a block and identical blocks are paid by the exponential series.

**Step 5: fugacity.** Charges per link: $c_1$ (the KP weight), $2\eta$ (two distance weights), the retained pops $P_c+A^*+\Pi''$; on an unselected side of an open-walk face also $\Pi'$; on atom links at most $\kappa_3$ in total. A free link lies in two distinct faces (Lemma 1 (a)), so each closed-walk face pays at most $2\chi'+4\eta\le u_c$, each open-walk face $u_c+2\Pi'$. `mixed7fug`: $R_Ue^{u_c}\le x_c$; `mixed7walk`: $x_ce^{2\Pi'}\le q$, $5q<1$, $25q/(1-5q)\le G$. The global visit product factors over closed walks ($g(i+j)\le g(i)g(j)$, $g\le1$), so (F1), (F2) apply at $x_c$. Each processed link returns at most its charge, so the planted mass is at most $\mathcal A$.

**Step 6: rooted sums.** Every mixed polymer has an atom. For a link $l$: $\Theta(l)=\sum_{\gamma\ {\rm mixed},\ l\in\Lambda(\gamma)}|w|e^{a(\gamma)}\le\sum_{e_1}e^{-\eta\|x-y\|_1}\mathcal A\le C_\eta\mathcal A$ (distance weight on the polymer). Pure: by (F3) with $P_0=c_1$, `pure7` ($R_Ue^{(1147/360)c_1}\le x_1$, $2U(x_1)<1$, $P(x_1)\le P_1<c_1$): $\sum_{S\ni e}M_\beta(S)e^{c_1|E'(S)|}\le P_1$.

**Step 7: KP.** A polymer incompatible with $\gamma_0$ shares a link of $\Lambda(\gamma_0)$. So the sum is at most $|\Lambda(\gamma_0)|(P_1+C_\eta\mathcal A_0)$, and $C_\eta\mathcal A_0\le10^{-6}\le c_1-P_1$ (`final7`). $\square$

**What Theorem B does not show.** Nothing above $7/10$ ($5q<1$ fails near $0.71$). Nothing for the weak side's actual output (§1). The constants are far from sharp: $\varepsilon$ is set by $C_\eta$, $\kappa$ by $2G$. The load-bearing written steps a checker should test: Lemma 1 (loops through frozen ends; the exponent of $t_0$); the use of (F1)–(F3) inside a mixed polymer at $x_c$; the half-charge allocation with frozen links; the chain encoding with D steps; the two distance sums; (F3) at $7/10$.

## 6. Proposition A: a Wilson-dominated class at $4/5$

**Class $\mathcal W$.** Atoms are link-connected plaquette sets $Y$, pairwise link-disjoint in a family. The density is $\prod_pw_{\beta_p}(U_p)\sum_{\mathcal Y}\prod\rho_Y$. The dressed atom $\tilde\rho_Y=\rho_Y\prod_{p\in Y}w_{\beta_p}(U_p)=\sum_m\tau_Y(m)\prod_{p\in Y}\chi_{m_p}(U_p)$ has $|\tau_Y(m)|\le\varepsilon e^{-\kappa|Y|}\prod_{p\in Y}b_{m_p}(\beta_0)$, $b_0=1$, $\beta_0=816009490/10^9$. Sufficient: $|\hat\rho_Y(j)|\le\varepsilon e^{-(\kappa+\theta)|Y|}\prod_pb_{j_p}(\theta)$ with $|\beta|+\theta\le\beta_0$, because $w_\theta w_{|\beta|}=Cw_{|\beta|+\theta}$ coefficientwise with $1\le C\le e^\theta$, and $b_m$ increases in the coupling.

**Statement (PROVED, written; arithmetic in `sigma45`, `propA45`).** For $|\beta|\le4/5$ (so $\theta\le0.01600949$), $\varepsilon=3\cdot10^{-4}$, $\kappa=11/2$, on the same tori and gauges, KP holds with $a(\gamma)=a^*(T(\gamma))+A_0|L_T(\gamma)|$: $T$ the face support, $a^*$ the sum of row 2186's $a(\cdot)$ over retained components, $L_T$ the forest links of the atoms, $A_0=2\cdot10^{-5}$.

**Proof.** Input: row 2186's boxed inequality $\sum_{S\not\sim X}M_{\beta_0}(S)e^{a(S)+b|E'(S)|}\le a(X)$ (checked by row 2187). (i) $b_k(\beta)\le\sigma b_k(\beta_0)$ for $k\ge1$, $\sigma=r(\beta)/r(\beta_0)$: $I_{k+1}/I_2$ increases, since its logarithmic $t$-derivative is at least $(k-1)/(2t)-1/3>0$ for $t=\beta^2/4\le1$. So $M_\beta(S)\le\sigma^{F}M_{\beta_0}(S)$, $F\ge6$, and $\sigma^F\le e^{-\delta|E'|}$, $\delta=(10/17)(1-\sigma)$, by row 2159 (1). (ii) For a mixed polymer, expand all plaquette functions in characters. With $\Gamma$ the support of the labels and $\Gamma_a$ its retained components, $|w(\gamma)|\le\prod\varepsilon_Y\sum_\Gamma\prod_a\sigma^{|\Gamma_a\setminus\cup Y|}M_{\beta_0}(\Gamma_a)$, and $a^*(T)\le\sum_aa(\Gamma_a)+(c-b)|E'(\cup Y)|$ because $L$ is monotone and superadditive. (iii) Rooted piece sum: $\le12(c-b)=:R$ (test polymer: a cube boundary through the link, retained-connected by row 2159). (iv) Tree bound over atoms and pieces: pieces get $e^{A|E'|}\sigma^{F}\le e^{b|E'|}$ when $A\le b+\delta$; atoms get $\varepsilon e^{-\kappa'|Y|}$, $\kappa'=\kappa-4(c-b)-4R-4A_0-\ln(1/\sigma)\ge5$; link-connected plaquette sets through a link: $\le6(20e)^{n-1}$; so $A\le\varepsilon/15\le A_0$. Mixed rooted sum $\Theta\le A_0(1+2R/(e(b+\delta)))$. (v) KP needs $\Theta\le(1-\sigma^6)(c-b-12h)$. `sigma45`: $\sigma\le245349/250000$, $\sigma\ge98/100$. `propA45`: all of (iv), (v). $\square$

**What it does not show.** The class is narrow. It excludes any $e^{K}$ with a genuine two-plaquette or adjoint term in the exponent: the coefficient of $\chi_{2n}$ in $e^{\gamma\chi_2}$ is at least $\gamma^n/n!$, and $b_{2n}(\beta_0)\le(\beta_0/2)^{2n}/(2n)!$. It excludes extended loops. At $\beta=\beta_0$ it gives nothing ($\theta=0$, $\sigma=1$).

## 7. Trade-off and obstructions

| $\beta_0$ | sup-norm class $\mathcal S$ | Wilson-dominated class $\mathcal W$ |
|---|---|---|
| $7/10$ | proved: $\varepsilon=10^{-22}$, $\kappa=352$ | proved (contained in the $4/5$ row; larger $\theta\le0.116$ allowed) |
| $4/5$ | not proved; crude pricing fails (K3 below) | proved: $\varepsilon=3\cdot10^{-4}$, $\kappa=11/2$, $\theta\le0.016$ |
| $816009490/10^9$ | $\varepsilon=0$ only | $\varepsilon=0$ only |
| $\varepsilon=0$ | $816009490/10^9$ (rows 2186/2187, unchanged) | same |

- **K3, open-walk pricing at $4/5$ (`crude45`; scope written).** Theorem B needs $5q<1$ with $q\ge r\,e^{2\Pi'}$, $\Pi'\ge2S(r)\ge4(4r^4+168r^6)$. At $r\ge15/77$ (row 2165: $r(4/5)\ge15/77$) this gives $5q>1$. The kill is of the count $6\cdot5^{m-1}$ with free anchored chains, not of the inequality.
- **Limitation of the majorant route (written, not a kill of the target).** Any bound that compares coefficients with $b_k(\beta_0)$ before using rows 2165–2186 cannot take a sup-norm atom: a frozen plaquette acts as a source of every label $j$ with weight $j+1$, while $1/b_j(\beta_0)$ grows like $j!$. Lemma 1 avoids this because it never expands the atom.
- Rows 2177, 2179, 2181, 2185 concern bare pricing; I did not use or contradict them.

## 8. Lean record

Mac mini, `~/lean-replay/r2195/EffKP.lean`, Lean 4.36.0, `lean -j1 -M 4000`, memory free 66 percent at start, 2.9 s wall. Eight theorems, each by plain `decide`: `bessel7`, `pure7`, `mixed7fug`, `mixed7walk`, `final7`, `crude45`, `sigma45`, `propA45`. `#print axioms`: none for all eight. No `native_decide`, no `sorry`. Log: `ym4d-effkp-fable/lean-run1.log`. File sha256 `490422b8…faed199`.

**What the kernel checked:** only closed inequalities between rationals: the evaluation of row 2165's polynomials $S,Z,H,U,P$ at $x_1$ and $x_c$ with their guards, the fugacity inequalities with the stated rational upper bound for $\exp$, the Bessel rational enclosures at $7/10$, $4/5$ and $\beta_0$, the chain prices, $5q<1$, $G$, $C_\eta$, the final margins, and Proposition A's margins. **Not kernel-checked:** Lemma 1, Lemma 2, the exploration, the forest identity for atoms, the series enclosures themselves ($\exp$, Bessel, $\coth$, $e$), every cited count and price formula, and the KP implications.

## 9. First unproved step

For the sup-norm class above $7/10$: a price for open walks between frozen nodes that does not use the count $6\cdot5^{m-1}$ at rate $q\ge1/5$. Exact specification at $\beta_0=4/5$: an explicit $G<\infty$ and charge allocation with
$$\sup_{L}\ \sup_{v\in L_s}\ \sum_{\ell:\ v\to L_s\ \rm open}4t_0\prod_{\rm steps}r\,e^{u_c}\times(\text{chains forced at each free odd unselected side})\ \le\ G,$$
using that each free unselected side with odd open incidence forces a compensating chain (factor near $\Pi'$, not $e^{\Pi'}$), or a two-point return bound for $G$ from the collision sums $D_r$ of rows 2165/2174. For the real target: a weak-side statement whose output, at an effective coupling inside the proved region, is in class $\mathcal S$ (§1); none is on file.

RESULT: class = sup-norm gauge-invariant local perturbations K_X on connected link sets (the brief's class), in atom form after a Mayer step; proved region (written proof by Claude Fable 5.2, unchecked by another model, arithmetic checked by the Lean 4.36.0 kernel, 8 theorems, no axioms): full rooted KP for every |beta| <= 7/10 at eps = 10^-22, kappa = 352, with a(gamma) = (16/10^4)|Lambda(gamma)|; plus a narrow Wilson-dominated plaquette-character class at |beta| <= 4/5 with eps = 3/10^4, kappa = 11/2; at 816009490/10^9 only eps = 0 (rows 2186/2187). No kill of the named inequality; K3 for the crude open-walk pricing at 4/5. First unproved step: an open-walk price between frozen links at fugacity >= 1/5 (beta_0 in (0.71, 0.816]), and, before any use as a landing pad, a weak-side output in this class.
