#!/bin/bash
# run1.sh NAME RUNSEED BUDGET OUTDIR : one tuning run, inside the official image, offline
D=/root/cain-work/ext1-rsiexam-20261217; o=$4/$1_$2.tsv; [ -s $o ] && exit 0
W="docker run -i --rm --network none --memory 1g --cpus 1 --shm-size 64m -e OMP_NUM_THREADS=1 -e OPENBLAS_NUM_THREADS=1 -v $D/solver:/s:ro -v $D:/w:ro rsiexam-feeder:official nice -n 15 python3 /w/worker.py"
$D/study/tune $1 $D/study/genomes/$1 $2 $3 "$W" > $o.part && mv $o.part $o
