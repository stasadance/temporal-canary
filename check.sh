#!/bin/bash
# temporal-canary: bit flip detection system
# checks CANARY.txt against its known SHA-256 hash
# any mismatch is logged and flagged

CANARY="CANARY.txt"
EXPECTED_HASH="CANARY.sha256"
LOG="logs/check.log"
DIFF_DIR="logs/anomalies"

mkdir -p logs
mkdir -p "$DIFF_DIR"

TIMESTAMP=$(date -u +"%Y-%m-%dT%H:%M:%SZ")
EXPECTED=$(cut -d' ' -f1 "$EXPECTED_HASH")
ACTUAL=$(sha256sum "$CANARY" | cut -d' ' -f1)

if [ "$EXPECTED" = "$ACTUAL" ]; then
    echo "$TIMESTAMP OK $ACTUAL" >> "$LOG"
    echo "✓ Canary intact"
    exit 0
else
    echo "$TIMESTAMP MISMATCH expected=$EXPECTED actual=$ACTUAL" >> "$LOG"
    
    # save the anomalous file for analysis
    ANOMALY_FILE="$DIFF_DIR/canary_${TIMESTAMP}.txt"
    cp "$CANARY" "$ANOMALY_FILE"
    
    # find exact bit differences
    python3 scripts/diff_bits.py "$CANARY" > "$DIFF_DIR/diff_${TIMESTAMP}.txt"
    
    echo "⚠ CANARY MISMATCH DETECTED at $TIMESTAMP"
    echo "  Expected: $EXPECTED"
    echo "  Actual:   $ACTUAL"
    echo "  Anomaly saved to $ANOMALY_FILE"
    
    exit 1
fi
