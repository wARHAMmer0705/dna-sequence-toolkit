# DNA Sequence Toolkit

A desktop GUI tool for analyzing DNA sequences, built with Python and Tkinter. Supports both manual sequence entry and loading multiple sequences from a FASTA file, using a custom-built linked list for storage.

## Features

- **Complementary Strand** — generates the complementary DNA strand (A↔T, C↔G)
- **GC Content** — calculates the percentage of the sequence made up of guanine (G) and cytosine (C)
- **Motif Search** — finds every position where a given subsequence (motif) occurs, including overlapping matches — useful for tasks like locating start codons (`ATG`) or restriction enzyme sites
- **FASTA File Support** — load a `.fasta` file containing multiple sequences, browse them via a dropdown, and run any analysis on the selected sequence
- **Manual Entry** — type a DNA sequence directly if you don't have a FASTA file handy

## Why these features?

GC content and motif search are common early steps in real bioinformatics workflows — GC content affects DNA stability and is used in primer design, while motif search underlies tasks like finding start/stop codons or transcription factor binding sites. FASTA is the standard file format for storing biological sequences, so reading it directly (rather than requiring manual copy-pasting) reflects how these tools are used in practice.

## How it's built

- **`DNA_reader.py`** — the Tkinter GUI and core DNA analysis functions (complementary strand, GC content, motif search)
- **`fasta_parser.py`** — a singly linked list implemented from scratch (`Node`/`LinkedList` classes), plus a `parser()` function that reads a FASTA file and stores each sequence as a node
- **`sample.fasta`** — a small example file for testing

Each FASTA entry (name + sequence) is stored as a node in the linked list. The GUI's dropdown is populated from the linked list, and selecting an entry looks it up via the list's `find()` method and loads it into the sequence field for analysis.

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
   python DNA_reader.py
   ```
4. Either:
   - Type a DNA sequence directly into the sequence box, or
   - Enter the path to a `.fasta` file (try `sample.fasta`, included in this repo) and click "Confirm FASTA File" — then pick a sequence from the dropdown
5. Click any of the three buttons to run an analysis. For motif search, also enter a motif in the second box.

## Notes

- Input is automatically converted to uppercase, so lowercase sequences work fine.
- If the DNA sequence contains characters other than A, T, C, or G, the tool will flag it as invalid.
- FASTA sequences that span multiple lines in the file are automatically joined into a single continuous sequence.

## Possible future additions

- File picker dialog instead of typing a file path manually
- Reverse complement strand display
- Support for RNA sequences (U instead of T)
- Exporting results to a text file

