# Dolbeault vanishing and Steinness

**Zhijian Chen** · Research monograph in sixteen chapters

[Read the monograph](https://chen-zhijian.github.io/papers/dolbeault-steinness.pdf) · [Chapter guide](https://chen-zhijian.github.io/dolbeault-steinness/) · [LaTeX source archive](https://chen-zhijian.github.io/dolbeault-steinness/dolbeault-steinness-source.zip) · [Research archive](https://chen-zhijian.github.io/dolbeault-steinness/dolbeault-steinness-records.zip)

## The question

Let $X$ be a complex manifold and let $\Omega_X^p$ denote its sheaf of holomorphic differential forms of degree $p$. Suppose that

$$
H^q(X,\Omega_X^p)=0 \qquad (p\geq 0,\ q>0).
$$

Must $X$ be Stein? Cartan’s theorem B gives the forward implication from Steinness. The converse asks whether testing just these sheaves suffices. The cohomology in the question is **analytic**.

## Results and scope

The manuscript gives proofs of the following partial results. The unrestricted implication remains unresolved here.

- **Surfaces and fibers.** The implication holds for surfaces and for manifolds admitting a holomorphic map to complex Euclidean space all of whose fibers have dimension at most two. In particular, a nonconstant holomorphic function suffices on a threefold. An example shows why the middle column of the Dolbeault groups matters on a surface.
- **Threefolds.** An independent argument with boundary intersections and a Stein divisor treats smooth quasi-projective threefolds under the analytic vanishing hypothesis. The threefold case with only constant holomorphic functions remains beyond the general argument.
- **Metrics and exhaustions.** A smooth strictly plurisubharmonic function suffices together with a complete Kähler metric, or with the tangential Levi bound and divergent integral in Chapter 9. A plurisubharmonic exhaustion suffices when each compact set has a Kähler neighborhood.
- **Symmetry.** Global holomorphic vector fields spanning the tangent bundle yield a representation obstruction for a finite-index subgroup of the fundamental group. A separate Steinness theorem in dimension at most five assumes a transitive holomorphic action of a connected complex Lie group. Chapters 15 and 16 treat quotients and bundles.

[Chapter 1](https://chen-zhijian.github.io/papers/dolbeault-steinness.pdf#page=4) explains the history, hypotheses and dependencies. The [literature comparison](records/review/literature.md) and [proof review](records/review/proof-checks.md) record qualifications and sources. This AI-assisted manuscript has not undergone independent peer review or formal verification. No claim of priority is made.

## Contents of this repository

| Location | Contents |
| --- | --- |
| [Monograph](monograph/) | [PDF](monograph/dolbeault-steinness.pdf), [LaTeX master](monograph/src/main.tex), [chapters](monograph/src/chapters/) and [bibliography](monograph/src/bibliography.tex) |
| [Research records](records/) | Eight source and PDF pairs, nineteen earlier note drafts and fragments, two book proofs and separate review notes |
| [Downloads](downloads/) | [Self-contained source project](downloads/dolbeault-steinness-source.zip) and [research records](downloads/dolbeault-steinness-records.zip) |
| [Tools](tools/) | Packaging, integrity checks and preparation of web copies of the notes |
| [Checksums](SHA256SUMS) | SHA-256 digests for all distributed files other than the manifest itself |

## Compiling the book

Install Python 3.10 or later and the Tectonic TeX engine. From the repository root, or from the parent of the extracted `monograph` directory, run

```sh
cd monograph
python -m pip install -r requirements.txt
python build.py
```

The output is `build/dolbeault-steinness.pdf`. Tectonic obtains its TeX resources on first use. The [build guide](monograph/README.md) describes offline use with a populated cache, optional PDF checks and the typography adapted from [psh-exhaustion](https://github.com/chen-zhijian/psh-exhaustion). From a full checkout, `python tools/package.py --check` checks the two archives and all file digests with the Python standard library.

Use the monograph for mathematical statements. The archived drafts retain superseded arguments and incomplete passages for comparison. The [web reading copies](https://chen-zhijian.github.io/dolbeault-steinness/#notes) have revised link destinations. The [originals](records/notes/) are preserved byte for byte.
