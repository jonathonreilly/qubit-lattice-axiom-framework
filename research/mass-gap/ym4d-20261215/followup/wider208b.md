# WS208b. A fifth-power cost for stationary survivors

26 December 2026 UTC. Working extension of [SV208b §§1–6](survivor208b.md), with the same Wilson geometry, assumptions, normalization, limits and caveats. Every equation number below refers to that note. No independent verification. The [axial and transfer checks](survivor208b.py) cover the original comparison. The improved interpolation argument has no separate numerical verification.

## An optional wider wall spacing

Use the proof of SV208b, but also declare a cell bad if the action of the spatial plaquettes on either of its two axial end faces in either buffer exceeds $A n r^2$. These are given wall values. The same TM138 and repeated-transfer proof applies to each face separately, at cost $Ce^{-cnr^2}$ in place of $Ce^{-cnr^3}$, both ordinarily and in (9). With this change the power six in $e^{Cr^6}$ and $e^{-Cr^6}$ can be replaced by **five**, and the new mesh in §6 uses the fifth root. The conclusion (3) has error $CM e^{-cnr^2}$.

Here are details of the improved switch. In one row let $R=r+1$, with axial coordinate $x=0,\ldots,R$, remaining pair $u=(y,z)$. Write $S$ for the sum of squared spatial plaquette chords in the two replicas, $S_b$ for the wall-only part on the two end faces. First change the boundary frames on each end face so the total squared distances of its links from identity are at most $CR^2 S_b$. Indeed gauge a coordinate tree from a corner. Links not on its straight lines differ from identity by a strip with at most $R$ faces and each face appears at most $R$ times. Extend these changes by identity elsewhere. The resulting transverse end-face links are $B_{uv}$ and $C_{uv}$ for adjacent $u,v$. They are common to the pair.

For one replica put $H_{x,u}$ equal to axial transport from $0$ to $x$, $L_u=H_{R,u}$, and $T_{x,uv}=H_{x,u} U_{x,uv} H_{x,v}^{-1}$ for its transverse links. By peeling axial plaquettes and Cauchy,
$$
 \sum_{x,uv}|T_{x,uv}-B_{uv}|^2\le C R^2 S,
 \quad \sum_{uv}|L_u-L_v|^2\le C(R S+R^2 S_b).
$$
In the second estimate use $T_{R,uv}=L_u C_{uv} L_v^{-1}$ and the single terminal strip bound $\sum_{uv}|T_{R,uv}-B_{uv}|^2\le R S$. Also $L_u^{(1)}=L_u^{(2)}$ on the perimeter. Summing their differences from the side $y=0$ and using Cauchy gives
$$
                \sum_u |L_u^{(1)}-L_u^{(2)}|^2
                          \le C(R^3 S+R^4 S_b).
$$

Choose one auxiliary Haar quaternion $q$ for the whole row and cell, common to the two replicas. For $0\le x\le k=\lfloor R/2\rfloor$ use the same geodesic $G_x$ from identity to $q$ at constant speed. Thereafter put
$$
 G_x(L)=q\exp\left(\frac{x-k}{R-k}\log(q^{-1}L^{-1})\right).
$$
Use shortest logarithms off the antipodal set, choosing a measurable branch there. The frame at $(x,u)$ is $G_x(L_u)H_{x,u}$ after the initial boundary adjustment. It is identity at both axial ends relative to that adjustment and common on the sides. On the unit three-sphere
$$
 E_q |\log(q^{-1}L^{-1})-\log(q^{-1}J^{-1})|^2\le C|L-J|^2.
$$
Indeed integrate along a shortest arc between the two inverse endpoints. Almost every $q$ avoids the moving pole on that arc. In polar angle $a$ the derivative norm of log is $\max(1,a/\sin a)$, square-integrable against $\sin^2 a\,da$. Apply Cauchy on the arc and Haar invariance at each point, then compare arc length with chord. The exponential is Lipschitz on the radius-$\pi$ ball by its smooth derivative.

Consequently the mean sum of squared transverse errors from identity is at most $C(R^2 S+R^3 S_b)$ by the two strip bounds, summing the frame differences at adjacent $u,v$ over $x$. The axial links become $G_x(L_u)G_{x+1}(L_u)^{-1}$. In the first run these coincide in the two replicas. In the second they are conjugates by $q$ of the exponential of the negative logarithm divided by $R-k$. Summing the mean squared differences therefore costs $C R^{-1}\sum_u |L_u^{(1)}-L_u^{(2)}|^2$. Altogether, in place of (5) the paired spatial cost is at most
$$
                     C(R^2 S+R^3 S_b).
$$
To use the bound deterministically, select the first in a countable dense list of nonpolar $q$'s satisfying twice the upper with an enlarged absolute constant. The choice exists by the mean estimate and continuity off the finite pole set. For a zero upper the continuous nonnegative cost vanishes off the poles. The selection uses only the unordered raw row pair of this cell. Conditional on raw spatial data it changes private temporal Haar variables by translation. Common boundary transports computed in this cell's frame remain fixed under every block exchange. Different choices on adjacent cells do not change the raw wall. Each affected temporal face is computed in the frame of its unique private cell and a wall-only face is unchanged.

It follows on good cells that $S_i^K\le C r^2\sum_{l,\pm} S_{i,\pm}^{(l)}+C_A n r^5$. Use $c/r^2$ instead of $c/r^3$ in (6), leaving its right side unchanged. The exceptional threshold becomes $A'nr^5$ and the reciprocal-moment cost $\exp(C r^5|I|)$. This proves the indicated improvements by the same expansion.
