#!/bin/sh
# Resume completed archives after a memory stop. All numerical work is in run.sh.
set -eu
cd "$(dirname "$0")"
: "${STOP_UTC_EPOCH:?set the end of the campaign wall budget}"
launch() {
    while [ "$(date +%s)" -lt "$STOP_UTC_EPOCH" ]; do
        if sh run.sh "$@" > latest.log 2>&1; then
            cat latest.log >> sector-run.log
            return
        fi
        cat latest.log >> sector-run.log
        if ! grep -q 'memory guard: free percent' latest.log; then return 1; fi
        # The stopped sampler has released its lock. Wait for memory to recover.
        while [ "$(date +%s)" -lt "$STOP_UTC_EPOCH" ]; do
            sleep 15
            pct=$(/usr/bin/memory_pressure -Q | awk '/System-wide memory free percentage/{gsub(/%/,"",$NF);print $NF}')
            if [ "${pct:-0}" -ge 25 ]; then break; fi
        done
    done
    return 1
}
if [ "${1:-primary}" = stage ]; then
    shift
    launch "$@"
elif [ "${1:-primary}" = finish ]; then
    launch sectors-fixed
    launch sectors-typical 4
    launch temper
    launch temper-drawn
    launch sectors-typical 6
    launch sectors-typical 8
elif [ "${1:-primary}" = exchange ]; then
    launch temper
    launch temper-drawn
else
    launch sectors-fixed
    launch sectors-typical 4
    launch sectors-typical 6
    launch sectors-typical 8
fi
