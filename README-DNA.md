# DNA Sequence Toolkit

A simple desktop GUI tool for analyzing DNA sequences, built with Python and Tkinter.

## Features

- **Complementary Strand** — generates the complementary DNA strand (A↔T, C↔G)
- **GC Content** — calculates the percentage of the sequence made up of guanine (G) and cytosine (C)
- **Motif Search** — finds every position where a given subsequence (motif) occurs, including overlapping matches — useful for tasks like locating start codons (`ATG`) or restriction enzyme sites

## Why these features?

GC content and motif search are common early steps in real bioinformatics workflows — GC content affects DNA stability and is used in primer design, while motif search underlies tasks like finding start/stop codons or transcription factor binding sites.

## Example

**Input:** `ATCGGCTA`

- Complementary Strand: `TAGCCGAT`
- GC Content: `50.0%`
- Motif search for `GC` → found at positions `[3, 5]`

## How to run

1. Make sure you have Python 3 installed (Tkinter is included by default with most Python installations).
2. Clone this repository:
   ```
   git clone https://github.com/wARHAMmer0705/dna-sequence-toolkit.git
   cd dna-sequence-toolkit
   ```
3. Run the script:
   ```
   python dna_reader.py
   ```
4. Type a DNA sequence into the box and click any of the three buttons to see results. For motif search, also enter a motif in the second box.

## Notes

- Input is automatically converted to uppercase, so lowercase sequences work fine.
- If the DNA sequence contains characters other than A, T, C, or G, the tool will flag it as invalid.

## Possible future additions

- Reverse complement strand display
- Support for RNA sequences (U instead of T)
- Exporting results to a text file
