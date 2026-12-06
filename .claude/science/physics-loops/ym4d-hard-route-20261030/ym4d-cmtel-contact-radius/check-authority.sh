#!/bin/sh
# Inspect the pinned Git objects without changing a checkout. Run with sh.
set -eu
export LC_ALL=C GIT_OPTIONAL_LOCKS=0

if [ "$#" -ne 1 ]; then
    echo "Usage: sh check-authority.sh OCTOBER_CHECKOUT" >&2
    exit 2
fi
checkout=$1
pin=3456e5e75cf8d4cd558955a5c7638fba2d68f464

hits=$(git -C "$checkout" grep --threads=1 -n -F clearance_through "$pin" -- YM/Contacts)
locations=$(printf '%s\n' "$hits" | cut -d: -f2,3)
expected=$(cat <<'END_LOCATIONS'
YM/Contacts/Harvest/Reader.lean:58
YM/Contacts/Harvest/Reader.lean:94
YM/Contacts/Harvest/ReadingToll.lean:69
YM/Contacts/Solstice/Legal.lean:55
END_LOCATIONS
)
if [ "$locations" != "$expected" ]; then
    echo "The literal clearance_through occurrences differ from the cited set." >&2
    exit 1
fi
printf '%s\n' "$locations"

# Check the expression or bound at each anchor, without running Lean.
while IFS='|' read -r path line fragment; do
    source=$(git -C "$checkout" cat-file blob "$pin:$path")
    actual=$(printf '%s\n' "$source" | sed -n "${line}p")
    case "$actual" in
        *"$fragment"*) ;;
        *) echo "Source witness differs at $path:$line" >&2; exit 1 ;;
    esac
done <<'END_WITNESSES'
YM/Contacts/Harvest/Reader.lean|57|r.ceiling ≤ M.clearance (∑ i,d i+0)
YM/Contacts/Harvest/Reader.lean|58|lemma clearance_through
YM/Contacts/Harvest/Reader.lean|92|j:Fin (levels d i.val)
YM/Contacts/Harvest/Reader.lean|94|r.clearance_through hA i.val j.isLt
YM/Contacts/Harvest/ReadingToll.lean|68|Fits M φ j.val f
YM/Contacts/Harvest/ReadingToll.lean|69|r.clearance_through h i.val j.isLt
YM/Contacts/Harvest/ReadingToll.lean|77|hx.drop
YM/Contacts/Harvest/ReadingToll.lean|79|hx.outputs
YM/Contacts/Solstice/Legal.lean|55|r.clearance_through hs i.val w'.isLt
YM/Contacts/Harvest/Route.lean|92|ceiling:= r.ceiling
YM/Contacts/Harvest/Route.lean|94|length b:=r.length b.val.1
YM/Contacts/Layers/Signed.lean|51|Against.row M hT (e-g)
YM/Contacts/Layers/Signed.lean|66|.replaces v
YM/Contacts/Layers/Overrides.lean|103|M.basis.ope
YM/Contacts/Layers/Overrides.lean|108|exists_nat_gt
YM/OPE/Splitting/Detector.lean|78|if Injective z
YM/OPE/Splitting/Detector.lean|80|(U.sheet a).support
YM/OPE/Exchange/Small.lean|28|Injective (beside (away (X j) (o j)) (bearing u))
YM/Contacts/Solstice/Projection.lean|28|r.stage w ⊆ strip (normalOn P i.val) (M.clearance n)
YM/Contacts/Solstice/Skies.lean|56|show r.Authority M d from H'
YM/Contacts/Solstice/Venue.lean|63|glues_total
ContactBridge.lean|22|min 1 (M.clearance (∑ i,d i+0))
ContactBridge.lean|23|B/4
END_WITNESSES
echo "Verified source witnesses at $pin. This is a textual audit."
