#!/bin/sh
set -eu
root=$(cd "$(dirname "$0")/.." && pwd)
out=${1:-$(mktemp -d)}
studio() { python3 "$root/scripts/studio.py" "$@"; }
studio build "$root/examples/data.json" "$out"
s="$out/transit.json"
studio start "$s" "$out/story-desk/studio.json" 'Explain the change in on-time buses to riders.'
studio apply "$s" '{"action":"create","id":"counts","kind":"evidence","purpose":"Compare equal samples","snapshot":{"content":["April 80/100 on time","May 90/100 on time"],"sources":["Synthetic demo counts"],"links":[],"status":"evidence"}}'
studio apply "$s" '{"action":"create","id":"lead","kind":"story","purpose":"Rider bulletin","snapshot":{"content":["More buses arrived on time in May."],"links":["counts"],"sources":[],"status":"working"}}'
studio view "$s" lead
studio apply "$s" '{"action":"edit","view":0,"id":"lead","base":1,"snapshot":{"content":["On-time arrivals rose 10 percentage points, from 80% in April to 90% in May.","Each sample covers 100 trips. Two months cannot establish a trend or explain why."],"links":["counts"],"sources":[],"status":"final"}}'
studio apply "$s" '{"action":"complete","checks":["80/100 to 90/100 matches counts.","Lead gives point change and warns about the short window."]}'
studio view "$s" lead
