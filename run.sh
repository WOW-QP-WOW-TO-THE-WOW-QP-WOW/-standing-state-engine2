#!/bin/sh

DIR="$(cd "$(dirname "$0")" && pwd)"

echo "=== STANDING STATE 243-NODE LATTICE ==="
echo "Running from: $DIR"

python "$DIR/standing_state_243.py"
