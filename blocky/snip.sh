#!/bin/bash
# renders all frames with 4 workers, skips finished ones
for i in 0 1 2 3; do W=${W:-576} SPP=${SPP:-8} TH=1 /opt/b3d/v/bin/python snip.py $i 227 4 > out/snip/r$i.log 2>&1 & done; wait
