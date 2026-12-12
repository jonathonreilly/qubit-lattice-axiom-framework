# Materialize a positive certificate from the supplied negative control.
# Run on R2328_negcontrol.lean. Keep the coefficient 30 unchanged.
# Print axioms for all declarations, including the three negated outcomes.
{
    if ($1 == "theorem" && $2 ~ /^gauss_L(32|64|128)$/) {
        sub(/= true :=/, "= false :=")
    }
    print
    if ($1 == "theorem") {
        print "#print axioms " $2
    }
}
