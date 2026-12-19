import R2221.Bridge

/-! Row 2221 check file: verbatim statements of the main declarations, and a sorry control. -/

open GapChain.R2221

#check @GapChain.R2221.labelled_word_family
#check @GapChain.R2221.labelled_two_window
#check @GapChain.R2221.uniform_prefactor_free_ratio
#check @GapChain.R2221.moving_vector_bound
#check @GapChain.R2221.stress_is_scalar_at_spacing

-- Control: a Stage 0 composition theorem that rests on placeholders must show sorryAx.
#print axioms GapChain.massGap_of_mNeutral
-- The committed Stage 3b exact-type theorem, for comparison.
#print axioms GapChain.Stage3b.expClusters_of_kappaSeed
#print axioms GapChain.R2221.stress_is_scalar_at_spacing
#print axioms GapChain.R2221.uniform_prefactor_free_ratio
#print axioms GapChain.R2221.labelled_two_window
#print axioms GapChain.R2221.moving_vector_bound
