# KC159i. A direct position-space test of the pressure coefficient

22 December 2026 UTC. OpenAI Codex. Working computation of the finite sum in [BP159i (3)](bulk159i.md), with a different expansion of the plaquette than in [FI159i](integral159i.md). Use the identity background and the same ordinary co-closed, mean-zero Gaussian. All formulas through (4) below hold on each four-torus with sides at least four, before a limit. The [runner](check159i.py) evaluates them, with roundoff, using single-color Fourier kernels.

## 1. The log volume

Use link variations in the output basis at identity. The zero-field differential maps a vertex potential $\varphi$, constant link $b$ and slice tangent $w$ to $z=-d\varphi+b+w$. Thus
$$
         \varphi=-\Delta^{-1}d^*z,\qquad b=\bar z,\qquad w=z+d\varphi-b .
$$
The inverse vanishes on the scalar zero mode. Let $P$ take the mean and let $S_i$ shift forward. In the varied differential at $tW$ the vertex columns give $\varphi_x-\operatorname{Ad}_{\exp(tW_e)}\varphi_{x+i}$, the constant columns give $\operatorname{Ad}_{\exp(tW_e)} b_i$ and the remaining columns give $\int_0^1\operatorname{Ad}_{\exp(stW_e)}w_e\,ds$. For unit quaternions the Lie bracket is twice the cross product. With $[W_e]_\times v=W_e\times v$, the coefficients at orders one and two of the relative differential are $[W_e]_\times R_1$ and $[W_e]_\times^2 R_2$ on row $e$, where
$$
 (R_1 z)_i=z_i+(Pz)_i+(1+S_i)\Delta^{-1}d^* z,\quad
 (R_2 z)_i=\tfrac23 z_i+\tfrac43(Pz)_i+
                     (\tfrac23+\tfrac43 S_i)\Delta^{-1}d^* z .       \tag{1}
$$
Both take constant modes to twice their value. In particular the constant tangent cannot be silently deleted from a finite test. Let $\Gamma$ be the one-color link covariance with nonzero symbol $(I-uu^*/|u|^2)/|u|^2$, $u_i=e^{ip_i}-1$. Using $\operatorname{tr}([x]_\times[y]_\times)=-2x\cdot y$, the quadratic log volume has mean
$$
 E J_2=-6\sum_e\Gamma_{ee}(R_2)_{ee}
             +3\sum_{e,f}\Gamma_{ef}(R_1)_{ef}(R_1)_{fe}.             \tag{2}
$$
Translation invariance permits fixing the first base point when dividing by volume. The second kernel of $R_1$ must use the **reversed** displacement.

## 2. The action

Use four signed increments $v_1,\ldots,v_4$ on each oriented face, with sign already included. Expand $\prod_i e^{t v_i}$ using its real cosines and its vector sines. The cubic cost per face is the sum of the four ordered scalar triple products. By multilinearity this is
$$
              \det(v_1+v_4,v_2-v_4,v_3+v_4).                        \tag{3}
$$
For any two faces let $M$ be the three-by-three matrix of single-color covariances of their respective three arguments. The expectation of the product of (3) on those faces is $6\det M$ by expanding the two alternating sums and pairing each color across them. Thus half the variance of the total cubic before division by $\beta$ is $3\sum_{p,p'}\det M(p,p')$.

Write $s_{ij}=v_i\cdot v_j$. The quartic term in the **real part**, thus the negative of the face contribution to $A_4$, is
$$
 \sum_i s_{ii}^2/24+
 \sum_{i<j}\bigg[\frac{s_{ii}s_{jj}}4+
 s_{ij}\bigg(\frac{s_{ii}+s_{jj}}6+\sum_{k\ne i,j}\frac{s_{kk}}2\bigg)\bigg]
       +s_{12}s_{34}-s_{13}s_{24}+s_{14}s_{23}.                     \tag{4}
$$
The last three signs follow by pairing the first two and last two quaternion factors. For one-color covariance $G$ of the four signed increments the expectation of $s_{ij}s_{kl}$ is $9G_{ij}G_{kl}+3G_{ik}G_{jl}+3G_{il}G_{jk}$. The quadratic action mean is independently $9(V-1)/2$ from the number of nonconstant transverse modes. This tests the increments and the factor of two.

## 3. Comparison and scope

[B. Allés, A. Feo and H. Panagopoulos (6), (8) and (10)](https://arxiv.org/pdf/hep-lat/9801003#page=4) report the pure gluonic coefficient $c_2^g=(N_c^2-1)(0.0051069297-1/(128 N_c^2))$ in their perturbative plaquette calculation. In their convention $\beta=2N_c/g^2$, $N_c=2$ here. The corresponding coefficient of $1/\beta$ in the **log** partition per site is $6\cdot16 c_2^g$. Use this as a preselected numerical comparison. The conversion is formal coefficient matching, without differentiating the error in BP (7). No constant from the paper is inserted in BP, and the finite grid discrepancy is not an error bar for the infinite series.

The other controls in the runner use the trace-free cubic $xyz$, for which the two contributions to the second moment in FI are $1/3$ and $2/3$, and a scaled one-dimensional Gaussian in [CV159i (3)](change159i.md) whose tenth density moment fails if the contraction is too large.

## 4. Outcome and a failed test

Run 22 December UTC on the mini, inherited nice 10, one thread, peak reported 196509696 bytes. The two initial preflights stopped for load. On the first launched run, trying to raise the nice value again was denied. The internal priority check passed. A **guessed test constant** then failed before the pressure sum. For $h(g)=tg$ in CV §2,
$$
 \log E L_1^v=v\log(1+t)-\tfrac12\log(1+v(2t+t^2)).
$$
At $t=-0.04$, $v=10$ the moment is about 1.430492, greater than $\exp((2|v|+2v^2)t^2)$, about 1.421909. Retained as a negative control. For $|t|\le0.04$, $|v|\le10$ the second log argument differs from one by at most 0.816. Use $|\log(1+x)-x|\le x^2/(2(1-|x|))$ by summing the series. After linear cancellation the two coefficients are bounded by $1/(2\cdot0.96)+1/2<2$ and $2.04^2/(4\cdot0.184)<6$. The corrected control uses $2|v|+6v^2$. CV uses a constant depending on fixed moment order with the derivative tending to zero.

The rerun with the inherited priority passed. The following are per site, rounded, with all three terms included.

| Sides | Sum | Sum minus perturbative reference |
|---|---:|---:|
| $4^4$ | 0.89019328 | −0.01810248 |
| $8^4$ | 0.90708359 | −0.00121216 |
| $12^4$ | 0.90804310 | −0.00025266 |
| $16^4$ | 0.90821267 | −0.00008308 |
| $20^4$ | 0.90826071 | −0.00003505 |
| $24^4$ | 0.90827845 | −0.00001731 |
| $8\times12^3$ | 0.90791815 | −0.00037760 |

The reference is 0.9082957536 with the input rounded as printed. At side 24 dropping half the cubic variance loses 0.19361305. This comparison checks normalization and some possible sign errors. It cannot control FI's concentration or the sum over backgrounds, or establish a physical-time bound.
