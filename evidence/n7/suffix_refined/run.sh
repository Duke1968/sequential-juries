#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
"${PYTHON:-python3}" -B -m n7.suffix_refined.verify
