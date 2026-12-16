# Strong-angle localization in the entire compact defect-tilted actual Wilson block

R25, 16 December 2026 UTC, same-lineage addendum to [AS25](alt25.md). Uses precisely AS25.3's finite cut certificate and AS25.2's actual normalized all-period surgery with its true decoder hypotheses. No additional external arithmetic claims.

## AS25.4. Actual tilted-block strong-angle localization with true thermal and Perron normalizers

The tight bracket gives more than an activation rate. Work in the *entire-period* precisely fixed true-zero affine face-syndrome virtual block D=D_0,f, with its own top r_D. In the unsigned representative coordinates let s=pi-theta be the ordinary central face angle. Let B be the invariant slice event `s<=8/5 or s>=12/5`. The polynomial F in AS25.9 exceeds 159/100 whenever B holds. To verify this globally put xl=(8/5)^2, xr=(12/5)^2, note F''=2B0-x/120>0 on [0,xl], F'(xl)<0, hence F decreasing there. F' is concave and strictly positive at xr and 10, hence F increasing on [xr,10]. The two exact rational endpoint values F(xl),F(xr) exceed 159/100 (approximately 1.59172698 and 1.60963278, checked with integer fractions). Therefore a simultaneous mark of B on every slice of the D trace costs signed action at least (159/100)P across its fixed 6051P marked faces. The same SR22.1 argument gives

    Tr[(1_B D 1_B)^P] / Z_(1,0)(P)
        <= (C beta^[(3/4)6051+9*6051/(2L)] exp[-(159/100)beta])^P.

Denote the operator on the left by D_B, and the single-step bound by v_B,L. The fixed-cutoff trace root against the full hard-temporal top lambda yields `||D_B||/lambda<=v_B,n`. But AS25.7 already gives `r_D/r_G>=exp[-(79/50+o(1))beta]` on any exponential n trajectory, and r_G/lambda>=1-2delta by VT23.5. The true normalized D transfer R_D=D/r_D is PSD; D_B has the same nonzero spectrum as D^(1/2) 1_B D^(1/2). In a spectral band Pi_rho=1_[rho,1](R_D), rho>0, positivity R_D>=rho Pi_rho and the AB24.2 product argument give

    ||Pi_rho 1_B Pi_rho|| <= rho^(-1) ||D_B||/r_D
                  <= rho^(-1) exp[-(1/100-o(1))beta].          (AS25.12)

In particular the true D Perron single-slice mass of B tends exponentially to zero (rho=1). The same restriction applies to all normalized states in any fixed positive tilted spectral band, without multiplying by rank. This is not a statement about the original neutral (untilted) states.

For the true finite thermal D law at u=exp(d beta+o(beta)), use the full-period transport in AS25.2 at one fixed sufficiently large m with trial energy <79/50, not only its trace-root limit. VT23.5 gives `Tr A_G^u/Z_(1,0)(u)>=p_u>=1/16` eventually. PS24.2 generalized as above then gives `(Tr D^u /Tr A_G^u)^(1/u)>=exp[-(79/50+o(1))beta]`: the tau_u loss is o(1) by VT23.5 and Tr A^u<=Z_(1,0)(u), so Jensen remains valid. The exact thermal marginal is `Tr[(D^(1/2)1_B D^(1/2)) D^(u-1)]/Tr D^u`. Schatten common-period Hölder using the same nonzero spectra with D_B and the actual finite D denominator proves

    Q_D,u(B) <= (Tr D_B^u /Tr D^u)^(1/u)
              <= exp[-(1/100-o(1))beta].                     (AS25.13)

Thus both actual entirely defect-tilted laws put probability tending to one on a definite O(1) central strong-angle interval bounded away from 0 and pi, not merely outside a weak chart. This uses a fresh tilt normalizer on *each* law, and no independence between slices. It still does not compare the interiors of the two tilted angle distributions or their free energies. It does not apply without further bounds to a finite-length virtual excursion with neutral endpoints, nor to a full soft-fugacity ensemble with other defects. This provides a concrete restricted region for further compact-core collar comparisons (rather than expanding about the flat vacuum).

Source provenance, sampling/replication costs, gapless controls and normalization limitations are as in AS25. Entire-period localization of a single activated affine syndrome is not a bound on thermal-minus-Perron differences there, on arbitrary finite virtual tubes, or a physical continuum claim. Next: use this restricted interval to compare the actual two tilted saddle-core laws with their connected normalizers or derive a distinct continuous-sector coercive bound. Same-lineage only.
