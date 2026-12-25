# Sequences {#ch:se}

A machine is a folded chain, and what makes it this machine and not another is the order of its letters. This chapter asks how much of that order a function needs, and what it costs to keep. The amount depends on what the sequence is compared with. What the sequence can do depends only on what its surroundings can tell apart. **And what is hard to find is dear to keep.**

Information is in nats unless bits are named, and free energy in units of $kT$. The rent on information is that of Chapter \ref{ch:ri}.

## The share of sequences that will do {#sec:se:1}

Let $s$ be a sequence of $n$ letters from an alphabet of $m$. There are $m^{n}$ of them. The chain is joined in the same way whatever it says, so the chemistry of the chain prefers none of them, and a question about sequences is a question about counting.

To count, we need to say how common each sequence is before anything has been selected. Call this the reference, $q(s)$. If letters are joined at random from a bath in which letter $a$ has the share $q_{a}$, then

\begin{equation}\label{eq:se:1}
q(s) = \prod_{i=1}^{n} q_{s_i}
\end{equation}

Equal shares, $q_{a} = 1/m$, are a special case.

Now name a function: to bind a given molecule at least so tightly, or to speed a given reaction at least so much. Let $W$ be the set of sequences that can do it. The information the function needs is

\begin{equation}\label{eq:se:2}
I = -\ln q(W), \qquad q(W) = \sum_{s\in W} q(s)
\end{equation}

The share $q(W)$ is the designability of the function. It counts sequences by what they do, not by how they fold. The same reaction can be carried on many folds, and all of them belong to $W$.

Two things follow at once. Information belongs to a function and not to a sequence, for a sequence that does two things has two values of $I$. And letters that may be anything cost nothing. Lengthen the chain by letters that don’t matter, and the number of working sequences grows by the same factor as the number of all sequences.

## The reference is a choice {#sec:se:2}

Equation \eqref{eq:se:2} contains $q$, and $q$ was chosen by whoever asked. Take a function that needs glycine at five given places. If all twenty amino acids are taken as equally common, it needs $5\,\ln 20 = 15$ nats. If glycine makes up half of the bath, it needs $5\,\ln 2 = 3.5$. The sequence is the same in both cases.

**What you take as the reference decides how much information you see.** For a cloud of sequences with shares $p(s)$, the information relative to $q$ is $I_{q} = \Sigma p\,\ln(p/q)$, and between two references it differs by

\begin{equation}\label{eq:se:3}
I_{q}[p] - I_{q'}[p] = \sum_s p(s)\,\ln\frac{q'(s)}{q(s)}
\end{equation}

This has the form of a mean energy in an outside field. Changing the reference is like changing the zero of a potential. One may weight the letters equally, or by their abundance, or by their free energy of formation. Each answers a different question, and none is wrong.

It may seem then that information is in the eye of the observer. It would be, if observers were all there was.

## What the environment can tell apart {#sec:se:3}

Put the cloud in an environment, and let sequence $s$ leave $w(s)$ copies. Afterwards the shares are

\begin{equation}\label{eq:se:4}
p'(s) = p(s)\,\frac{w(s)}{\bar w}, \qquad \bar w = \sum_s p(s)\,w(s)
\end{equation}

No reference appears. An observer’s zero has no effect on what happens, here as elsewhere in physics.

The environment does not read letters. It meets a molecule that folds so well, binds so tightly and works so fast. Call the list of all such properties $\xi(s)$. Two sequences with the same $\xi$ leave the same number of copies, however different their letters. So $w$ depends on $s$ only through $\xi$, and the change that selection makes is

\begin{equation}\label{eq:se:5}
\sum_s p'(s)\,\ln\frac{p'(s)}{p(s)} \;=\; \sum_\xi P'(\xi)\,\ln\frac{P'(\xi)}{P(\xi)}
\end{equation}

where $P(\xi)$ is the share of the cloud with properties $\xi$. The left side is the information written into the sequences. The right side knows nothing of sequences. **An environment can write into a sequence only what it can tell apart.**

The same holds when the environment is noisy. Let it respond to $s$ with $y$, perhaps with errors, and let the sequence survive or not according to $y$. If a share $f$ of all sequences survives, then

\begin{equation}\label{eq:se:6}
f\,\sum_s p'\ln\frac{p'}{p} \;\le\; I(s;\text{fate}) \;\le\; I(s;y)
\end{equation}

The first step drops what is learned from the dead. The second says that no processing of $y$ can add to what $y$ holds about $s$. What is gained for each sequence tried is at most the mutual information between the sequence and the response of its environment. Since a fate is one of two, it is also at most one bit.

This is the information that does something. It is defined by two things in the world, the sequence and its surroundings, and no one’s choice enters it. A sequence that is rich in information against some reference, in surroundings that respond to none of it, is noise.

It also says what a landscape is. We shall picture function as a height above the space of sequences. The height is not a property of the sequences alone. **The landscape is a statement about what the environment can and can’t tell apart.** Wherever it is flat, the environment is blind.

## The first distinction {#sec:se:4}

Suppose an environment can make a single distinction among the letters: this group, or the rest. Which one tells it most? If the group makes up the share $x$ of the letters, the answer to one such question is worth

\begin{equation}\label{eq:se:7}
H(x) = -x\ln x - (1-x)\ln(1-x)
\end{equation}

This is greatest when the split is even.

Take the amino acids that form without life. Those that take the least free energy to form are the most common, and by this rule glycine makes up about half: 51% of the ten that are found, with alanine next at 25%. There are 511 ways to split ten kinds in two. The one that tells most is glycine against all the others, at 0.9996 bits out of a possible 1 (Figure \ref{fig:glycine}). The best splits after it all have glycine nearly alone on one side.

![What is told by one question, “is it this amino acid or not?”, when the ten are weighted by abundance and when they are taken as equally common.](figures/glycine.pdf){#fig:glycine}

If letters are weighted in this way, a model of early cells is led almost inescapably to a first code of one bit, $G$ or $X$: glycine, or anything else. With all letters taken as equal, nothing singles out glycine. But this is no triumph of one reference over another. In a world that is nearly half one thing, whether or not something is that thing is the most there is to be learned from one question. The reference that matters is the one the surroundings supply.

## The landscape as a density of states {#sec:se:5}

A working sequence was so far one above some threshold. The threshold is ours. What the world supplies is the whole distribution: the share $\Omega(\xi)$ of the reference with each value of $\xi$. It is a density of states, with sequences as the states.

Let $\xi$ be a single number, the larger the better, such as a binding energy in $kT$. The information needed to reach $\xi$ or better is

\begin{equation}\label{eq:se:8}
I(\xi) = -\ln\int_\xi^\infty \Omega(\xi')\,d\xi', \qquad \beta(\xi) = \frac{dI}{d\xi}
\end{equation}

The slope $\beta$ is the price of improvement, in nats for each $kT$. It stands to information as the inverse temperature stands to entropy.

*Refinements add.* To do $A$ and then, among the sequences that do $A$, to do $B$ as well, takes

\begin{equation}\label{eq:se:9}
I(A\text{ and }B) = I(A) + I(B\,|\,A)
\end{equation}

A refinement is a share within a share. Any function, however elaborate, can be laid out as a tree of such conditions, and the information it needs is the sum along one path.

*Improvement grows dear.* If $\xi$ is a sum of many small contributions from the letters, with total variance $V$ over the reference, $\Omega$ is close to a Gaussian about its mean. Measured from there, and for functions neither common nor extreme,

\begin{equation}\label{eq:se:10}
I \approx \frac{\xi^2}{2V}, \qquad \beta \approx \frac{\xi}{V}, \qquad \xi \approx \sqrt{2VI}
\end{equation}

Function grows only as the square root of information. The first improvements are cheap and the later ones are not. It ends where the best letter stands at every place.

*Most of what works, barely works.* Above any threshold $\Omega$ falls off nearly as $e^{-\beta\xi}$. A working sequence taken at random therefore exceeds the threshold by about

\begin{equation}\label{eq:se:11}
\langle \xi\rangle - \xi_0 \approx \frac1\beta
\end{equation}

This can be measured. RNA molecules that bind GTP need about 10 more bits for each tenfold in affinity. That is 6.9 nats for $2.3\,kT$, so $\beta = 3$. Of all RNAs that bind as well as some standard, the typical one is better by a third of a $kT$.

## Measuring it {#sec:se:6}

No one can count $W$. But it can be caught between two bounds, and both come from sequences in hand.

*From above, by design.* Draw sequences by some rule $P$, and let the share $x$ of them work. The working ones follow $P$ restricted to $W$. No distribution confined to $W$ has less information than $-\ln q(W)$, so

\begin{equation}\label{eq:se:12}
I \;\le\; \ln\frac1x + \Big\langle \ln\frac{P(s)}{q(s)}\Big\rangle_{\text{working}}
\end{equation}

The last term is the information in the rule itself. A sound rule for design is therefore a measurement. Bundles of four helices that bind heme can be made in this way. Five places in each helix of 26 are fixed, and the others need only be oily or not in the right pattern. This leaves some $10^{60}$ sequences of 104 letters out of $10^{135}$, or 250 bits, against the 450 it would take to fix them all. If only one design in a hundred worked, it would add 7 bits. The heme binders of every other fold can only lower the figure.

*From below, by comparison.* Take a fair sample of working sequences and ask of each place separately how far its letters depart from the reference. If the letters of the reference are independent, then

\begin{equation}\label{eq:se:13}
\sum_{i=1}^n \sum_a p_i(a)\ln\frac{p_i(a)}{q_a} \;\le\; I
\end{equation}

What is missed is whatever the letters do in concert. The sample must be fair. Sequences taken from living things share ancestors as well as functions, and may seem to need more than they do.

*From what is asked.* The information needed is sometimes known beforehand. Let a protein have to find $\gamma$ places in a genome of $G$. By chance alone, a pattern of information $I$ occurs at $Ge^{-I}$ places. The true ones can be told from the false only if these are no more than $\gamma$:

\begin{equation}\label{eq:se:14}
I \;\approx\; \ln\frac{G}{\gamma}
\end{equation}

The left side is measured from the letters of the sites, by \eqref{eq:se:13}. The right side is measured by counting, and it contains no letters at all. Schneider found that the two agree for many proteins. The sites that mark the end of an intron in human genes carry 9.4 bits, and 9.7 are needed to find them. Here the surroundings are the genome, and it is they who set how much must be told apart. In a genome twice as long, the same protein would need sites with one bit more.

## Finding {#sec:se:7}

Let $N$ sequences be drawn from the reference, afresh each time. The chance that at least one of them works is

\begin{equation}\label{eq:se:15}
1-(1-e^{-I})^N \;\approx\; 1-\exp(-N e^{-I})
\end{equation}

It is near one if $\ln N$ exceeds $I$ and near zero if it falls short. The size of the space, $m^{n}$, has dropped out. **That the space of sequences is too large to be searched is true and beside the point.** What matters is the share of it that will do. The vastness is even a help: it leaves room for a large share to be a tiny one, so that many functions can each have many sequences.

Here $q$ is the reference the supply provides. In one experiment $6 \times 10^{12}$ proteins were made with 80 letters in random order, and four kinds that bind ATP came out. The estimate is one in $10^{11}$, or 25 nats. The library held 29. The space had $10^{104}$ sequences, and no one had to look at them.

*In steps.* If a function can be reached through parts that are each worth having, and each is kept once found, the tries add up as $\Sigma \exp(I_{k})$ where at a single stroke they would be $\exp(\Sigma I_{k})$. The information is the same, but the number of sequences needed is not. This is what keeping does for finding, and keeping has its price.

## Tolerance {#sec:se:8}

How often does a single change do no harm? Take letters equally common, and let $\nu$ be the share of all single changes that leave a working sequence working, averaged over $W$. Then

\begin{equation}\label{eq:se:16}
\nu \;\le\; 1 - \frac{I}{n\ln m}
\end{equation}

The proof is short. Draw $s$ at random from $W$. Its entropy, $n\,\ln m - I$, is at least the sum over places of the entropy of one letter when all others are given. If $k_{i}$ letters are allowed at place $i$, given the others, that entropy is the mean of $\ln k_{i}$. And since the logarithm is concave, $\ln k$ is at least $(k - 1)\,\ln m/(m - 1)$ for $k$ between 1 and $m$. The sum of the $k_{i} - 1$ is the number of harmless changes, and \eqref{eq:se:16} follows.

At one end stands a function that only one sequence can do. It has the greatest information and no tolerance. At the other end is one that every sequence can do. In between, **what is specified cannot also be free.** A sequence that must hold much information for its length is brittle, however cleverly the working sequences are arranged.

## Keeping {#sec:se:9}

A sequence that is copied is miscopied. Let each letter, at each copying, be redrawn from the bath with the small chance $\kappa$. It may come out the same, so that with equal letters the chance of a wrong one is $\varepsilon = \kappa(1 - 1/m)$. Left to itself, copying turns every cloud into the reference $q$. **Physics has a reference of its own: the one that errors lead to.**

Selection holds the cloud against this, and pays the rent $\rho$. Time is counted here in turns, so $\rho$ is the rent per turn, written $r$ in Part One. By equation \eqref{eq:ri:6}, if $a(s)$ is the share of ancestors that had sequence $s$, and $f = \sqrt{a/q}$,

\begin{equation}\label{eq:se:17}
\rho = \tfrac12\sum_{s,t} q_s\,k_{ts}\,\big(f_s - f_t\big)^2
\end{equation}

where $k_{ts}$ is the chance per turn that $s$ is miscopied as $t$. This is a kinetic energy. It is small if $f$ changes little from each sequence to its neighbours. But a cloud with much information is confined to a small part of the space, and there $f$ must fall to zero over a short way. The two demands conflict, as they do for a particle in a box, and there is a theorem that says by how much. It is the logarithmic Sobolev inequality, and for sequences it reads

\begin{equation}\label{eq:se:18}
\rho \;\ge\; \kappa\,\alpha\, \sum_s a_s\ln\frac{a_s}{q_s}, \qquad \alpha = \frac{1-2q_{\min}}{\ln(1/q_{\min}-1)}
\end{equation}

Here $q_{\mathrm{min}}$ is the share of the rarest letter, and $\alpha = \tfrac12$ for two equal letters. The length doesn’t appear. If only working sequences leave lasting lines, the sum is at least $I$. So

\begin{equation}\label{eq:se:19}
\rho \;\ge\; \kappa\,\alpha\,I
\end{equation}

**Every nat a function needs costs at least $\kappa\alpha$ per turn, whatever the function and however its sequences are arranged.** For four equal letters the rent is at least $0.61\,\varepsilon I$, and for twenty $0.32\,\varepsilon I$. If every letter is essential, it is $\varepsilon I/\ln m$, which is $0.72\,\varepsilon I$ and $0.33\,\varepsilon I$. Tolerance, neutral paths, and crowding into the safest corner can save a little of that, and no more (Figure \ref{fig:rent-floor}).

![The rent of functions of six letters from an alphabet of four, computed exactly for rare errors, against the information they need. Each point is one set of working sequences. The line is \eqref{eq:se:19}.](figures/rent-floor.pdf){#fig:rent-floor}

So finding and keeping are not two unrelated prices. The first is paid once and goes as $e^{I}$ in sequences tried. The second is paid at every turn and is at least proportional to $I$. Whatever is rare enough to be hard to find has so many ways out that it is dear to keep.

The rent per turn can’t exceed $\ln M - \lambda\langle\tau\rangle$, where each working sequence leaves $M$ copies. Hence

\begin{equation}\label{eq:se:20}
I \;\le\; \frac{\ln M-\lambda\langle\tau\rangle}{\kappa\,\alpha}
\end{equation}

Eigen’s limit was a limit on the length of a message, or on the number of its essential letters. Here it is a limit on function. **With a given accuracy there are things that no sequence can be kept doing, long or short.**

## What sequences answer {#sec:se:10}

| Question | Answer in this chapter |
| --- | --- |
| What grows? | The number of copies, by the factor $M$ each turn |
| What dissipates? | Copying, which costs the same whatever the sequence says |
| What decays? | Information, towards the reference that errors lead to |
| What crosses? | Mutual information, from the environment into the sequence, \eqref{eq:se:6} |
| What could kill it? | Needing more information than the accuracy of copying can hold, \eqref{eq:se:20} |
| What is inherited? | The sequence, whole. What it is worth is not in it, but in the surroundings |

: The questions, put to sequences. {#tbl:answers-se}

## Magnitudes {#sec:se:11}

| Function | Information in bits | Lowest rent, in units of $\varepsilon$ |
| --- | --- | --- |
| Finding an acceptor site in human genes | 9.4 | 4.0 |
| Binding GTP at 0.9 µM, by RNA | 32.5 | 13.7 |
| Binding ATP, by a protein of 80 letters | 37 | 8.1 |
| Binding GTP at 9 nM, by RNA | 65 | 27 |
| Binding heme in a bundle of 104 letters | at most about 250 | 56 |

: What some functions need, and the least they cost to keep. {#tbl:magnitudes-se}

With two copies a turn and no growth to spare, the rent can be at most $\ln 2$. The heme binder, if it needs its 250 bits, can then be kept only if fewer than one letter in 80 is miscopied. The tightest RNA in the table needs fewer than one in 40.

The RNA that copies RNA, of Chapter \ref{ch:ri}, gets one letter in 17 wrong. With two copies a turn, no function that needs more than 27 bits could be kept by it. (Errors this common call for the floor given in the Notes, which is a little above $\kappa\alpha$.) The weakest binder of GTP listed here is already beyond it. With a thousand copies a turn the limit is 267 bits. For *E. coli*, which errs twice in $10^{10}$ letters, it is some 7 billion, about 800 times what its genome can hold.

## Problems {.unnumbered}

1. **Two references.** A function needs glycine at five given places, and anything elsewhere. Find $I$ for twenty equally common amino acids, and for a bath with 51% glycine and 25% alanine. Now let the environment be unable to tell glycine from alanine, so that either will do. What is $I$ in each case?
2. **A pattern.** At each of $n$ places, $k$ of the $m$ equally common letters will do, independently of the other places. Find $I$, the share $\nu$ of harmless changes, and the rent when errors are rare. For which $k$ is \eqref{eq:se:16} an equality? Which $k$ gives the least rent for each nat?
3. **Sites in a genome.** A protein must find 50 places in a genome of 4.6 million base pairs, and may bind in either direction at each. How many bits does it need? How many places must be fully fixed, if the four letters are equally common? What if there were only one such place?
4. **One stroke or two.** A function needs 20 nats. A pool makes a million new sequences each day. How many days does it take to find the function in one stroke? How many if it can be found in two steps of 10 nats, the first of which is worth keeping by itself?
5. **A blurred eye.** One sequence in a million works. An environment always keeps a working sequence, but also keeps each of the others with the chance 1/10. By how much does one round raise the share of working sequences? How many rounds does it take until half of them work? How much information is gained in a round, and what limits it?
6. **The limit of a function.** A function needs 100 bits. For four equally common letters, use \eqref{eq:se:20} to find the greatest error for which it can be kept, with two copies a turn and with a hundred, when the cells just hold their number. Would a longer or a more tolerant sequence help?

## Notes {.unnumbered}

Sequences have a fixed length. Copying errors replace single letters, independently at each place, and insertions and losses of letters are left out. The rent assumes large numbers, as in Part One. What small numbers change is the subject of Chapter \ref{ch:mu}.

- **Designability.** Equation \eqref{eq:se:2} for a fold, the count of $10^{60}$ sequences for the heme binder and the 250 bits are from [Brisendine and Koder (2016)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4856154), “Fast, cheap and out of control”. So are the arguments that function and not fold is what should be counted, that the size of the space is no obstacle to finding, and that a structure with a single sequence has no tolerance. Szostak and Hazen call the same quantity functional information. That \eqref{eq:se:12} is an upper bound, once the share of failures is counted, is added here.
- **The environment.** That information in a sequence is information about its environment has been argued by Adami and others. Equation \eqref{eq:se:5} is the chain rule for relative entropy, and \eqref{eq:se:6} the data processing inequality.
- **Glycine.** The shares are computed from Table 1 of [Higgs and Pudritz](https://arxiv.org/pdf/0904.0402), who showed that the amounts found in meteorites and in experiments follow the free energy of formation. The code of one bit, $G$ or $X$, appeared in unpublished simulations of early cells that used such abundances. All 511 splits were compared for Section \ref{sec:se:4}.
- **Density of states.** The use of a temperature for sequences goes back to Berg and von Hippel for binding sites and to Shakhnovich and Gutin for the design of proteins. The 10 bits for each tenfold in affinity are from [Carothers and others](https://pmc.ncbi.nlm.nih.gov/articles/PMC5042360), who give an uncertainty of 5. The information and affinities in Section \ref{sec:se:11} are from the same paper. The laying out of a function as a tree of conditions, and the reading of the landscape as a density of states relative to an abundance, are due to J. Brisendine.
- **Binding sites.** Equation \eqref{eq:se:14} is Schneider’s, as are the numbers for acceptor sites: see [Evolution of biological information](https://pmc.ncbi.nlm.nih.gov/articles/PMC102656). His $R_{\mathrm{sequence}}$ is the left side of \eqref{eq:se:13} with a correction for small samples, and his $R_{\mathrm{frequency}}$ is \eqref{eq:se:14}.
- **Random proteins.** The library is that of [Keefe and Szostak](https://pmc.ncbi.nlm.nih.gov/articles/PMC4476321).
- **Tolerance.** The bound \eqref{eq:se:16} is known. [Mohanty and others](https://www.biorxiv.org/content/10.1101/2023.03.11.532236v1.full) give a sharper form. For unequal letters the argument gives a mean number of harmful places, when each is redrawn once, of at least $I(1 - q_{\mathrm{min}})/\ln(1/q_{\mathrm{min}})$. Sequences that are being copied gather where tolerance is higher than the average, and may exceed \eqref{eq:se:16}. They can’t escape \eqref{eq:se:19}.
- **The floor under the rent.** For the inequality \eqref{eq:se:18} and its constant see [Diaconis and Saloff-Coste](https://projecteuclid.org/euclid.aoap/1034968224), and [these notes](https://faculty.uml.edu/rmontenegro/8843/notes/lecture14.pdf) for its extension to products. For errors that are not rare the rent per turn is at least $I\,\tanh(\alpha\,\ln 1/(1 - \kappa))$. [Reeves and others](https://arxiv.org/html/1504.03065) treat the largest eigenvalue of such sets directly. The use of the inequality to bound the cost of keeping a function was not found in a short search. No claim of priority is made.
- **Tests.** Inequality \eqref{eq:se:19}, in the form for any error rate, and \eqref{eq:se:16} were tested on 165 sets of working sequences with 2, 4 and 20 equal letters, each at three error rates. They were tested again on some hundreds of sets with unequal letters. The approximations \eqref{eq:se:10} and \eqref{eq:se:11} were compared with exact counts for 40 letters. There \eqref{eq:se:10} gives the trend, but falls short of $I$ by 2 to 4 nats, and \eqref{eq:se:11} holds within 10% beyond $I = 7$.

## Solutions {.unnumbered}

**1. Two references.** With twenty equal letters, $I = 5\,\ln 20 = 15.0$. In the given bath, $I = 5\,\ln(1/0.51) = 3.4$. If glycine and alanine will both do, the share allowed at each place is 2/20 in the first case and 0.76 in the second, so that $I = 5\,\ln 10 = 11.5$ and $I = 5\,\ln(1/0.76) = 1.4$. An environment that can tell less apart asks for less. In this bath there was little to ask for in the first place.

**2. A pattern.** The share of sequences that work is $(k/m)^{n}$, so $I = n\,\ln(m/k)$. At each place there are $m - 1$ possible changes, of which $k - 1$ are harmless, and $\nu = (k - 1)/(m - 1)$. An error is harmful with the chance $(m - k)/(m - 1)$, so the rent is

\begin{equation*}
r \approx n\,\varepsilon\,\frac{m-k}{m-1}
\end{equation*}

Every working sequence has the same tolerance, so there is no safer corner in which to gather. The bound \eqref{eq:se:16} is $1 - \ln(m/k)/\ln m = \ln k/\ln m$, which equals $\nu$ for $k = 1$ and for $k = m$. The rent for each nat, in units of $\varepsilon$, is $(m - k)/[(m - 1)\,\ln(m/k)]$. For $m = 4$ it is 0.72, 0.96 and 1.16 for $k = 1$, 2 and 3. Letters that are wholly fixed are the cheapest way to hold information, and all three lie above the floor of 0.61.

**3. Sites in a genome.** There are 9.2 million ways to bind, counting both directions. With $\gamma = 50$ the protein needs $\log_{2}(9.2 \times 10^{6}/50) = 17.5$ bits. A fixed letter gives 2 bits, so nine places are enough. For a single site it needs 23.1 bits, or twelve places.

**4. One stroke or two.** In one stroke the expected number of tries is $e^{20} = 4.9 \times 10^{8}$, which takes 485 days. In two steps each takes $e^{10} = 22{,}000$ tries, and is done within the first hour of its day. It makes all the difference that the first step is worth keeping by itself. If it is not, the pool forgets it, and the two steps are one stroke.

**5. A blurred eye.** After one round the working sequences are $f/(f + (1 - f)/10)$ of the total. While $f$ is small this is $10f$, a tenfold gain. After six rounds the share is a half. Among sequences that survive, those that work have become ten times as common, so for them $\ln(p'/p)$ is $\ln 10$. Averaged over all survivors, however, the information written is tiny in the first rounds, about $f(10\,\ln 10 - 9) = 1.4 \times 10^{-5}$ nats, because nearly all survivors are still sequences that don’t work. It is large only when working sequences have become common. What limits the gain in a round is the eye. No round can raise the share of anything by more than a factor of $1/\varphi$, where $\varphi$ is the chance that the environment keeps what doesn’t work. Hence never more than $\ln 10$ nats are written in a round, however many sequences are tried.

**6. The limit of a function.** Here $I = 100\,\ln 2 = 69$ nats, and $\kappa\alpha = 0.61\,\varepsilon$ for small $\varepsilon$. With $\lambda = 0$, \eqref{eq:se:20} gives $\varepsilon \le \ln M/(0.61 \times 69) = 0.024\,\ln M$. For two copies this is 1.6%, and for a hundred it is 11%, where errors are no longer rare and the figure is rough. A longer sequence doesn’t help, since \eqref{eq:se:20} doesn’t contain the length. A more tolerant one doesn’t help either. If it is tolerant because more sequences will do, then the function needs less than 100 bits, and it is another function. If the number that will do is the same, \eqref{eq:se:20} already allows for the best arrangement of them. Only better copying, more copies, or a more modest function will help.
