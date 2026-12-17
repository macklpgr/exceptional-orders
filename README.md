# How often can a radical lose its primitive divisors?

Mack Grenfell · 16 December 2026 · [Paper](paper/main.pdf) · [LaTeX](paper/main.tex) · [Calculator](checks/supports.py) · [Citation](#citation)

At a prime ideal where a number has multiplicative order $n$, that prime ideal divides the $n$th power minus one for the first time. We ask which $n$ admit **some** nonzero algebraic number, other than a root of unity, with a positive power in the rationals and no such prime ideal. The radical can be chosen after $n$.

Write $k$ for the degree of the radical over the maximal abelian extension of the rationals. Fix the reduced order $v=n/\gcd(n,k)$ and let $B_v$ be the exceptional set above with this prescribed $v$. Theorem 1 gives

$$
\log\min B_v\sim-\log\operatorname{dens} B_v\sim c_v\varphi(v),
\qquad
c_v=\begin{cases}
(\log 2)/2 & 4\mid v,\\
\log 2 & 4\nmid v.
\end{cases}
$$

Corollary 3 reduces the exact minimum for all sufficiently large $v$ to **two products of primes** when $4\mid v$ and **four** otherwise. The corresponding progressions give the density up to an absolute error of at most $\exp(-(c_v+1/8)\varphi(v))$. The same conclusions hold if the failure means that no primitive ideal occurs with exponent one above a rational prime $p>v^{2-\varepsilon}$, for fixed $0<\varepsilon<1$.

Theorem 2 allows radicals of algebraic numbers, with the degree, intersection and irreducibility conditions in §1. With reduced order at least $\log T$ and predicted weight at least $T$, the density of orders admitting loss of a fixed fraction $0<\delta\le1$ of that weight is $\exp(-(\delta+o(1))T)$. Both the version with the rational prime cutoff in §1 and the version without a cutoff use the same rate.

## A finite example

For $v=20$ the two products are 11 and 31. Every multiple of 220 or 620 is exceptional. This union has density $41/6820$. The calculation establishes this inclusion and the density of the union. The paper gives no explicit threshold beyond which the union captures the minimum.

Run the following from the repository root using Python 3.10 or later. The scripts use only the standard library. Trial division limits the calculator to modest inputs.

```sh
python3 -B checks/supports.py --verify 20
python3 -B checks/supports.py 20 --simple-above 15
python3 -B checks/orders.py
python3 -B checks/twists.py
```

The second command restricts the products to exponent-one factors above 15. It returns 1 and 31, with the empty product equal to 1.

| Script | Finite checks |
| --- | --- |
| [supports.py](checks/supports.py) | 132 cyclotomic values or norms, 157 prime valuations, 40 period counts and 1,218 odd twists |
| [orders.py](checks/orders.py) | 2,828 order sums, 28,919 residue counts, 74 blocking subsets, 20 canonical products and 10 Pell examples |
| [twists.py](checks/twists.py) | 223,200 twisted branches, 8,010 maps on primitive roots and 363 binomial divisibility checks |

## Hypotheses and verification

The upper bounds assume the number-field $abc$ inequality displayed in §3. The matching constructions are unconditional. Section 6 also gives a shorter route for the rational-radical results from a uniform simple-prime estimate over the rationals.

The input is the third conjunct of the [Alpöge–Anonymous–Claude statement](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/statements/AbcInequalityFields.lean#L68-L80). See the [project 13 proof](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/13-abc-number-fields/src/Statements/AbcInequalityFieldsProved.lean) and [MIT comparison](https://math.mit.edu/~drew/alpoge-anon-claude/projects/13-abc-number-fields/index.html). That verification covers the external input. The arguments in this paper are written proofs. The scripts check finite cases only.

The paper builds on Pineda Montoya’s [simple-weight estimate](https://hexagonmath.org/pdf/2612.02704v1#page=16), [radical transfer](https://hexagonmath.org/pdf/2612.02055v1#page=106) and [Frobenius argument](https://hexagonmath.org/pdf/2612.01833v1#page=53), and on [Rational primes of prescribed order in varying number fields](https://github.com/macklpgr/prescribed-prime-orders/tree/v1).

This preprint is primarily AI-generated. OpenAI Codex developed the mathematical arguments, wrote the manuscript and code, and reviewed the proofs in separate sessions. It has not undergone external peer review.

## Build the paper

Use pdfLaTeX with the packages listed in [main.tex](paper/main.tex). All references are included in the source.

```sh
cd paper
export TZ=UTC SOURCE_DATE_EPOCH=1797379200
for pass in 1 2 3
do
  pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex || exit 1
done
```

## Citation

[Mack Grenfell](https://orcid.org/0009-0009-6690-5121) (contributor). *How often can a radical lose its primitive divisors?* Preprint, 2026. [GitHub release v1](https://github.com/macklpgr/exceptional-orders/releases/tag/v1).

The text is primarily AI-generated. The [citation file](CITATION.cff) lists names for contributor credit only.

[Source and checks at `171eec58d338`](https://github.com/macklpgr/exceptional-orders/tree/171eec58d3382f82a4e8566fc9b610de2d6b4d4e) · [Original release PDF](https://github.com/macklpgr/exceptional-orders/releases/download/v1/exceptional-orders.pdf)

SHA-256 of the release PDF

`2f33ca2cb454e81085a951d04fd256514ca77c1221d2897e1ad27161eebdbd63`
