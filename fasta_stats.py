#!/usr/bin/env python3
"""Parse a FASTA file and report basic properties of each sequence.

Usage:
    python fasta_stats.py input.fasta            # prints a table
    python fasta_stats.py input.fasta -o out.tsv # also writes a TSV
"""
import argparse
import sys
from collections import Counter


def parse_fasta(path):
    """Yield (header, sequence) tuples. Handles multi-line sequences."""
    header, chunks = None, []
    with open(path) as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            if line.startswith(">"):
                if header is not None:
                    yield header, "".join(chunks)
                header, chunks = line[1:], []
            else:
                if header is None:
                    sys.exit("Error: sequence data found before first '>' header.")
                chunks.append(line.upper())
        if header is not None:
            yield header, "".join(chunks)


def gc_content(seq):
    """GC % over unambiguous bases (A, C, G, T, U)."""
    counts = Counter(seq)
    gc = counts["G"] + counts["C"]
    total = sum(counts[b] for b in "ACGTU")
    return (gc / total * 100) if total else 0.0


def main():
    ap = argparse.ArgumentParser(description="Basic FASTA sequence statistics")
    ap.add_argument("fasta", help="path to FASTA file")
    ap.add_argument("-o", "--output", help="optional TSV output path")
    args = ap.parse_args()

    records = list(parse_fasta(args.fasta))
    if not records:
        sys.exit("Error: no FASTA records found.")

    rows = []
    for header, seq in records:
        comp = Counter(seq)
        comp_str = ", ".join(f"{b}:{n}" for b, n in sorted(comp.items()))
        rows.append((header.split()[0], len(seq), round(gc_content(seq), 2), comp_str))

    head = ("id", "length", "gc_percent", "composition")
    lines = ["\t".join(head)] + ["\t".join(map(str, r)) for r in rows]

    total_len = sum(r[1] for r in rows)
    print("\n".join(lines))
    print(f"\nSequences: {len(rows)} | Total length: {total_len}", file=sys.stderr)

    if args.output:
        with open(args.output, "w") as out:
            out.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
