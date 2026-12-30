# Research records

These files preserve the mathematical work behind [Dolbeault vanishing and Steinness](https://chen-zhijian.github.io/papers/dolbeault-steinness.pdf). The [monograph](https://github.com/chen-zhijian/dolbeault-steinness/tree/main/monograph) gives the revised statements, hypotheses and proofs. Older texts include alternative arguments, open ends, provisional conclusions and local numbering. A result appearing in an early draft should be checked against the monograph.

## The eight research notes

The [notes](notes/) directory holds eight complete TeX files and their original PDFs, totaling 188 pages. The calculations are part of the manuscripts. The chapters listed here identify the principal uses of each note. Some proofs draw on more than one note.

| Subject | Original files | Principal chapters |
| --- | --- | --- |
| The question, Koszul complexes, supports, rank, the surface example | [TeX](notes/dolbeault-and-steinness.tex) · [PDF](notes/dolbeault-and-steinness.pdf) | 1, 2, 6, 7 |
| Surface theorem, analytic discs, current estimates and exceptional curves | [TeX](notes/surface-criterion.tex) · [PDF](notes/surface-criterion.pdf) | 3–6 |
| Counting sections, plurisubharmonic functions and divisors | [TeX](notes/positive-case.tex) · [PDF](notes/positive-case.pdf) | 8, 10, 11 |
| Compact support estimates, divisors and zeros of forms on threefolds | [TeX](notes/further-criteria.tex) · [PDF](notes/further-criteria.pdf) | 6, 9, 11 |
| Tangential Levi growth and interpolation | [TeX](notes/levi-growth.tex) · [PDF](notes/levi-growth.pdf) | 9 |
| Boundary intersection calculations on a threefold | [TeX](notes/threefolds.tex) · [PDF](notes/threefolds.pdf) | 12 |
| Global vector fields, homogeneous spaces and quotients | [TeX](notes/homogeneous-case.tex) · [PDF](notes/homogeneous-case.pdf) | 13–15 |
| Translation bundles, cohomology and Lie algebras | [TeX](notes/additive-bundles.tex) · [PDF](notes/additive-bundles.pdf) | 16 |

## Working drafts and calculations

The [versions](versions/) directory contains the distinct earlier note texts retained in the project. The numbers order drafts within each subject. A filename ending in `.tex.part` denotes a surviving fragment. It is intentionally incomplete and cannot be compiled by itself.

| Subject | Complete earlier TeX drafts | Fragments |
| --- | ---: | ---: |
| [Overview](versions/overview/) | 3 | 0 |
| [Growth of sections](versions/positive-case/) | 2 | 0 |
| [Homogeneous case](versions/homogeneous-case/) | 4 | 0 |
| [Additive bundles](versions/additive-bundles/) | 2 | 2 |
| [Further criteria](versions/further-criteria/) | 5 | 0 |
| [Levi growth](versions/levi-growth/) | 0 | 1 |

Two distinct earlier typesettings of the whole manuscript are preserved as [first proof](versions/monograph/proof-1.pdf) and [second proof](versions/monograph/proof-2.pdf). Their bibliography, wording and pagination can differ from the edition in the monograph directory. Repeated compiler runs, intermediate TeX files and test renders are omitted. The archive includes the mathematical documents retained in this project. It does not reconstruct missing drafts, claim a complete transcript of the research process, or redistribute third-party articles.

## Review material

- [Proof checks](review/proof-checks.md) describe the dependencies and hypotheses that matter for the arguments.
- [Literature comparison](review/literature.md) explains source access, historical attribution, related results and the limits of the novelty assessment.
- [External targets](review/external-targets.tsv) lists the distinct destinations checked for the distributed book and the web copies of the notes. A DOI redirect verifies the identifier, without establishing access to the publisher’s full text.

## Reading the original and web versions

The original notes and working drafts have been preserved without link or typography edits. Keep the PDFs together to follow the relative file links in readers that allow them. Some readers block links to local files. The [web copies](https://chen-zhijian.github.io/dolbeault-steinness/#notes) have the same pages with revised link annotations. The 25 links to other notes now point to the corresponding web PDFs. The three older literature links lead to [Gromov’s article](https://doi.org/10.4310/jdg/1214446039), [Colţoiu and Ruppenthal’s article](https://doi.org/10.1515/CRELLE.2009.089), and the [bibliographic note on Bracci and Trapani](https://chen-zhijian.github.io/dolbeault-steinness/#pluripotential). For the older Vâjâitu link in the two book proofs, use the [journal PDF](https://cmjpapers.math.cas.cz/full/60/3/cmj60_3_5.pdf).

The repository’s [build and packaging instructions](https://github.com/chen-zhijian/dolbeault-steinness#compiling-the-book) apply to the edited monograph. None of the drafts or research notes is a dependency of that build.
