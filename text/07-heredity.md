# 7. Heredity and entropy production

A cell passes on a list: the order of the letters in its genome. The list is copied whatever it says, so nothing in the physics of copying prefers one list to another. **To run a division backwards, a cell must find a partner with a matching list.** This chapter shows that the rarity of such partners is the only thing heredity adds to the fluctuation theorem, and that it sets a least dissipation: the information a daughter shares with its parent.

The notation is that of Chapter 3. Free energies are in units of $kT$ and information is in nats.

## 7.1 The symmetry of copying

Let a list $s$ have $n$ letters drawn from an alphabet of $m$. There are $m^{n}$ lists. To say that a list is copied whatever it says is to say that the free energy of a newborn cell does not change when one list is exchanged for another:

$$
G_s = G \quad\text{for every list } s \qquad\qquad\text{(7.1)}
$$

This is a symmetry, and heredity needs it. If some lists were much lower in free energy than others, copies would drift towards the cheap lists and report the energies of the letters instead of the parent.

The symmetry has a price. At equilibrium all $m^{n}$ lists are equally likely, so equilibrium remembers nothing. A cell with one definite list therefore lies above a cell whose list is left to chance, of free energy $G_{0}$, by the entropy given up:

$$
G = G_0 + n\thinspace\ln\thinspace m \qquad\qquad\text{(7.2)}
$$

## 7.2 The theorem with many kinds

Call cells with the same list a kind. Let the bath hold cells at total concentration $c$, a fraction $p_{s}$ of them of kind $s$. The chemical potential of a newborn cell of kind $s$ is

$$
\mu_s = G + \ln(c\thinspace v_0) + \ln\thinspace p_s \qquad\qquad\text{(7.3)}
$$

Follow a line of descent. The list is part of the state of a cell, so the argument of Chapter 3 applies without change, and the ratio of the numbers of descendants with a history and with its reverse is still $e^{\sigma}$. At each division a sister leaves for the bath. Let $K_{s}$ be the number of sisters of kind $s$ released along the line, less those taken back. Then

$$
\sigma= W - \sum_s K_s\thinspace\mu_s + (\text{bounded}) \qquad\qquad\text{(7.4)}
$$

Without heredity the history of a line was summed up by one integer. With heredity there is one integer for each kind. **The form of the theorem is unchanged.** Written with the total number of divisions $K$ and the chemical potential $\mu= G + \ln(cv_{0})$ of a cell in a bath of its own kind, it reads

$$
\frac{N[\gamma]}{N[\tilde\gamma]} = \exp\Big( W - K\mu+ \sum_{\text{sisters}}\thinspace\ln\thinspace\frac{1}{p_s} \Big) \qquad\qquad\text{(7.5)}
$$

The new term is the surprise of meeting each sister’s list in the bath. It has the same origin as the logarithm of the dilution. A cell can undo a division only with a cell of the right kind, and what matters is the concentration of that kind, $cp_{s}$. A list carried by one cell in ten is, to its owner, the same as a tenfold dilution: $2.3\thinspace kT$ more dissipated at each division.

![Figure 7.1](../figures/heredity-symmetry.png)

**Figure 7.1.** The growth rate $\Lambda(\chi)$ of descendants weighted by $e^{-\chi\sigma}$, for the same cell in three baths. Its list is carried by every cell in the bath, by one in 10, or by one in 1,000. Each curve is symmetric about $\chi= \tfrac12$. The growth rate $\lambda$, marked by dots, hardly changes, but the dissipation per division, 4.9, 7.2 and $11.8\thinspace kT$, does.

## 7.3 The least dissipation of heredity

Take a newborn cell with list $s$ and follow it until it next divides, releasing a daughter with list $t$. It can do so by many routes. Route $i$ has rate $a_{i}$, and its reverse has rate $b_{i} = a_{i}e^{-\sigma_{i}}$. Let $a$ be the sum of the $a_{i}$, and let $q(t|s)$ be the share of divisions that yield list $t$. Copying errors are the terms with $t \ne s$.

The reverse of a route that yields $t$ begins by fusing with a cell that carries $t$. If $\beta$ is the rate constant of fusion, such encounters occur at the rate $\beta cp_{t}$. Not every encounter leads back to the start, so the $b_{i}$ for list $t$ sum to at most $\beta cp_{t}$. The logarithm being concave, the mean of $\sigma_{i} = \ln(a_{i}/b_{i})$ obeys

$$
\langle\sigma\rangle_s \ \ge\  \ln\thinspace\frac{a}{\beta c} + \sum_t q(t|s)\thinspace\ln\thinspace\frac{q(t|s)}{p_t} \qquad\qquad\text{(7.6)}
$$

Now average both sides over parents drawn from the bath. The last term becomes at least the mutual information of parent and daughter, $I(s;\thinspace t)$, and equals it when the daughters’ lists are distributed like those of the bath:

$$
\langle\sigma\rangle\ \ge\  \ln\thinspace\frac{a}{\beta c} + I(s;t) \qquad\qquad\text{(7.7)}
$$

The first term compares the rate of dividing with the rate of meeting anyone at all. It was there before. The second is the whole contribution of heredity. The bound is reached when copying is accurate, every route takes the same free energy from food, and division is slow compared with the undoing of a matched pair.

In the dilute limit divisions far outnumber encounters, and $a/\beta c$ exceeds one. Then

$$
I(s;t) \ \le\  \langle\sigma\rangle\qquad\qquad\text{(7.8)}
$$

**A dilute line of cells can’t pass on more information than it dissipates.** At equilibrium it can neither grow nor remember.

## 7.4 Diversity costs, copying does not

The information in equation (7.7) isn’t the length of the list. It can’t exceed the entropy of the lists in the bath:

$$
0 \ \le\  I(s;t) \ \le\  H(p) = -\sum_s p_s\thinspace\ln\thinspace p_s \qquad\qquad\text{(7.9)}
$$

In a bath of a single kind it is zero, however long the list. Every cell met is then as good a partner as the sister that left. With $M$ kinds, equally common and copied without error, it is $\ln\thinspace M$.

It also has a ceiling. A sister that has just been released is itself a cell in the bath, so in a world of $N$ cells $p_{t}$ is never less than $1/N$, and

$$
I(s;t) \ \le\  \ln\thinspace N \qquad\qquad\text{(7.10)}
$$

The Earth holds about $4 \times10^{30}$ bacteria and archaea, for which $\ln\thinspace N$ is 70. **However long the genome, heredity adds no more than about $70\thinspace kT$ to the least dissipation of a division.**

The loss occurs when the sisters scatter, not when the list is copied. While they stay together the partner needed for the reverse is at hand, and the information they share is still free energy that could be used. Once they mix with the bath, no one knows whose sister is whose.

## 7.5 What the food must supply

From one birth to the next, the followed cell returns to its starting point and one daughter is added to the bath. So $\sigma= w - \mu_{t}$, where $w$ is the free energy taken from food. Put this in (7.6) with the help of (7.2) and (7.3). The concentration $c$ cancels, and so does the composition $p$:

$$
\langle w\rangle\ \ge\  G_0 + \ln\thinspace\frac{a v_0}{\beta} + \big[\thinspace n\thinspace\ln\thinspace m - H(t|s)\thinspace\big] \qquad\qquad\text{(7.11)}
$$

Here $H(t|s)$ is the entropy of the copying errors. The bracket is the number of nats by which copying narrows the choice of list, and every one of them must be paid for in food. The price is the same whether a cell is alone in the world, among its own kind, or among strangers. The company it keeps decides only where the payment goes:

$$
n\thinspace\ln\thinspace m - H(t|s) \ =\  \underbrace{\big[\thinspace n\thinspace\ln\thinspace m - H(t)\thinspace\big]}_ {\text{stored in the population}} \ +\  \underbrace{I(s;t)}_ {\text{dissipated by scattering}} \qquad\qquad\text{(7.12)}
$$

The stored part is free energy of the ordinary kind, held in the newborn cells like the rest of their substance, and lost when they fall apart. For lists copied without error:

**Table 7.1.** Where the cost of a rare list goes.

| Bath | Stored | Dissipated |
| --- | --- | --- |
| One kind | $n\thinspace\ln\thinspace m$ | 0 |
| $M$ kinds, equally common | $n\thinspace\ln\thinspace m - \ln\thinspace M$ | $\ln\thinspace M$ |
| Every possible list, equally common | 0 | $n\thinspace\ln\thinspace m$ |

In the last case the population is at equilibrium as far as its lists are concerned. It stores nothing, yet each cell still pays in full to resemble its parent.

## 7.6 Accuracy is a separate price

The second law is almost indifferent to accuracy. If each letter is miscopied with probability $\varepsilon$, and all wrong letters are equally likely, the errors enter (7.11) only through

$$
H(t|s) = n\thinspace\big[\thinspace  -\varepsilon\thinspace\ln\thinspace\varepsilon- (1-\varepsilon)\thinspace\ln(1-\varepsilon) + \varepsilon\thinspace\ln(m-1) \thinspace\big] \qquad\qquad\text{(7.13)}
$$

With four letters and $\varepsilon= 10^{-3}$ this is 0.009 per letter, against $\ln\thinspace4 = 1.386$ for the letter itself. Going from one error in a thousand to none at all raises the least price by less than 1%.

Real copying pays far more than this for accuracy, but the amount depends on the mechanism: how strongly right and wrong letters differ in binding, how fast the copying runs, and how often it checks. Those are properties of a machine. Equations (7.7) and (7.11) hold for every machine.

## 7.7 Magnitudes

The genome of *E. coli* is a list of 4.6 million letters, one for each base pair, from an alphabet of four. Per division, in units of $kT$:

**Table 7.2.** Magnitudes for heredity, per division.

| Quantity | Size |
| --- | --- |
| Total dissipation | about $10^{12}$ |
| Least price of the list, $n\thinspace\ln\thinspace4$ | $6.4 \times10^{6}$ |
| Bending cost of closing a second membrane | about 280 |
| Most that heredity need dissipate, on Earth | about 70 |
| The same, in a culture of one kind | 0 |

The least price of the genome is a few millionths of what the cell dissipates. Free energy does not limit what a cell can remember. The limit on memory lies in accuracy, and so in mechanism.

## Problems

**7.1 Two kinds.** A bath holds 90% of kind $A$ and 10% of kind $B$. The two take the same food and divide at the same rate. Show that a line of $B$ dissipates $\ln\thinspace9$ more per division than a line of $A$. What dilution of a bath of pure $A$ would have the same effect?

**7.2 A mutant.** One new list appears in a culture of $10^{9}$ cells and in time replaces the old one. How large is the last term of (7.5) at its first division, and at the end?

**7.3 Reaching the bound.** Let copying be free of errors, let every route take the same free energy from food, and let a finished pair divide much more slowly than it is undone. Show that (7.6) becomes an equality. Which step makes it an inequality when division is fast?

**7.4 Sisters that stay.** Suppose sisters remain near each other, so that each meets the other a hundred times as often as chance would have it in a bath of $10^{6}$ equally common kinds. What is the heredity term of the least dissipation now?

## Notes

The chapter assumes a bath held fixed, cells that are dilute and independent, bounded cell contents, and sisters that mix fully with the bath. Equation (7.1) is an idealisation: in DNA, neighbouring letters stack with somewhat different energies. Such differences go into $G$ and leave (7.4) and (7.6) as they are. Lists may still act on the cell and change how fast it grows.

- That a code must be indifferent to the energies of its letters is argued by [Polanyi](https://inters.org/node/423), who compares DNA to a printed page.
- For single polymer copies, the main result is known. [Ouldridge and ten Wolde](https://arxiv.org/pdf/1609.05554) showed that a copy separated from its template costs free energy however it is made, and that irreversible mixing with copies of other templates dissipates $kT$ times the mutual information. They also showed that copying without dissipation can’t be specific. Equations (7.7) and (7.12) carry their result over to dividing cells.
- The part played by information and errors in the entropy production of copying is due to Bennett and to [Andrieux and Gaspard](https://pmc.ncbi.nlm.nih.gov/articles/PMC2474480). For the price of accuracy in particular machines, see [Sartori and Pigolotti](https://ar5iv.arxiv.org/html/1504.06407).
- [Kobayashi and Sughiyama](https://arxiv.org/pdf/1505.02201) have fluctuation relations for fitness and information in populations. They compare ways of sampling lineages and do not involve free energy.
- The number of cells on Earth is from [this comparison of estimates](https://pmc.ncbi.nlm.nih.gov/articles/PMC7148134/table/T1). The dissipation of *E. coli* and the bending cost are those of Chapter 3.
- The integers of equation (7.4), one for each kind, and the ceiling (7.10) were not found in a short search. No claim of priority is made.
- Equations (7.4) to (7.7) and (7.12) were tested numerically on small model cells that copy lists of one to three letters, and (7.4) also in 600,000 simulated family trees.

## Solutions

**7.1 Two kinds.** Per division, the dissipation along a line of kind $s$ is $W - \mu_{s}$, with $\mu_{s}$ given by (7.3). The two lines take the same $W$ and have the same $G$ and $c$. They differ only in the term $\ln\thinspace p_{s}$, so

$$
\sigma_B - \sigma_A = \ln\thinspace\frac{1}{0.1} - \ln\thinspace\frac{1}{0.9} = \ln\thinspace9 \approx2.2
$$

Diluting a bath of pure $A$ ninefold raises the dissipation of a line of $A$ by the same $\ln\thinspace9$. Each line can also be compared with a bath of its own kind at the same total concentration. The line of $B$ then dissipates $\ln\thinspace10$ more, as after a tenfold dilution, and the line of $A$ only 0.1 more.

**7.2 A mutant.** At its first division the new list is carried by one cell in $10^{9}$. The last term of (7.5) is then $\ln\thinspace10^{9} = 20.7$ for that division. At the end every cell carries the list, $p_{s} = 1$, and the term is zero. The genome is the same at both times. What has changed is how easily its owner finds a partner.

**7.3 Reaching the bound.** With no errors the daughter carries the parent’s list $s$. The bound (7.6) becomes $\ln(a/\beta c) + \ln(1/p_{s})$, or $\ln(a/\beta cp_{s})$. Follow the newborn cell to a finished pair, formed at the rate $k$ and undone at the rate $k'$. The pair divides at the rate $h$. A division is completed only if the pair divides before it is undone, and an encounter with a matching cell leads back to the start only if the pair it makes is undone before it divides. Hence

$$
a = k\thinspace\frac{h}{h+k'}, \qquad b = \beta c\thinspace p_s\thinspace\frac{k'}{h+k'}
$$

The dissipation of the route is $\ln(a/b)$, so

$$
\sigma= \ln\thinspace\frac{a}{\beta c\thinspace p_s} + \ln\Big(1+\frac{h}{k'}\Big)
$$

The last term vanishes when $h$ is much smaller than $k'$, and (7.6) is an equality. If there are several routes to the pair, they must also take in the same free energy from food. Then all have the same $\sigma$, and nothing is lost in averaging the logarithm.

When division is fast, the step that becomes an inequality is the statement that the $b_{i}$ add up to at most $\beta cp_{s}$. Most pairs made by an encounter divide again and never lead back to the start.

**7.4 Sisters that stay.** In a well-mixed bath the partner needed for the reverse is met in proportion to $p_{t} = 10^{-6}$, and the heredity term is $\ln\thinspace10^{6} = 13.8$. If a sister is met a hundred times as often as chance would have it, the partner is met as if $p_{t}$ were $10^{-4}$, and the term is

$$
\ln\thinspace\frac{10^6}{100} = \ln\thinspace10^4 = 9.2
$$

It has fallen by $\ln\thinspace100 = 4.6$. The information the sisters share is the same as before. The difference has not yet been dissipated. It will be, if they later drift apart and mix with the bath.
