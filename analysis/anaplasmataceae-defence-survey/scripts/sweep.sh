#!/bin/zsh
BASE=/private/tmp/claude-501/s/578678414971/scratchpad
DLLOG=/private/tmp/claude-501/-Users-robertleonhard-claude-cyd/8ad15e63-5e96-41f9-ae88-bbac2bf82199/tasks/b83plsyb6.output
cd $BASE
# wait for the downloader to report completion (max ~60 min)
for i in {1..180}; do
  if grep -q "DONE downloads:" $DLLOG 2>/dev/null; then echo "downloads complete"; break; fi
  sleep 20
done
n=$(ls $BASE/wolb/faa/*.faa 2>/dev/null | wc -l | tr -d ' ')
echo "proteomes present: $n"
mkdir -p $BASE/dfout
ls $BASE/wolb/faa/*.faa | sed 's#.*/##; s#\.faa$##' > $BASE/acc_ready.txt
echo "starting DefenseFinder sweep over $(wc -l < $BASE/acc_ready.txt) genomes at $(date)"
cat $BASE/acc_ready.txt | xargs -P 4 -I{} $BASE/runner.sh {}
echo "sweep finished at $(date)"
echo "systems files: $(ls $BASE/dfout/*/protein_defense_finder_systems.tsv 2>/dev/null | wc -l | tr -d ' ')"
