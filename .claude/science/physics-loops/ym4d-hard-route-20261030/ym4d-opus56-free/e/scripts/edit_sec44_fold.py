# adds the sharper step (run 2456, CCCI/CCCII) to work/sec4-4.md, once
p='work/sec4-4.md'; s=open(p).read()
new = '''*A sharper step that keeps two partition functions (run 2456, Experiments CCCI and CCCII, lines 35835-36110; re-derived).* Its result:

**If n >= 12 and 2 log Z(n,2n,2n,2n) - log Z(2n,2n,2n,2n) <= 0.064, then on every box with sides >= 2n the top eigenvalue is simple and every other one is at most e^{-1/(200N)} times it, N = max(96,2n).**

For a < b put D_b(a;B) = log Z(a;B) - (a/b) log Z(b;B), and f_r(x) = log(1+x) - (1/r) log(1+x^r). This is the value of D_b for two levels with ratio x at time a, if r = b/a. It increases in x on [0,1].

(i) *Comparison with two levels (PROVED).* If D_b(a;B) <= f_r(x) with x < 1, then S(a;B) <= x, and D_h(t;B) <= f_{h/t}(x^{t/a}) whenever a <= t <= b <= h, t < h. *Proof.* Let p_0 >= p_1 >= ... be the normalized weights at time a, so D_b = -(1/r) log sum p_i^r. Choose u <= x with D_b = f_r(u) and put c = 1/(1+u), l = u/(1+u). Then sum p_i^r = c^r + l^r > 2^{1-r}.
So p_0^{r-1} > 2^{1-r}, that is p_0 > 1/2. From p_0^r + (1-p_0)^r >= c^r + l^r we get p_0 >= c, because the left side increases for p_0 > 1/2. This is S(a;B) <= u, and all other p_i are at most l. As a function of p^{r-1} the power p^{z-1} is concave for 1 < z < r and convex for z > r. So outside the interval (l,c) it lies below, respectively above, the chord through the values at l and c.
Multiply by p and sum over i. The sums of p_i and of p_i^r are the same as for the two numbers c, l. So sum p_i^z <= c^z + l^z for 1 <= z <= r, and >= for z >= r. Use this for z = t/a and z = h/a.

(ii) *One turn (PROVED).* If one side of B grows from b to h, giving H, then D_b(a;H) <= (h/b) D_h(a;B), because log Z(a;H) <= (h/b) log Z(a;B) and log Z(b;H) = log Z(h;B). With (i), a cap f_r(x) on D_b(a;B) becomes the cap f_r(y) on D_b(a;H), where f_r(y) = (h/b) f_{h/a}(x).

(iii) *The flow.* Go from b to b+1 with three turns, at the time a(b) = floor((8b+11)/14), then pass to the time a(b+1) by (i). Write the cap at (a(b); b^3) as x = e^{-z a(b)/b}. The hypothesis gives z = -2 log 0.0331 > 6.816 at b = 2n, because f_2(0.0331) > 0.032. Up to b = 96 the number z does not fall below 6.816, wherever one enters at an even b >= 24. For b >= 96 and z >= 6.815 one step gives z' >= 6.81 + (1+1/b)(z - 6.81).
So z >= 6.81 + b/(200N) for all b >= N, the cap at time a(b) is at most e^{-a(b)/(200N)}, and this is the claim. (Sides that have reached their final length are left alone; this only helps.)

The two numerical facts in (iii) are proved in run 2456 by a table checked in Lean and by six polynomials with positive coefficients. I did not read these certificates. I recomputed the facts directly from (i) and (ii) with 40 digits: z = 6.81644 at b = 96, and in every step a margin of at least 0.0075/b, for all b up to 3000 and for samples up to 10^8 (work/scripts/fold_threshold_check.py, fold_threshold_tail.py). For b -> infinity the step is a derivative, (2041) there, which gives 6.7994 in place of 6.81.
For large n alone the short argument (2041)-(2042) is enough, and I checked it by hand.

With the best path, for large boxes, this step reaches 0.0641 for the fold in the statement (work/scripts/renyi_optimum.c, GUIDE), so 0.064 is the end of the method. For the other shapes it allows (b/a) log Z(a;b^3) - log Z(b;b^3) <= 0.0061, 0.0145, 0.0266, 0.293, 0.668 at b/a = 4/3, 3/2, 5/3, 3, 4. In terms of S alone that is 0.0046, 0.0097, 0.0163, 0.103, 0.182, and 0.0326 at b/a = 2. The gain over (G1) is at most about 12 percent in S and three percent in size.

'''
mark='*It is weaker than the brief\'s inequality at the same largest box'
assert s.count(mark)==1 and 'A sharper step that keeps two partition functions' not in s
s=s.replace(mark,new+mark); open(p,'w').write(s); print('ok',len(s))
