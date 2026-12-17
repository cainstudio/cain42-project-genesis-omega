#!/bin/bash
cd /root/cain-work/ext1-rsiexam-20261217/study
for s in 9001 9002 9003 9004; do for a in I0 HAND; do cain-heavy ./run1.sh $a $s 400 dev; sleep 2; done; done
cain-heavy ../d.sh study/test.py 1500000000 60 $(cd ..; ls study/dev/*.tsv) > dev/test.out.part && mv dev/test.out.part dev/test.out; echo DEV FINISHED
