#!/usr/bin/env bash
set -euo pipefail
# Kaggle upload commands for judicialcollege profile
kaggle datasets create -p "ruu-hpi-dim-microissues" --dir-mode zip
kaggle datasets create -p "ruu-hpi-rogatori-2025" --dir-mode zip
kaggle datasets create -p "ruu-hpi-pa-anonymized-2020-2025" --dir-mode zip
kaggle datasets create -p "ruu-hpi-synthetic-benchmark" --dir-mode zip
