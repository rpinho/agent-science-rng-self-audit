set -e
for S in 20261211 101 202 303; do for P in easy hard; do
 grep '^>' s$S/$P.faa | sed 's/^>//' > s$S/$P.ids
 nice <workdir>/bio_dark_matter_petase_1211/.venv/bin/python -I scripts/orf_chimera_screen.py --ids s$S/$P.ids --faa s$S/$P.faa --gffdir nogff --uniprot-db <workdir>/bio_dark_matter_petase_1211/work/mmdb/uniprot_ref --family-db <workdir>/bio_dark_matter_petase_1211/work/mmdb/family_ref --out s$S/${P}_screen.tsv --tmp s$S/tmp_$P > s$S/${P}_screen.log 2>&1
 echo done $S $P
done; done
