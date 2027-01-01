# Wider methods · Which missing dates can be traced?

[Review 35](sources35.md) has 121 whole-use records on the 197 wider methods. Only 27 have a recorded date. Its 94 blank-date records cover 94 distinct rows and 87 source URLs. This pass supplies **34 new single-year leads on 31 URLs**, records a conflict on two rows, and leaves ten without a year. No historical grade or original date field changes.

## Reconciliation

The [result table](receipts/dating36.csv) keeps the former date and lead, every matched source name, candidate years and the current decision. The [replay](date36.py) joins on the entire application URL, with no case folding, fragment removal, DOI equivalence, title similarity or mapping between editions.

- In the [cross-study attribution catalogue](../../cross-study-audit/update/historical-use-and-attribution.csv), 88 of 94 have an exact source link. The six missing links are M05, M06, M07, M09, M12 and M15. Each reference gives the CSV line span, identifier and source slot. The script reads years from the matched source name alone. Seventy-two records have a candidate year here, including the disputed pair.
- Across the seven project literature indexes, 25 records match a full link and have a year. The table gives the file name, zero-based array position and URL field. All 25 agree with the corresponding catalogue year. Three contribute to newly dated rows, [H03](../../literature_understanding/proof.json), [S04](../../literature_understanding/learning.json) and [S08](../../literature_understanding/context.json). Shared project metadata is not independent publication evidence.
- The catalogue supplies years for 33 of the 46 earlier blanks without leads. Two are disputed, leaving 31. For V08 and V17 the 2023 year relates to a live blueprint. A dated copy of the exact dependency display remains necessary.
- Three additional publication-year leads occur in journal paths for [C10](https://annals.math.princeton.edu/2018/187-2/p03) in 2018, [C13](https://www.numdam.org/item/ASENS_1977_4_10_4_441_0/) in 1977 and [C15](https://www.numdam.org/article/PMIHES_1965__25__5_0.pdf) in 1965. These are specific publisher or journal archive formats. A generic four-digit substring in a DOI, file name or upload path is insufficient.

## One disagreement affecting two uses

For D19 and D50 the [earlier catalogue](../../cross-study-audit/update/historical-use-and-attribution.csv#L113-L144) assigns **1992** to the same paper by Gallo, Longo, Pallottino and Nguyen. The [WALi bibliography at the 28 November 2018 revision](https://github.com/WaliDev/WALi-OpenNWA/blob/af9f5cafd7fa6c450fb21735a6528a1e7be05bbc/Doc/opennwa/df.bib#L2487-L2494) gives **1993**, Discrete Applied Mathematics 42, pp. 177–201, for *Directed Hypergraphs and Applications*. The bibliography is a separate title-and-author check, outside the exact-URL joins. Both dates remain visible. The selected lead is blank pending the publication record and version of the applied passage.

**Ten unresolved entries** remain at A23, C01, C04, C06, C07, C12, G36, G43, M07 and V06. In particular 1982 inside the Wiley identifier for C07 is not a verified year, and the 2020 in PRISMA 2020 names a standard. M07 has no exact link in either project source.

## Sensitivity of the Review 35 wider register

| Evidence allowed | Records kept | Need a first out of 197 | Need a second out of 197 |
|---|---:|---:|---:|
| Recorded date only | 27 | 177 | 190 |
| Plus the earlier leads | 75 | 130 | 189 |
| Plus uncontested catalogue years | 106 | 100 | 188 |
| Plus journal paths | 109 | 97 | 188 |
| All recorded whole applications | 121 | 86 | 187 |

These are filters on a frozen inventory. A date lead suggests a place to look for a publication or revision. It establishes neither the date of the precise argument nor the identity of the person who derived it. Run `python -B date36.py "$out"` from the whole-proof directory to regenerate the 94-row table.

## After reconciling the Stacks section

The [separate source check](cluster36.md) supplies the dated 2025 snapshot for C04 within the ten unresolved above. Including this and the four new wider applications, 32 of 125 entries have a date, 82 have leads only, two are disputed and nine remain blank. The [withholding tests](receipts/holds36.csv) use these revised figures. Attempts to retrieve the Gallo paper and to query Crossref and DBLP for its publication record returned HTTP 403 at the network proxy.
