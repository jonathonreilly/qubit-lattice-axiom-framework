# Row 2030: check of row 1868 formula (8) and stencil columns D, E, C (Claude Opus 5.5)

FINISH row 2030. Checker: Claude Opus 5.5 (laptop subagent), a different provider from the author (gpt-6.2-astra). Targets: row 1868 (`library/gap-weak-gauss-astra62.md`) formula (8); the stencil columns D, E, C (defined in row 1880, `library/gap-weak-charged-astra62.md`, code `ym4d-weak-charged/stencil.py`); the charged-trace factor; and their use in row 1883 (`library/gap-weak-charged2-astra62.md`). Rule: nothing recalled or numerical is load-bearing. Float runs below are corroboration only. The load-bearing parts are the hand derivations (Steps 2-5) and one exact integer comparison (Step 6).

## Log

Sources read in full for the checked parts: row 1868 (507 lines; (1) L20-L36, (2) L42-L56, (5) L72-L83, (8) and its rules L154-L172, bulk limit L174-L200, the finite replay L341-L494, (11) L254-L278); row 1880 (154 lines; integrand L27-L39); row 1883 L1-L120 and L160-L209; `ym4d-weak-charged/stencil.py` (123 lines), `guide.py` (90 lines), `certify.py` L1-L140 and L196-L232; row 2024 W5 section (`library/gap-obscheck-openai-a-opus.md` L21-L77, L126-L161). Environment: `python3 -I` has no NumPy on this laptop. The float scripts run under `python3 -I` and add the user site-packages path by hand (NumPy 2.4.4). The exact script uses the standard library only. No numeric-lock helper exists in this sparse checkout. All jobs were single-thread, under `nice`, with load below 6 at start; peak memory below 200 MB. Importing `guide.py` wrote `ym4d-weak-charged/__pycache__/guide.cpython-313.pyc` (git-ignored); I deleted that one file. No other file outside `library/gap-1868-check-opus.md` and `ym4d-1868-check/` changed.

### Step 1. Where the stencil columns live

Row 1868 gives formula (8) and its entry rules (L156-L172). The stencil columns are not in row 1868. They are in row 1880 (L29-L39) and `ym4d-weak-charged/stencil.py`. Column order (`stencil.py` L3): S, B0, B1, B2, C2, N2. Normalisation (`certify.py` `DIV`, `guide.py` L35-L39): with DEN $=3^4\,4!=1944$, $S=S/{\rm DEN}$, $A=B_0/(3\,{\rm DEN})$, $D=iB_1/(9\,{\rm DEN})$, $E=-B_2/(54\,{\rm DEN})$, $C=C_2/(81\,{\rm DEN})$, $N=N_2/(81\,{\rm DEN})$. Row 1883 L29 uses the integrand $f$ of row 1880 L35 with these columns.

### Step 2 (hand). The entry rules of (8), from first principles

I derived the rules again from the definitions, with no input from the stencil code.

Conventions. $T=\mathbf i$. The charged plane is spanned by $\mathbf j,\mathbf k$. Identify $a\mathbf j+b\mathbf k$ with $z=a+ib$. Then left multiplication by $e^{\phi T}$ multiplies $z$ by $e^{i\phi}$. Right multiplication multiplies it by $e^{-i\phi}$. So $\operatorname{Ad}_{e^{\phi T}}$ multiplies it by $e^{2i\phi}$. (Direct check: $\mathbf i\mathbf j=\mathbf k$, $\mathbf j\mathbf i=-\mathbf k$.) For charged imaginary $u,v$ put $w=\bar z_u z_v$. Then $uv=-\operatorname{Re}w+\operatorname{Im}w\,T$, so $\operatorname{Re}(uv\,e^{\theta T})=-\operatorname{Re}(w e^{-i\theta})$.

Plaquette. Use symmetric coordinates $e^{ta_eT/2}e^{x_e}e^{ta_eT/2}$ (row 1868 L160). Move each insertion to the left. The prefix before occurrence $i$ is $e^{\phi_iT}$ with $2\phi_i=t d_i$, $d_i=2\sum_{j<i}s_ja_j+s_ia_i$. A reversed bond gives the coordinate $-x$, hence the sign $s_i$. The rest of the path is $e^{tfT}$. Thus $U_P=\prod_i e^{y_i}\,e^{tfT}$ with $y_i\leftrightarrow s_ie^{itd_i}x_i$.
- Charged linear term: $\operatorname{Re}(y\,e^{tfT})=-(y\cdot T)\sin tf=0$. The Cartan background has no charged gradient. Neutral and charged blocks do not mix (residual U(1) about $T$).
- Charged diagonal: $\operatorname{Re}(\tfrac12y^2e^{tfT})=-\tfrac12|y|^2\cos tf$. In the normalisation $1-\operatorname{Re}U_P\approx\tfrac12x^*Hx$ (flat: $H_{ii}=1$ per occurrence) this gives $H_{ii}=\cos tf$. Second derivative at $t=0$: $-f^2$. Row 1868 L165, first sentence: HOLDS.
- Charged pair $i<j$: $-\operatorname{Re}(y_iy_je^{tfT})=\operatorname{Re}\big(\bar x_ix_j\,s_is_je^{it(d_j-d_i-f)}\big)$. So $H_{ij}=s_is_je^{it(d_j-d_i-f)}$, first derivative $is_is_j(d_j-d_i-f)$, second $-s_is_j(d_j-d_i-f)^2$. Row 1868 L165 and L172: HOLDS.
- Neutral: $1-\cos(tf+\ell)$ gives the second derivative $-f^2\ell\ell^*$ and no first derivative. Row 1868 L165: HOLDS.

Raw row. Row 1868 L156 uses the imaginary part of $e^{-tvT/2}M_{\rm raw}e^{-tvT/2}$. For one path, $e^{-tvT/2}\big(\prod e^{y_i}\big)e^{tfT}e^{-tvT/2}=\operatorname{Ad}_{e^{-tvT/2}}\big(\prod e^{y_i}\big)\,e^{tDT}$ with $D=f-v$. The charged linear term is $s_ix_i$ times $e^{itd_i}$ (prefix), $e^{-itv}$ (Ad) and $e^{-itD}$ (right factor). Its phase is $e^{it(d_i-f)}$. First derivative $is_i(d_i-f)$, second $-s_i(d_i-f)^2$ (L166). The neutral component is $\sin tD+\cos(tD)\ell$: first derivative zero, second $-D^2\ell$ (L166). HOLDS. The current entries (L167) are not used in the bulk integrand (Step 4). I did not re-derive them by hand. Test A (Step 7) corroborates them at the finite torus.

Measure. A delta on $S^3$ for $\operatorname{unit}(M)$ equals $r^3$ times a delta on the three raw imaginary components. So the weight carries $r^m$, and the negative log density carries $-m\sum_c\log r_c$ (L156-L158). For one real probe, $|M|^2=(\mathbb E\cos tD)^2+(\mathbb E\sin tD)^2$, so $(-m\log r)''(0)=m\operatorname{Var}D$. Since the coarse angle is the weighted path mean of $f$ to first order in $t$, $\mathbb ED=O(t^2)$ and $\operatorname{Var}D=\mathbb ED^2$ at this order. This is the last term $3\sum_c\mathbb ED^2$ of (8). HOLDS. (Row 1868 does not say $\mathbb ED=0$ explicitly; `stencil.py` L104-L112 and the replay use the weighted mean. No number changes.)

### Step 3 (hand). The charged-trace factor in (8)

The two charged real colours form one complex field (U(1) symmetry about $T$). If a real form on $\mathbb R^{2n}$ is the realification of a Hermitian $n\times n$ matrix $H$, then $\det_{\mathbb R}=(\det H)^2$. So $\tfrac12\log|\det S|$ on the charged block is $\log|\det S_{\rm ch}|$, with coefficient one, and
$$(\log|\det S_{\rm ch}|)''=\operatorname{Tr}(XS'')-\operatorname{Tr}(XS'XS'),\qquad S'=iB\ \Rightarrow\ -\operatorname{Tr}(XiBXiB)=+\operatorname{Tr}(XBXB).$$
The neutral block is real: coefficient $\tfrac12$, first derivative zero. This is (8), L169: $\tfrac12\operatorname{Tr}(XN_2)+\operatorname{Tr}(XC_2+XBXB)+3\sum_c\mathbb ED^2$. The complex trace counts both charged colours once. It is not doubled and not halved. $X=S_r(0)^{-1}$ is shared because at $t=0$ the charged Hermitian form equals the real flat form in the same normalisation (Step 2). Charge: the Ad action gives $e^{2i\phi}$. This factor 2 is already inside $d_i$. The phases carry $f$ and $v$ with coefficient one, from the one-sided multiplications. HOLDS.

Probe sum. For the complex wave $a_*$ write $S'_\pm$ for the derivatives along $a_*$ and $\bar a_*$. Then $S'_{\cos}=\tfrac12(S'_++S'_-)$, $S'_{\sin}=\tfrac1{2i}(S'_+-S'_-)$ and $S'_-=(S'_+)^*$. The $++$ and $--$ parts cancel between the two probes for every $p$. So $\sum_{\rm probes}\operatorname{Tr}(XS'XS')=\operatorname{Tr}(XS'_+X(S'_+)^*)$. With $S'_+=iB(p,k)$ this is the cell integral of $\operatorname{tr}[X(k+p)BX(k)B^*]$, which enters the decrement with a plus sign. The second derivatives give the $(+,-)$ part, so an entry $-ss\,h^2$ becomes $-ss\,|h|^2$. This is row 1880 L29-L33. HOLDS.

### Step 4 (hand). The integrand f(k) (row 1880 L35) and its use in row 1883

Write $X(k+p)=X-pTX+p^2(T^2-R)X+O(p^3)$ with $T=X\partial_1S$, $R=X\partial_1^2S/2$, and $B=A+pD+p^2E$. At $p=0$ the lift is real, so $iA$ is Hermitian and $A^*=-A$. The $p^2$ coefficient of $\operatorname{Re}\operatorname{tr}[X(k+p)BXB^*]$ has three parts:
- from $X(k+p)$ alone: $\operatorname{tr}[(T^2-R)XAXA^*]=\operatorname{tr}[(R-T^2)U^2]$;
- one $p$ from $X$ and one from $B$: $\operatorname{Re}\operatorname{tr}[TVU]-\operatorname{Re}\operatorname{tr}[TUXD^*]=2\operatorname{Re}\operatorname{tr}[UTV]$, because $(TUXD^*)^*=-DXAXS_1X$ ($S_1^*=S_1$, $X^*=X$, $A^*=-A$);
- from $B$ alone: $\operatorname{tr}[VXD^*]-2\operatorname{Re}\operatorname{tr}[XEU]$.

Then subtract $\operatorname{Re}\operatorname{tr}(XC)$ and the charged share $2\cdot4/27=8/27$ of $3\sum_c\mathbb E|D|^2$ (here $[p^2]\sum_c\mathbb E|D|^2=4/27$, `stencil.py` L122). The result is row 1880 L35 exactly. HOLDS. The certified driver (`certify.py` L213-L232, called by `row1883_grid.py`) uses the equivalent form $\operatorname{tr}[AX_0A^*X_2]+2\operatorname{tr}[DX_0A^*X_1]+\operatorname{tr}[DX_0D^*X_0]+2\operatorname{tr}[EX_0A^*X_0]-\operatorname{tr}(CX_0)-8/27$, with $X(k+p)=X_0+pX_1+p^2X_2$. The doubled terms are conjugate pairs because $X_1^*=X_1$. HOLDS. Row 1883 L29 restates this integrand. HOLDS.

Bulk reductions used by row 1880/1883 (row 1868 L183-L200). I read each step.
- Existence and $g(0)=0$ (L183): the constant Cartan lift is a momentum shift of the two charged colours under the cover gauge $e^{x_2tT/3}$. The cell integral is shift invariant. HOLDS.
- Current cancellation (L192-L198): the terms linear in the physical multiplier $\lambda'$ in $G''$ are $2\lambda'$ times the $t$-derivative of the one-row multiplier derivative of $\tfrac12\log|\det S|$. That derivative vanishes identically on constant Cartan lifts (global conjugation at one, then the cover gauge). So the mixed kernel is $O(|p|)$ on the actual wave. With $\lambda'=O(p^2)$ from (2), the mixed term is $O(|p|^3)$ and the $\lambda'^2$ term is $O(p^4)$. HOLDS. The argument works in any gauge-covariant frame; symmetric frames are exactly gauge covariant ($g_ae^{a/2}e^xe^{a/2}g_b^{-1}=e^{a'/2}e^{\operatorname{Ad}_kx}e^{a'/2}$ with $k=e^{-a'/2}g_ae^{a/2}$), so it applies to the symmetric/raw functional that the stencil evaluates.
- Plane-wave lift (L200): (2) and $a_*=e^{ipx_1/3}/3$ agree in the middle value and the first forward differences through $O(p)$ (from (2): $B_j\approx ipv_j/9$, $w_{3j}\approx v_j/3$). So the difference is $O(p^2)$ per residue. The current-free functional's Hessian kills the constant 2-field and its pairings at $p=0$. The mixed error is $O(|p|^3)$. HOLDS.

### Step 5 (hand). Stencil columns D, E, C

On an axis-1 link at fine first coordinate $h$ the + wave has angle $e^{iph/3}/3=(1+iph/3-p^2h^2/18)/3+O(p^3)$. Every entry of $B$ is a signed integer combination of such angles. The Bloch row is the output, so the entry carries $e^{-ipc_0}$, $c_0$ the coarse first coordinate of the row cell; equivalently $h\to h-3c_0$ (`stencil.py` L70-L78). With $m_n=\sum\sigma(h-3c_0)^n$:
$$[p^0]B=\tfrac13m_0,\qquad [p^1]B=\tfrac i9m_1,\qquad [p^2]B=-\tfrac1{54}m_2 .$$
So $A=B_0/3$, $D=iB_1/9$, $E=-B_2/54$ (over DEN). For a second-derivative entry $-|h|^2$: $[p^2]|h|^2=(m_1^2-m_0m_2)/81$. This is invariant under $h\to h-c$, so $C$ needs no translation, and $C=C_2/81$; the same for $N$. These are the divisors $3,9,54,81,81$, the factor $i$ and the minus sign of row 1880 L39 and `guide.py` L35-L39. HOLDS. Length: all direction-2 paths have $f_0=3$, so $D_0=0$, and $\mathbb Ef_1=0$, so $[p^2]\mathbb E|D|^2=\mathbb Ef_1^2/81$ (`stencil.py` L104-L112). HOLDS.

### Step 6 (exact). Independent regeneration of the integer stencil

`ym4d-1868-check/exact_stencil_check.py` (standard library only, `python3 -I`, 0.65 s) rebuilds all six integer columns from my own path walk, my own tree table and my own Taylor rule. For $C$ and $N$ it uses the pairwise form $\tfrac1{162}\sum_{m,m'}\sigma_m\sigma_{m'}(x_m-x_{m'})^2$, not the moment form of `stencil.py`. It compares every (displacement, row, column) entry with `stencil.build()` in exact integers. Output `exact_stencil_check.txt`: 0 mismatches in each of S, B0, B1, B2, C2, N2 over 6284 keys; `length2` equal (23328). PROVED (exact): the stencil is the integer data of the Step 2-5 rules. (The rule itself is load-bearing through the hand derivation, not through this script.)

### Step 7 (float corroboration; not proof steps)

- **Test A, (8) against (1), independent data path.** `testA_formula1.py` computes $G=\tfrac12\log|\det S|-\log\det(D^TD)$ of row 1868 (1) on the $(6,3,3,3)$ torus by direct quaternion arithmetic: right exponential frames on all 648 links, the actual Wilson action, the actual normalised row $\log(\operatorname{unit}(M)V^{-1})$, the multiplier from least squares, the root-fixed gauge derivative. No tree, no raw row, no phase rule. Background (2) at $p=\pi$, $G$ split into neutral and charged blocks. $G''(0)$ from polynomial fits in $t^2$ on seven values of $t$ (`testA_formula1_fine.txt`, `testA_fit.txt`). Against row 1868's own replay of (8) (`replay1868_float.py`: the author's code verbatim, with SymPy replaced by a float shim `shim_sp.py`; output `replay1868_float.txt`, which also reproduces (9) to $10^{-15}$):

  | part, decrement units | test A (degree-4 fit) | replay of (8) | difference |
  |---|---:|---:|---:|
  | neutral | 0.6212104696 | 0.6212104700 (= 2257249/3633630) | $-3\cdot10^{-10}$ |
  | charged | −2.5920752298 | −2.5920752263 | $-3.5\cdot10^{-9}$ |
  | full SU(2) | −1.9708647649 | −1.9708647563 | $-8.6\cdot10^{-9}$ |

  The full finite SU(2) value of the replay, not obtained by row 1879 (F12), is $-1.97086475633$ (float). A factor error on the charged trace would show as an $O(1)$ difference here.
- **Test B1, my Bloch code against the author's finite code, $a_*$ lift.** `blochB.py` builds $S$, $B$, $C$, $N$ and the length at finite $p$ with exact phases, from Step 2 (no moments). At $p=\pi$, averaged over the two coarse momenta of the $(6,3,3,3)$ torus (`testB1_pi.txt`), it gives charged $-0.7325476230826$, neutral $2.1951270951271$. The author's replay run on the $a_*$ lift without current (`replay_astar.py`: the author's code with three changes only, namely the background profile, $v$ = weighted mean of $f$, and zero current; compare with `replay1868_float.py` by `diff`) gives $-0.7325476230820$ and $2.1951270951271$.
- **Test B2, stencil columns and $f(k)$.** `testB2_stencil.py` (`testB2_stencil.txt`): at seven momenta, the Taylor coefficients in $p$ of my finite-$p$ symbols match the stencil columns entrywise (max differences: S $9\cdot10^{-16}$, A $2\cdot10^{-16}$, D $1.5\cdot10^{-11}$, E $2\cdot10^{-12}$, C $1.7\cdot10^{-12}$, N $5\cdot10^{-13}$). $[p^2]F(k,p)$ matches `guide.integrand` to $\le2\cdot10^{-9}$ in the charged part and to all printed digits in the neutral part.
- **Test B3, $g(0)=0$.** Midpoint means of $F(k,0)$: $9.1\cdot10^{-2}$, $5.7\cdot10^{-3}$, $3.3\cdot10^{-4}$ at $N=4,6,8$ (`testB3_g0.txt`), with mean $|F_{\rm ch}(k,0)|\approx1.5$. The geometric decay fits an analytic periodic integrand with zero integral.

Chain: (1) is the Gaussian (row 1868 L34, standard coarea and orbit volume) → test A: the author's (8) code equals (1) on the finite torus → test B1: my Bloch code equals the author's code on the $a_*$ lift → test B2 and Step 6: the stencil equals my code's $p$-expansion. Each link is also covered by the hand steps above.

### Step 8. W5 after this check

Row 2024 (W5 (1), T4 item 3) left one input without a second-provider check: row 1868's (8), the current cancellation, the plane-wave lift and the stencil columns. All of these now HOLD (Steps 2-6), with the float tests of Step 7 as corroboration. No correction changes a number.

W5 now HOLDS at the ARGUED level, with this scope (unchanged from row 2024 W5 (2)): for the 4D SU(2) Wilson action, row 1860's ternary block (root-fixed tree chart, normalised quaternion path mean), the bare Gaussian decrement of the first step $j=0$, defined by (8) with box $\to\infty$ then $p\to0$, satisfies $b^0-c>0.2816$. Since $b^0$ is the same for every $y>0$, row 1860's single window $|b^0_j-c|\le1/16$ fails at $j=0$ for every $y$; the wider budgets $5/32$, $7/32$, $9/32$ also fail. It does not exclude a first-step offset (prefix), the CURV-L entry bracket $c+100/243\pm1/16$ (overlap, undecided), other parent actions, blocks or charts, a signed order-one regular part, or anything about the cumulative law.

What still separates W5 from PROVED (not in this row's scope, unchanged): the per-node interval bounds behind the 48-point grid (external integer run, about 15 percent replayed, no Lean kernel check), and the strip norm bound with its determinant identity (row 1883 L71-L162; check 1903 read but did not re-derive the identity). No Lean file is needed for this row: its load-bearing parts are hand algebra and one exact equality of integer tables, not a finite list of inequalities.

## Files

- `ym4d-1868-check/exact_stencil_check.py`, `.txt` — exact (stdlib) regeneration of the six stencil columns; all equal.
- `ym4d-1868-check/testA_formula1.py`, `testA_formula1.txt`, `testA_formula1_fine.txt`, `testA_fit.py`, `testA_fit.txt` — test A.
- `ym4d-1868-check/replay1868_original.py` (row 1868 L346-L493 verbatim, sha256 `ed009d4d…`), `shim_sp.py`, `replay1868_float.py`, `replay1868_float.txt` — the author's replay in floats.
- `ym4d-1868-check/replay_astar.py`, `replay_astar.txt`, `blochB.py`, `testB1_pi.py`, `testB1_pi.txt` — test B1.
- `ym4d-1868-check/testB2_stencil.py`, `testB2_stencil.txt`, `testB3_g0.py`, `testB3_g0.txt` — tests B2, B3.

## Verdict table

| Item | Verdict | Lines | Evidence |
|---|---|---|---|
| Derivation of (8): Wilson charged and neutral entries | HOLDS | row 1868 L160-L165, L172 | Step 2 (hand); test A |
| Derivation of (8): raw-row entries and measure $-m\sum\log r$ | HOLDS | L156-L158, L162, L166 | Step 2 (hand); test A. Remark: $3\sum\mathbb ED^2$ uses $\mathbb ED=O(t^2)$, true for the mean coarse angle; no number changes |
| Derivation of (8): current entries | HOLDS (float only; not re-derived by hand) | L167 | test A; not used in the bulk integrand |
| Formula (8) itself (trace, coefficients $\tfrac12$, 1, 3) | HOLDS | L168-L169 | Steps 2-3; test A (charged part agrees to $3.5\cdot10^{-9}$) |
| Charged-trace factor | HOLDS | L169; row 1880 L29-L35 | Step 3: realification gives coefficient 1 on the complex trace for both colours; charge 2 inside $d_i$; test A |
| Stencil column D | HOLDS | row 1880 L39; `stencil.py` L70-L78, L97, L116 | Step 5; Step 6 exact; test B2 |
| Stencil column E | HOLDS | same | Step 5; Step 6 exact; test B2 |
| Stencil column C | HOLDS | row 1880 L39; `stencil.py` L80-L99, L116-L121 | Step 5; Step 6 exact; test B2 |
| Integrand $f(k)$ and the certified form | HOLDS | row 1880 L35; `certify.py` L213-L232 | Step 4 (hand); test B2 |
| Bulk reductions ($g(0)=0$, current cancellation, plane-wave lift) | HOLDS | row 1868 L183, L192-L200 | Step 4 (hand); test B3 for $g(0)$ |
| Use in row 1883 | HOLDS | row 1883 L29 | Step 4 |
| W5 (row 1860 single window fails at $j=0$, Wilson) | HOLDS as ARGUED; integrand GAP of row 2024 closed | — | Remaining for PROVED: per-node interval bounds (no Lean), strip determinant identity |

RESULT: No FAILS and no GAP in the checked inputs: row 1868's formula (8), its entry rules, the charged-trace factor (coefficient one on the complex trace for both charged colours), the bulk reductions, the stencil columns D, E, C (exactly regenerated by independent code) and their use in row 1883 all HOLD, with a direct quaternion computation of formula (1) agreeing with (8) on the finite torus to $3.5\cdot10^{-9}$ in the charged part; W5 (row 1860's single window fails at $j=0$ for the Wilson action, scope as in row 2024) now HOLDS at the ARGUED level, and only the per-node interval bounds (no Lean kernel check) and the strip determinant identity stand between it and PROVED; no Lean file is needed for this row.
