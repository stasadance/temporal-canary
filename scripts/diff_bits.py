#!/usr/bin/env python3
"""Compare canary file against its known content and report bit-level differences."""

import sys
from mpmath import mp

def get_expected_canary(length=10000):
    """Regenerate the expected canary: first 10000 decimal digits of pi."""
    mp.dps = length + 100
    pi_str = mp.nstr(mp.pi, length + 50, strip_zeros=False).replace('.', '')
    return pi_str[:length]

def diff_bits(file_path):
    """Find exact positions where bits differ."""
    with open(file_path, 'r') as f:
        actual = f.read()
    
    expected = get_expected_canary(len(actual))
    
    if actual == expected:
        print("NO DIFFERENCES FOUND")
        return
    
    diffs = []
    for i, (e, a) in enumerate(zip(expected, actual)):
        if e != a:
            diffs.append({
                'position': i,
                'expected': e,
                'actual': a,
                'expected_bin': format(ord(e), '08b'),
                'actual_bin': format(ord(a), '08b')
            })
    
    # check for length difference
    if len(actual) != len(expected):
        print(f"LENGTH MISMATCH: expected={len(expected)} actual={len(actual)}")
    
    print(f"TOTAL DIFFERENCES: {len(diffs)}")
    print(f"DIFF RATE: {len(diffs)}/{len(expected)} ({len(diffs)/len(expected)*100:.6f}%)")
    print()
    
    # report each difference
    for d in diffs:
        xor = int(d['expected_bin'], 2) ^ int(d['actual_bin'], 2)
        print(f"  pos={d['position']:>6d}  expected='{d['expected']}'({d['expected_bin']})  actual='{d['actual']}'({d['actual_bin']})  xor={format(xor, '08b')}")
    
    # check if differences encode a message
    print()
    print("--- PATTERN ANALYSIS ---")
    
    # try interpreting changed values as ASCII
    if len(diffs) >= 1:
        msg_from_actual = ''.join(d['actual'] for d in diffs)
        print(f"Changed values (raw): {msg_from_actual[:200]}")
        
        # positions as sequence
        positions = [d['position'] for d in diffs]
        print(f"Positions: {positions[:50]}")
        
        # check for arithmetic patterns in positions
        if len(positions) >= 3:
            gaps = [positions[i+1] - positions[i] for i in range(len(positions)-1)]
            print(f"Position gaps: {gaps[:50]}")

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: diff_bits.py <canary_file>")
        sys.exit(1)
    diff_bits(sys.argv[1])
