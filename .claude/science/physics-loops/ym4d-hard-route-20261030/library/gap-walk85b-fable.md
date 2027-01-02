# Row 2180, gap-walk85b-fable: crux push to |beta| = 17/20

Author: Claude Fable 5.2 (one author, unchecked). Scripts and Lean file: `ym4d-walk85b/` next to this note.
Status words: PROVED (written argument; Lean where stated), ARGUED, GUIDE (floating point, never a proof
step), CITED (another row, with its check status).

Named inequality (rule 13 (a)): full rooted Kotecky-Preiss, $a(X)$ free, for an activity system that
represents the bare Wilson SU(2) measure on every even rectangular 4-torus with all periods $\ge 26$, every
plaquette sign, every real $|\beta|\le 17/20$, with the consequences of row 2165's KP.

**Outcome in one line.** No KP inequality is proved at any coupling above $808825368/10^9$. Kill kind K3.
One lemma is proved (interpolation, section 3). It is a tool, not an endpoint.

## 0. Sources and prior attacks (rule 0a)

Read in full: the brief; FINISH.md rule 12, rule 13, the yardstick; rows 2108, 2110, 2112, 2157, 2160, 2162,
2167 (to its cut at 2600 characters), 2176-2180; `library/gap-forest-astra62.md` (2159),
`gap-inner-astra62.md` (2165), `gap-walk85-fable.md` (2176), `gap-e85-repair-astra62.md` (2178).
Read only through their FINISH rows and the yardstick: rows 2166, 2169, 2172-2175, and the notes
`gap-sheet-astra62.md`, `gap-walk45-repair-fable.md`, `gap-walk45-lean-astra62.md`,
`gap-walk85-check-astra62.md`. I did not open their script directories. Nothing below relies on a
statement of those notes that is not also in a FINISH row or in the notes I read.

Lead update during the run: row 2179 (Claude Opus 5.5) checked row 2178. The endpoint $808825368/10^9$
holds, the three E-85 sector bounds at $x=21/100$ hold, and the pole of row 2178's tail at 17/20 is a checked
obstruction. I use these as CITED, checked.

Prior attacks on what I planned:

- CITED, checked (2177, 2179). Every price with a first walk of free mark and the $\alpha$ tail or the
  first-return tail has a pole below $r(17/20)$. I do not use such a price at 17/20.
- CITED (2176 F-c, GUIDE). Visit-weighted free-mark walks have growth rate about $4.93>1/r(17/20)=4.8476$.
  So no better middle kernel repairs the pole. I looked for a certificate of this and stopped: Jensen's
  inequality reduces it to $\sum_{m\ge1}R_m<\log(5/4.8476)/\log(3/2)=0.0763$ for the return probabilities
  $R_m$ of the uniform nonbacktracking walk (because $-\log g(s)\le\binom s2\log\frac32$), and the tail of
  that sum needs a Fourier bound on the Bloch matrix of the two-colour graph. Not done. It stays ARGUED.
- CITED, checked (2160/2162). The sum of individual absolute surface-map weights diverges from
  $\beta=7/10$. I do not use it.
- CITED (2108, 2110, 2112). One-update contraction tests pass below 0.7734, 0.8610, 0.8446. The four-link
  test passes at 17/20. It is a necessary test for a contraction, and it gives no activity system. I do not
  use it. It is the only quantity in the lane that passes at 17/20 with room.
- CITED, checked by 2179 as part of the E-85 sectors: row 2178's corner-growth bound
  $\sum_{C\ni f}(23/100)^{|C|-1}\le1$ over minimal binary cycles, and its piece encoding with
  $u_0=228/1000$, $\delta=1/2000$.
- No row on file interpolates between two counts in the fugacity. A grep for "Holder" over the gap-walk,
  gap-e85, gap-sheet, gap-inner and gap-forest notes finds two files; the relevant hit is row 2167
  (`gap-inner-repair-fable.md` line 58), which uses Holder's inequality across the six colour pairs, a
  different use. A grep for interpolation with "corner" or "walk table" over library/ finds five unrelated
  band notes; I read the file names only.

## 1. Method chosen, and the falsifier

**Method H.** Keep row 2165's majorant $M(S)$ and the forest gauges. Use the lane's two kinds of count
together instead of one after the other:

- walk tables (rows 2174/2178): exact, small constants, valid only at fugacity $x_0$ below the walk pole;
- corner growth (rows 2169/2178): rate $100/23=4.35$, valid up to $z=23/100>r(17/20)$, constant one.

Interpolate between them at the fugacity $w=r\,e^{\text{charge}}$ that 17/20 needs (Lemma H, section 3).
This uses the visit factors and the marks at once without a new count. That is the reason for the choice:
rows 2176 and 2178 both end at "a joint count is missing".

**Criteria.** I fixed them before `interp.py` and the Lean file ran, and did not change them after. This
note was written after the runs, so the order rests on my word, not on a file time. Hand estimates of H-b
(floating point, by mental arithmetic) preceded the criteria and suggested the short list of $\mu_0$ values.

- **H-a (room).** Do the forced cube terms leave room in the KP price at 17/20? Test:
  $48\,y^6(1+12a+(12a)^2)<a$ at $a=5/1000$ with $y=17/80\ge r(17/20)$. If no, KP with $a|E'|$ fails for the
  majorant (K1 for that price form). If yes, nothing is decided.
- **H-b (closed-cycle class, optimistic, GUIDE).** Class 1 of row 2165: edge-connected supports of physical
  degree two. Their charge is $17c/10$ per face. Let $\mu_0$ be the walk-side mass at $x_0=1999/10^4$ of the
  class without the cubes. Iterate $c\mapsto48w^6+\mu_0^{\theta}(6z)^{1-\theta}$,
  $w=r_{\rm lo}e^{17c/10}$, $\theta=\log(z/w)/\log(z/x_0)$. Report the largest $\mu_0$ on a short list for
  which the iteration has a fixed point with $w<z$. Compare with (i) the forced lower value of $\mu_0$ (the
  180 ten-face shells, $720x_0^{10}=7.4\cdot10^{-5}$) and (ii) what the checked walk price gives,
  $c-48x^6=1.64\cdot10^{-3}$ (row 2178's certificate). If the threshold is below (i), Method H cannot pay
  even class 1: K3. If it is between (i) and (ii), Method H needs sharper class-1 walk tables: open.
- **H-c (branched sector).** Method H needs, for every sector, a summable bound at some fugacity above
  $r(17/20)\ge2040/9889$. Test: does the lane have one for blocks with $D>K/4096$, $18m+6D<K$? The only
  candidate is row 2178's piece budget. Test in exact arithmetic whether that budget can hold at
  $x\ge2040/9889$ for some density $D/K$ inside the open sector, for any piece weight $\delta\le1$.
  If it cannot, Method H has no second count on that band: K3 for Method H at 17/20.
- Decision rule: H-c failing ends Method H at 17/20 whatever H-b says.

## 2. Falsifier results

**H-a: passes (PROVED; Lean `cubeRoom`).** $48(17/80)^6(1+\tfrac{12}{200}+\tfrac{36}{10^4})<5/1000$. With
$e^{y}\le1+y+y^2$ for $0\le y\le1$ and $|E'|\le12$ on a cube, the twelve fundamental cube terms through a
link fit a price $a=5/1000$. Not shown: anything about labels above one or larger supports. Reading (GUIDE):
the necessary condition has room. A rooted price up to about $1/(12e)\approx0.03$ is usable in principle;
the block method's budget $P\le0.0047$ was a limit of that method, not of KP.

**H-b: open, tight (GUIDE; `interp.py`, `interp.out`).**

| $\mu_0$ at $x_0=0.1999$ | $7.4\cdot10^{-5}$ | $1.5\cdot10^{-4}$ | $2\cdot10^{-4}$ | $3\cdot10^{-4}$ | $5\cdot10^{-4}$ | $1.64\cdot10^{-3}$ |
|---|---|---|---|---|---|---|
| fixed point | yes | yes | yes | yes | no | no |
| $c$ | 0.00514 | 0.00627 | 0.00708 | 0.00911 | | |
| $w$ | 0.20810 | 0.20850 | 0.20879 | 0.20951 | | |

The threshold is between $3\cdot10^{-4}$ and $5\cdot10^{-4}$. It is above the forced value (i) and below the
checked value (ii). So Method H could pay class 1 at 17/20 only with a walk-side bound for the non-cube
class-1 mass about four times sharper than the whole block price of row 2178. Not shown: that such a bound
exists; the true mass is not known to me (the shells alone are $7.4\cdot10^{-5}$).

**H-c: fails (PROVED for the piece budget; Lean `pieceDensity1`, `rLoWindow`).** Row 2178's piece budget is
$4^m(4t_0/\delta^2)^D\le(\eta u_0/x)^K$ with $u_0=228/1000$, $\eta\le1$, $t_0\ge1$, and $\delta\le1$ (the
bound $\delta^{h_0}\ge\delta^{2D}$ needs it). Since $m\ge1$ it implies $4^Dx^K\le u_0^K$. The kernel checked
$4\cdot(2063/10^4)^{13}>(228/1000)^{13}$ (exact form in section 4).
Hence at every $x\ge2063/10^4$ and every block with $D\ge K/13$ the budget fails. At 17/20 the trial
fugacity is at least $r(17/20)\,(1+152\,r^6)>2087/10^4$ (row 2176, `rateNeeded`), so this applies.
The open sector reaches $D<K/6$ ($4K/25$ at the target visit factor). So on the band
$K/13\le D<4K/25$ the lane has no summable bound at any fugacity that 17/20 can use.
What it does not show: that no bound exists. It shows that this encoding (one factor $4t_0$ per excess
visit against a fixed $u_0<23/100$) cannot give one. With row 2178's own $\delta=1/2000$ the budget already
fails at $D\ge K/4096$ by design; `pieceDensity` records the same failure at $D=K/6$ for $\delta\le1/65$.

**Verdict.** Method H cannot reach 17/20 with the counts on file. Failing step: H-c. The missing input is
the same as in rows 2176 and 2178, now with a sharper address: a count, at some fugacity above $0.2087$,
of minimal zero-mark blocks with excess-visit density $D/K$ between $1/13$ and $4/25$ (and between $1/4096$
and $1/13$ beyond the piece budget).

## 3. The one proved lemma

**Lemma H (interpolation; PROVED, no computation).** Let $N_n\ge0$ for $n\ge1$, let $0<x_0<w<z$, and let
$\theta\in[0,1]$ with $w\le x_0^{\theta}z^{1-\theta}$. Then for every set $I$ of indices
$$\sum_{n\in I}N_nw^n\le\Big(\sum_{n\in I}N_nx_0^n\Big)^{\theta}\Big(\sum_{n\in I}N_nz^n\Big)^{1-\theta}.$$
Proof. $N_nw^n\le(N_nx_0^n)^{\theta}(N_nz^n)^{1-\theta}$ termwise. Sum and apply Holder's inequality with
exponents $1/\theta$, $1/(1-\theta)$. The same proof works for weighted objects in place of counts, if the
weight at fugacity $x$ is $x^{K}$ times a factor that does not depend on $x$. $\square$

Lean-checked exponents for its use at 17/20: $\theta=17/25$ reaches $w=2090/10^4$ and $\theta=7/10$ reaches
$w=2083/10^4$, from $x_0=1999/10^4$, $z=23/100$ (`holderExp`, `holderExp7`).

What it gives. On any class of blocks where both a walk-table bound at $x_0$ and a rate bound at $z$ hold,
the tail beyond size $N$ at $w$ is at most $\varepsilon^{\theta}C^{1-\theta}$, with $\varepsilon$ the walk
tail at $x_0$ and $C$ the corner constant. Row 2178's $D=0$ tail needs $N=15000$ because it uses the corner
bound alone ($\eta=999/1000$ per strand). With Lemma H the $D=0$ tail is small as soon as the walk tail at
$x_0$ is small. This removes obstacle (ii) of the checker's list ("exact prices for blocks with
$K\le15000$") for the $D=0$ sector only, and only if the walk tables are split by sector. I did not build
that split. ARGUED, not proved.
What it does not give. Nothing on sectors with no second bound (H-c). No endpoint.

## 4. Lean receipt

`ym4d-walk85b/Interp85.lean`, Lean 4.36.0 (commit 611c1...), Mac mini, directory `~/lean-replay/r2180/`,
command `lean -j1 -M 5000 Interp85.lean`, rc = 0, 0.4 s, peak RSS 0.40 GB. Six theorems by `decide`, each
followed by `#print axioms`; each reports "does not depend on any axioms". No `native_decide`. Output in
`ym4d-walk85b/lean.out`. The kernel checked closed inequalities between natural numbers, and nothing else:

| Theorem | Statement checked by the kernel |
|---|---|
| `holderExp` | $2090^{25}\le1999^{17}\cdot2300^{8}$ |
| `holderExp7` | $2083^{10}\le1999^{7}\cdot2300^{3}$ |
| `cubeRoom` | $48\cdot17^6\cdot10636\cdot1000<5\cdot80^6\cdot10000$ |
| `rLoWindow` | $6\cdot17\cdot20\cdot9889=2040(24\cdot20^2+17^2)$; $2062\cdot9889<2040\cdot10^4$; $2040\cdot100<23\cdot9889$ |
| `pieceDensity` | $228^6\cdot10^{24}<4\cdot65^2\cdot2063^6\cdot1000^6$ |
| `pieceDensity1` | $228^{13}\cdot10^{52}<4\cdot2063^{13}\cdot1000^{13}$ |

The kernel did not check: Lemma H, the Bessel bound $r(17/20)\ge2040/9889$ (row 2173, written), the reading
of the piece budget, `rateNeeded` (row 2176's receipt), or any count. `rLoWindow` gives
$r_{\rm lo}>2062/10^4$; the step to $x\ge2063/10^4$ uses row 2176's `rateNeeded` ($x>2087/10^4$).

## 5. Consumers

Not reached. No KP inequality is proved here above row 2178's endpoint, so the consumers of row 2165's KP
keep their range $|\beta|\le808825368/10^9$. I did not restate them; nothing here would feed them.

## 6. What was not done, and the kill

- No enumeration, no new count, no table. No attempt to raise the endpoint inside row 2178's price by
  deeper tables (its ceiling is below 0.8145 by row 2177; the gain would be of order $10^{-3}$).
- No certificate for the growth rate of visit-weighted walks (section 0).
- H-b is floating point. The sector split of the walk tables that Lemma H needs is not built.
- Four of the eight notes the brief lists were read only through their FINISH rows (section 0).
- Not tried: a route from the four-link contraction test (passes below 0.8610, row 2110) to an activity
  system. It is the only test on file that passes at 17/20. Converting a one-update contraction into a
  polymer gas with KP is not on file and I have no proof. GUESSED as the direction with most room.

Kill label (rule 13 (c), (g)): **K3**. Style killed: paying the 17/20 tail by combining the lane's two
counts (walk tables below the pole, corner growth at 23/100), with or without interpolation. Exact failing
step: H-c, a summable bound at fugacity $x>2087/10^4$ for minimal zero-mark blocks with
$D\ge K/13$; the piece budget needs $4^Dx^K\le(228/1000)^K$, and $4\cdot(2063/10^4)^{13}>(228/1000)^{13}$.
The target stays open. No K1: nothing here bounds an activity from below, and H-a shows the cube terms leave
room.

RESULT: no endpoint above 808825368/10^9 proved; K3 for the two-count (walk table plus corner growth) style at 17/20, failing step H-c: no summable bound at fugacity above 2087/10^4 for minimal zero-mark blocks with D >= K/13 (Lean-checked: 4 (2063/10^4)^13 > (228/1000)^13, so row 2178's piece budget fails there for every piece weight <= 1); proved tool: interpolation Lemma H (written proof; Lean checked only the exponent arithmetic); first unproved step: a count of minimal zero-mark blocks with excess-visit density D/K in [1/13, 4/25) at a fugacity above 2087/10^4, uniform in the torus.
