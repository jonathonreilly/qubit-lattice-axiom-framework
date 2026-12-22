# HX156i. Complete holes for arbitrary low unit vectors

22 December 2026 UTC. OpenAI Codex. Working proof. This removes the uniform integrability requirement of [EX156i (2)](exchange156i.md) for the count below, with new powers and a smaller probability exponent. The important change is to exchange **one half** of the two paths in each of two separate tests. The tests use opposite distant pins. No bound on the second-path ordinary score under the first pin is assumed.

## 1. Result

Use the stationary Wilson SU(2) cylinder, size assumptions and holes of [PC156i §1](products156i.md). Take the actual positive Perron-normalized transition $P$ on the stationary row law as in [LD155i](linear155i.md), $d(f)=\langle f,(1-P)f\rangle$. Keep just the exterior $S$ after deleting $K\ge1$ complete closed spatial cubes of fixed side $h$ on the translated grid of spacing $16h$. Thus $16h\mid s$, $s>300\lceil\beta^{1/3}\rceil$. For large $\beta$ and every square-integrable gauge-invariant row reading,
$$
 \boxed{\quad
 E\operatorname{Var}(f\mid S)
 \le C_h D \exp(C_h K n^{-1/8})d(f)
             +C_h K e^{-c_h n^{1/64}}\|f\|_2^2,
 \qquad n\asymp\beta^{1/48},\quad D=100\lceil\beta^{1/3}\rceil .\quad} \tag{1}
$$
In particular if $\beta\to\infty$ and $\liminf(\log j)/\beta>0$ at inverse spacing $j$, for any fixed finite $H$ and **all** unit vectors in $P\ge e^{-H/j}$ the squared error tends uniformly to zero for
$$
                            K\le\beta^{1+1/400}.                    \tag{2}
$$
Indeed the positive band is gauge invariant, $d(f)\le H/j$ and $K n^{-1/8}=O(\beta^{1+1/400-1/384})=o(\beta)$. No products, flags or interior tree links have to be read for this conclusion. No running is asserted for any issued family.

## 2. The rough half exchange

Retain temporarily the forest, hence $S_0$ of PC. Its conditional prediction agrees with that from $S$ by PC §2. Draw the two complete paths $A,B$ independently given $S_0$. Use the scales and trees of [SF156i (2)](flux156i.md). At all selected centers on **both** paths require
$$
               e_l(i)\le C_h l^2\delta,\qquad l=2h+2,n,M .          \tag{3}
$$
Call this event $G_0$. With either $A_D$ or $A_{-D}$ fixed the probability of failure is at most $C_h K e^{-c_h n^{1/64}}$, by [HP155i (1)–(2)](power155i.md), PC and time reflection. Take $p=4-1/2048$, $x=n^{1/64}=\beta\delta^2$. Indeed $\beta^{1/8192}\le C n^{1/64}$. Use $h$ fixed throughout.

Let $a_i,b_i$ be the tree logs, $q_i$ the missing disk log discrepancy $b_i-a_i$ of the central hole as in EX, $u_i$ the linear extension of $q_i$ in [CX156i (1)–(2)](current156i.md), $V_i=du_i$, $H_i=H_{n,i}(q_i)$. On $G_0$ the EX bounds apply:
$$
 \|q_i\|_2\le C_h\delta,\quad
 \|da_i\|_{2,Q_n}+\|db_i\|_{2,Q_n}\le C_h n^2\delta,\quad
 \|C_i\|_{2,Q_n}\le C_h n^{3/2}\delta,\qquad
 C_i=\sum_{j:\,|z_j-z_i|_\infty\le2n+2} O_{ij} V_j .                  \tag{4}
$$
Here $O_{ij}$ is the common disk frame rotation of EX §4. We still have $M/n\to\infty$ and $M^{18}\delta=O(n^{-3+1/128})$, enough for all its local Taylor estimates.

Write a half path as all links strictly off the disk on that side, including the incident temporal links. For the first test keep **both middle rows** and both positive halves unchanged. Exchange the two negative halves, applying exactly the off-disk increments of EX §3 on them before attaching them to their new disks. Thus the old $B^-$ gets $-u_i$ and now meets $A_0$, and $A^-$ gets $+u_i$ and meets $B_0$. Denote the new first path by $\widehat A^{+}$. For the second test exchange only the positive halves, giving $\widehat A^{-}$ with its old negative half. Neither test is composed with the other.

To check the density use the two stationary path windows $[-T,T]$, $T>D+M$. At fixed record the common disk coordinates are fixed and the two sets of free disk links use separate probability Haar reference. The joint density up to constants is the product of the two Wilson weights with the spatial half weights at the four far ends and one Perron eigenfunction per end. This follows by telescoping the stationary transition. Permuting a whole half permutes the far-end factors, so their product is unchanged. At fixed disks apply the temporal-then-spatial triangular changes of EX, using the original frames and then permuting the halves. The reference is preserved. The row $A_{\pm D}$ on the kept side is unchanged, so the density comparison also holds under that pin. Using windows avoids treating an infinite tail as a finite set of changed links.

For either test the increase of the unscaled action sum is at most
$$
                              C_h K\delta^2\qquad\text{on }G_0 .     \tag{5}
$$
Here and in the next calculation we detail how to restrict the full exchange estimates. In a half being moved, the row of the receiving path provides exactly the disk change $\pm q_i$ as seen from the original one. The two disk actions together are unchanged. For all faces on the moved side use EX (6), restricting the pairing to that side, with either half weight or zero on disk faces. The linear half of the calculation uses the old curl difference $Z_i=d(b_i-a_i)$ and the quadratic part uses $C_i$, still with coefficient one. The primitive for $Z_i-C_i$ has zero disk trace after the same $O_h(M^5\delta^2)$ per-edge correction as in EX §4. Extend its corrected restriction by zero into the opposite half. Its curl belongs to CX's $L$ with zero disk faces, so in this pairing $V_i$ can be replaced by $H_i$ exactly after the correction. This costs $O_h(K M^{18}\delta^3)$ in all including the Taylor errors. Now $\|H_i\|_2\le C_h n^{-2}\delta$ and (4) give (5). No small flux has been used.

## 3. The flux after joining halves

For either path $Y$, write $L_i(Y)$ for the linear functional $q\mapsto\langle d y_i,H_{n,i}(q)\rangle$ in its own tree frame. Write $L_i^\pm$ for the restrictions to the two sides, giving each half of the disk-face pairing. Thus $T(Y)=\sum_i\|L_i(Y)\|$ in SF. On $G_0$ one has
$$
 \begin{split}
 e_M(\widehat A^\pm,i)&\le C'_h M^2\delta ,\\
 \|L_i(\widehat A^\pm)-L_i^\pm(A)-L_i^\mp(B)\|
                         &\le C_h n^{-1/2}\delta .                  \tag{6}
 \end{split}
$$

For the first line, on a patch of side $n$ in the changed region the total second norm of the linearized face increments is $O_h(n^{3/2}\delta)$. To see this, use the frame of any contributing center there and convert the others to fixed rotations at their roots as in EX §4. All centers meeting the patch are within $3n+2$ of one another. Their $Q_M$ trees cover it for large $n$. In the common root convention apply CX (4) to the overlapping curls, using a larger comparison box of radius $8n$ if needed. The estimate concerns only the linear increments. The old chords are kept in the estimate at their actual sizes. On each face the additional error in the new chord in the old frame is $O_h(M^9\delta^2)$ by the ordered expansion of EX §4. It fits the patch bound after taking the second norm. Only a strip of thickness $n+1$ changes, so $O((M/n)^3)$ such patches cover its intersection with $Q_M$. Their second norms combine in squares for a tiling. The increment cost $O_h(M^{3/2}\delta)$ fits the first line of (6) by (3) on the two halves. Disk faces can also be taken directly from $A$.

For the second line the old trees of the two paths coincide on the disk, since the disk trees use the forest and exterior only. Keep the disk and vertical frames of $B$ fixed initially on the incoming side. In that frame the change of the face array on $Q_n$ is $-C_i$ to within $O_h(M^9\delta^2)$ per face, including the replacement disk, with its half weight. The new tree differs from the old one only by the changes to the temporal transport above each disk vertex. Each such segment here has length at most $n$ and each link moves by $O_h(n^4\delta)$ by the absolute increment bound of EX §4. Thus the rotation on each face changes by $O_h(n^5\delta)$. The chord before this frame change is $O_h(M^4\delta)$ pointwise. Passing between the imaginary chord and the log curl in either tree costs $O_h(M^8\delta^2)$ by (3) and the first line of (6). The kept side is unchanged in its own tree. This proves the second line by (4) and the bound $C_h n^{-2}$ for $H_{n,i}$ on a unit input. In particular
$$
               T(B)\le T(\widehat A^+)+T(\widehat A^-)+T(A)
                                       + C_h K n^{-1/2}\delta ,      \tag{7}
$$
since adding the two unperturbed mixed functionals gives $L_i(A)+L_i(B)$. The algebra uses the entire jump, including both disk halves.

## 4. Two different pins pay for the exceptional sets

By (5), (6) and SF (3), for either sign separately,
$$
 \begin{aligned}
 \Pr\{G_0,\ T(\widehat A^\pm)> C_1 K\delta n^{-1/6}\mid A_{\pm D}\}
 &\le \exp(C_h K\beta\delta^2-c K\beta\delta^2 n^{1/6})\\
 &\le e^{-c'K n^{1/64}} .                                         \tag{8}
 \end{aligned}
$$
Use SF with the enlarged fixed constant $C'_h$ of (6). The image lies in its small-action test. This is where the excess power of $n$ in SF is needed. The original $T(A)$ with $G_0$ obeys the same last bound directly. No estimate in (8) conditions on both pins.

Take the symmetric event $G$ of (3) and $T(A),T(B)\le C_2 K\delta n^{-1/6}$, increasing $C_2$ according to (7). Its complement lies in a union of a fixed number of events, each having conditional probability at most $a=C_h K e^{-c_h n^{1/64}}$ given **one** of $A_{\pm D}$. On each such event $E$, use the appropriate pin to obtain
$$
 E[1_E |f(A_0)|^2]\le
       2 E|f(A_0)-f(A_{\pm D})|^2+2a\|f\|_2^2
                     \le4D d(f)+2a\|f\|_2^2 .
$$
The same total bound on $G^c$ holds for $B_0$ by symmetry, even though the auxiliary tests used to bound it were not symmetric.

Finally do the **full** EX exchange on $G$. This one exchanges the complete middle rows and keeps $A_D$ fixed. Its unscaled action increase is at most
$$
        C_h\left(K n^{-1/2}\delta^2+
                \delta(T(A)+T(B))+K M^{18}\delta^3\right)
                   \le C_h K n^{-1/6}\delta^2 .
$$
Indeed use EX (6) after replacing $V_i$ by $H_i$, (4) for the overlapping increments and the definition of $T$ for the old curl difference. Since $\beta\delta^2=n^{1/64}$ this costs at most $C_h K n^{-1/8}$ in the exponential. In $E|f(A_0)-f(B_0)|^2$ on $G$ insert $f(A_D)$ and apply the density comparison to the second term exactly as in EX §5. Add the failure estimates and divide by two. This proves (1).

This result controls the loss on deletion. The dimension and physical heat of what remains on the row have not been bounded. [GD155i](scalar155i.md) is a warning about that inference. Independent verification is open, in particular of (5)–(8).
