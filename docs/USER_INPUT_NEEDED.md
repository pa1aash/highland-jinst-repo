# User input needed before submission

The scientific content, eleven-figure suite, JINST manuscript, and NIM A fallback are
complete and build cleanly. The remaining items require author metadata or an explicit
author decision; none affects the reported results or figure set.

## Required for submission

1. **Affiliation and contact details.** Both authors are present in `paper/main.tex` and
   `paper/main_nima.tex`, but the institution/address/country are still `TBD`. Confirm
   `palaashgang@gmail.com` as the corresponding address and provide Raunav Mendiratta's
   e-mail if it should also appear.

2. **Repository URL or DOI.** Replace `[REPOSITORY URL / DOI --- fill in]` in
   `paper/sections/08_conclusions.tex` with the public archive or repository address.

3. **Cover-letter metadata.** Fill `[Date]`, `[Institution]`, and
   `[Corresponding-author email]` in both cover letters.

## Author decisions with safe defaults already applied

4. **Acknowledgements.** The block is commented out. Supply funding, computing-resource,
   and colleague acknowledgements, or leave it absent.

5. **Title and JINST keywords.** The colon-free title and three official JINST keywords
   are already set in `paper/main.tex`; adjust only if desired.

6. **Optional specificity.** Printer-specific metrology, a named beam facility, a custom
   outlook sentence, and a primacy sentence remain omitted because they require evidence
   or author intent not present in the repository. The paper is complete without them.

The retired pipeline schematic is deliberately excluded. The active publication set is
the eleven figures listed in `figs/README.md` and `paper/Makefile`.
