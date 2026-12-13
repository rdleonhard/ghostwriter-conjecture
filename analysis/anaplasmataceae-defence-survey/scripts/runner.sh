#!/bin/zsh
BASE=/private/tmp/claude-501/s/578678414971/scratchpad
export PATH="$BASE/hmmerenv/bin:$PATH"
acc=$1
out=$BASE/dfout/$acc
if [ -f "$out/protein_defense_finder_systems.tsv" ]; then exit 0; fi
mkdir -p $out
$BASE/dfenv/bin/defense-finder run -o $out --workers 2 $BASE/wolb/faa/$acc.faa > $out/log.txt 2>&1
if [ ! -f "$out/protein_defense_finder_systems.tsv" ]; then echo "FAIL $acc" >> $BASE/failures.txt; fi
