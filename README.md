# FASTA Sequence Stats

A small Python script that reads a FASTA file and reports basic properties of every sequence in it: **length**, **GC content**, and **base composition**.

## Requirements

- Python 3.7+
- No external libraries

## How to run

```bash
python fasta_stats.py data/sample.fasta
python fasta_stats.py data/sample.fasta -o output.tsv   # also save results
```

It works on any FASTA file, including multi-record files and sequences wrapped over multiple lines.

## Output

Tab-separated columns: `id`, `length`, `gc_percent`, `composition`.
A summary (number of sequences, total length) is printed to the terminal.

## Dataset

Public dataset used: **SARS-CoV-2 isolate Wuhan-Hu-1 reference genome** from **NCBI Nucleotide**, accession **NC_045512.2**.
Link: https://www.ncbi.nlm.nih.gov/nuccore/NC_045512.2

To download it:

```bash
mkdir -p data
curl -o data/sample.fasta "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=NC_045512.2&rettype=fasta&retmode=text"
```

The result of running the script on it is in `output.tsv`. Run:

```bash
python fasta_stats.py data/sample.fasta -o output.tsv
```

## Decisions I made

- **No Biopython:** FASTA parsing is written by hand in Python so the script runs anywhere without installs.
- **GC content** is calculated over unambiguous bases only (A, C, G, T, U), so ambiguous bases such as N do not lower the percentage.
- **Composition** counts every character found, so ambiguous bases are visible rather than silently dropped.
- Sequences are converted to uppercase so lowercase (soft-masked) bases are counted correctly.
- Empty lines are ignored, and a file with no records exits with a clear error.
