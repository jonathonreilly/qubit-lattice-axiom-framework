#!/bin/sh
# Run inside the lead's prepared gapchain mathlib environment.
set -eu
script_dir=$(CDPATH= cd -P "$(dirname "$0")" && pwd)
exec lean "$script_dir/PolarIdentities.lean"
