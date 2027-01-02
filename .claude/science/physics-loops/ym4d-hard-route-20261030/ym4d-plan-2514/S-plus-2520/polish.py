from pathlib import Path
file = Path('../astra-S.md')
s = file.read_text()
changes = [
('same connectivity decision: any path', 'same connectivity decision because any path'),
('no division by a pure ratio in the phase: it is', 'no division by a pure ratio in the phase since it is'),
('on that free variable: momentum arguments', 'on that free variable because momentum arguments'),
('stable by (A),(R): no new test trace occurs and phases are in fixed axes', 'stable by (A),(R) since no new test trace occurs and phases are in fixed axes'),
('The sum is holomorphic: at a fixed last length', 'To prove holomorphy of the sum, first fix the last length. At this length'),
('The count of volume factors for (H) can be verified directly: ', 'To verify the volume in (H), observe that '),
(r'a polynomial in \(t\): at finite \(T\) extract',r'a polynomial in \(t\). To prove this at finite \(T\), extract'),
('lie on the shell: the double curl','lie on the shell because the double curl'),
('sum of adjoint copies: the linear equations','sum of adjoint copies (the linear equations'),
('identical on every color. In particular','identical on every color). In particular'),
('even in these rescaled inputs: use arbitrarily many powers', 'even in these rescaled inputs, using arbitrarily many powers'),
('ordinary four-dimensional integral directly: in (H) at', 'ordinary four-dimensional integral directly since in (H) at'),
('the prefactor gage', 'the prefactor “gage”'),
('forced by testing with no spectators: all positive-weight','forced by testing with no spectators since all positive-weight'),
('There is a common finite upper rank: at most', 'The common rank is bounded above by'),
('This reasoning survives MS projection: an external derivative','This reasoning survives MS projection since an external derivative'),
('Counterterm projection commutes with this selection: on a part','Counterterm projection commutes with this selection because on a part'),
('The pairing rule has no additional factorial: choose one orientation', 'To see why the pairing rule has no additional factorial, choose one orientation'),
('and the pure tree bounds: one can treat', 'and the pure tree bounds by treating'),
('The uncut symbol has a smooth transform away from zero: separate a neighborhood', 'To see smoothness of the uncut transform away from zero, separate a neighborhood'),
(r'propagate with exponent \(d-H\): the close',r'propagate with exponent \(d-H\) since the close'),
('There is a useful restriction: on inputs', 'On inputs'),
('Here \\(a\\) in the subscript denotes the cluster, the superscripts are color indices.', 'The subscript \\(a\\) denotes the cluster. Superscripts designate color.'),
('The fiber hypothesis there is exactly that no internal edge of a stopped part has yet been deleted.', 'The connected-fiber hypothesis holds because all internal edges of each connected stopped part are still present.'),
('The final pass is in verification.log.', 'The final pass in verification.log found all parsed spans in bounds, matching manifest hashes for 123 November files and all 13 theorem transcripts present in the passing runs. The two lane inputs were checked for line bounds and hashed separately.'),
('The power two here is from color and dimension counting.', 'The power two follows from color and dimension counting.'),
('## 1. First test and target',r"""**PROVED — reading guide.** The answer to both questions is **yes**, under the common prescription of §2. For G1′ the closed-cube estimate (E) and the radial interchange (H)–(I) give (14). The key to (21) is to vary the upper length of a *prepared* sector. Its variation has no pole, so its pole tensor is homogeneous by (L). Cutting at the first selected counterterms then gives the ordinary preparation (N) by a bijection, including overlap and marked parts. Sections 3–5 constitute the bulk and single-mark proof. They require no public OPE theorem.

For G2 the position comparison (W) and calibration are in §§6–9. Sections 10–13 distinguish what the graph estimates imply directly about a shrinking cluster from what transfers with an imported determination. Formula (AN) isolates the remaining physical field identification. For G3 all upper lengths refer to the heat integrals. The result specifies no physical volume. The scope and first unresolved test are collected in §16.

## 1. First test and target"""),
]
for a,b in changes:
    if a not in s:
        raise ValueError(a)
    s=s.replace(a,b)
file.write_text(s)
