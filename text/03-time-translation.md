# 3. Time-translation invariance and entropy production in replication

The theory of entropy production is built on steady states, which look the same at every moment. Growing matter never looks the same twice. It has a weaker symmetry: **a shift in time is the same as a change of scale.** This chapter finds what survives of the fluctuation theorem and the second law under that weaker symmetry, and shows that division turns the change of scale into something that can be counted.

## 3.1 The symmetry of steady growth

Consider cells in a large bath held at fixed composition, far enough apart to act independently. Let $n_{x}$ be the mean number of cells in internal state $x$. Independence makes the dynamics linear:

$$
\frac{dn}{dt} = L\thinspace n \qquad\qquad\text{(3.1)}
$$

The matrix $L$ does not depend on time. In steady growth $n$ is its leading eigenvector, with eigenvalue $\lambda$, and

$$
n(t+\tau) = e^{\lambda\tau}\thinspace  n(t) \qquad\qquad\text{(3.2)}
$$

Time translation therefore acts as a rescaling. Every ratio is constant and no total is. The ordinary steady state is the special case $\lambda= 0$, where the rescaling is trivial.

This matters because the usual long-time results depend on totals. In an engine, the free energy stored inside stays bounded while the free energy passing through grows without limit, so the stored part can be ignored. In growing matter the two grow together, and neither can be ignored.

## 3.2 Histories and their reverses

The entry $L_{\gamma x}$ is the mean rate at which a cell in state $x$ yields cells in state $y$. The diagonal entry $L_{xx}$ is minus the total rate of leaving $x$, death included.

Every microscopic step can run backwards. The reverse of division is the fusion of two cells. In a dilute bath fusion is extremely rare, but its rate is not zero, and that is all the argument needs. The rates of a step and its reverse are tied together by the free energy the step dissipates, $\sigma$, measured in units of $kT$:

$$
\frac{L_{yx}}{L_{xy}} = e^{\sigma_{yx}} \qquad\qquad\text{(3.3)}
$$

Let $G$ be the free energy of a cell. For a step that takes free energy $w$ from food, $\sigma= w - (G_{\gamma} - G_{x})$. For division of $x$ into $y$ and a sister $z$, the sister joins the bath, so

$$
\sigma= G_x - G_y - \mu_z, \qquad\mu_z = G_z + \ln(c_z v_0) \qquad\qquad\text{(3.4)}
$$

where $c$ is the concentration of such cells in the bath and $v_{0}$ is a fixed reference volume. The dilute limit is $c \to0$. There $\sigma$ for division grows without bound, but only as the logarithm of the dilution.

Now follow one line of descent through states $x_{0}$, $x_{1}$, …, $x_{m}$, waiting a time $\tau_{i}$ in each. The expected number of descendants with this history is a product of exponential waiting factors and entries of $L$:

$$
N[\gamma] = e^{\sum_i L_{x_i x_i}\tau_i}\thinspace\prod_i L_{x_{i+1}x_i} \qquad\qquad\text{(3.5)}
$$

The reversed history waits the same times in the same states, so the exponential factors are identical. They cancel in the ratio, and equation (3.3) gives

$$
\frac{N[\gamma]}{N[\tilde\gamma]} = e^{\sigma[\gamma]} \qquad\qquad\text{(3.6)}
$$

**The fluctuation theorem holds for expected numbers of descendants, exactly as it does for probabilities.** Conservation of probability was never needed. Death is included even when it is strictly one-way, because it enters only through the waiting factors. The dissipation of the dying cells themselves is not counted in $\sigma$, which follows only lines that survive.

## 3.3 The symmetry of the growth rate

Weight each descendant by $e^{-\chi\sigma}$, where $\sigma$ is the total dissipated along its history. The weighted count obeys equation (3.1) with a modified matrix, whose off-diagonal entries are

$$
L_{yx}(\chi) = L_{yx}\thinspace e^{-\chi\sigma_{yx}} \qquad\qquad\text{(3.7)}
$$

and whose diagonal is unchanged. Equation (3.3) turns $\chi\to1 - \chi$ into a transposition, $L(1 - \chi) = L(\chi)^{T}$. A matrix and its transpose have the same eigenvalues. Let $\Lambda(\chi)$ be the leading one, the growth rate of the weighted count. Then

$$
\Lambda(\chi) = \Lambda(1-\chi) \qquad\qquad\text{(3.8)}
$$

![Figure 3.1](../figures/growth-symmetry.png)

**Figure 3.1.** $\Lambda(\chi)$ for the simplest dividing cell, which dissipates 2, 4 or $6\thinspace kT$ per division. Dots mark the growth rate $\lambda$, at $\chi= 0$ and again at $\chi= 1$.

At $\chi= 0$ the weight is 1, so $\Lambda(0) = \lambda$. The symmetry then fixes the other end:

$$
\sum_{\text{descendants}} e^{-\sigma} \ \sim\  e^{\lambda t} \qquad\qquad\text{(3.9)}
$$

In an ordinary steady state the average of $e^{-\sigma}$ stays of order one for ever. Here the sum over descendants keeps pace with their number. The one statement contains the other, with $\lambda= 0$.

The second law follows from the shape of the curve. $\Lambda(\chi)$ is convex, and a convex function symmetric about $\chi= \tfrac12$ cannot rise at $\chi= 0$. The slope there is minus the mean rate of dissipation along the histories of the cells now alive, so

$$
\dot\sigma= -\Lambda'(0) \ \ge\  0 \qquad\qquad\text{(3.10)}
$$

## 3.4 Division turns scale into number

A lump of growing matter has $\sigma= W - \Delta G$, where $W$ is the free energy taken from food. Both terms grow as $e^{\lambda t}$. The average share $\Delta G/W$ is the efficiency of replication, the part of the food’s push that never appears as dissipation.

Now let the matter come in cells. Along any line of descent the contents double and halve, and so stay bounded. All of the growth leaves as finished cells, one sister at each division. After $K$ divisions, with newborn cells all alike,

$$
\sigma= W - K\mu+ (\text{bounded}) \qquad\qquad\text{(3.11)}
$$

The rescaling in equation (3.2) has become an integer. A cell is an engine that returns to its starting point once per division, and its product is another cell. Equation (3.10) then bounds its fuel:

$$
\langle W\rangle\ \ge\  \mu\thinspace\langle K\rangle\qquad\qquad\text{(3.12)}
$$

For each division a cell must take in at least the free energy of one newborn cell in the bath. This is the second law for replication.

What is counted matters. If one daughter is chosen at random at each division, a history is weighted by its probability and not by its number of descendants. Each division then contributes a factor of one half, and $\sigma$ in equation (3.6) is replaced by $\sigma- K\thinspace\ln\thinspace2$. The missing $\ln\thinspace2$ is the information in the choice of daughter.

## 3.5 The dividing step

Suppose a full-grown cell can become two newborn cells by several routes, with rates $a_{i}$ and reverse rates $b_{i} = a_{i}e^{-\sigma_{i}}$. The total rate of fusing back, divided by the total rate of dividing, is the average of $e^{-\sigma}$ over routes. Since the exponential is convex,

$$
\langle\sigma_{\text{div}}\rangle\ \ge\  \ln\thinspace\frac{\text{rate of dividing}}{\text{rate of fusing back}} \qquad\qquad\text{(3.13)}
$$

Fusion requires two cells to meet, so its rate is proportional to their concentration. **Each tenfold dilution raises the least dissipation per division by $2.3\thinspace kT$.** One-way division is the limit of infinite dilution. It would cost infinite free energy, and the dilute world approaches it only logarithmically.

Equation (3.13) covers the dividing step alone. It says nothing about the food spent on growth between divisions.

## 3.6 Where the membrane enters

Nothing so far used a membrane, only a compartment that divides. A dividing droplet obeys the same equations. The membrane enters through $G$, in two ways.

**Voltage.** A closed membrane of capacitance $C$ holding charge $q$ stores $q^{2}/2C$. One ion crossing changes the push on the next by $e^{2}/C$, which for a sphere at 1 µF/cm² is

**Table 3.1.** The push of one elementary charge on the next, for spheres of different radius.

| Radius | $e^{2}/C$ |
| --- | --- |
| 5 nm | $2.0\thinspace kT$ |
| 10 nm | $0.50\thinspace kT$ |
| 50 nm | $0.020\thinspace kT$ |
| 1 µm | $0.00005\thinspace kT$ |

The stored energy is a function of state, so it joins the bounded term in equation (3.11) and leaves the form of the theorem alone. It does constrain the rates. By equation (3.3), a crossing must feel the average of the voltage before and after it. A model that uses only the voltage before can run a pump with no fuel (Problem 3.2).

**Topology.** The bending energy of a closed fluid membrane contains a term that depends only on how many closed surfaces there are. For a membrane with no preferred curvature, one sphere becoming two costs

$$
\Delta G = 4\pi(2\kappa+ \bar\kappa) \qquad\qquad\text{(3.14)}
$$

whatever its size. Here $\kappa$ is the bending stiffness and $\bar{\kappa}$ the stiffness against changes of topology. With $\kappa= 20\thinspace kT$ and $\bar{\kappa} = -0.9\thinspace\kappa$ this is about $280\thinspace kT$. It is the one contribution that belongs to membranes alone, and it appears once per division, like $\mu$.

## 3.7 Magnitudes

An *E. coli* cell holds about $3 \times10^{-13}$ g of dry matter and makes about 71 g of cells from a mole of glucose. If 40 to 45% of the free energy of the glucose is stored, it dissipates of order $10^{12}\thinspace kT$ per division. The topological term, the $\ln\thinspace2$ and the logarithm of the dilution are all minute beside this.

A whole cell is therefore never seen to run backwards. The theorem constrains it all the same, through inequalities such as (3.12) and (3.13). The fluctuations themselves are visible in single pumps and channels, and in vesicles tens of nanometres across.

## Problems

**3.1 A lump that never divides.** Matter made of $M$ parts gains one at rate $kM$, and a lump of $M + 1$ parts loses one at rate $kMe^{-x}$. Show that the probability of going from $M$ to $M'$ in time $t$, divided by that of going from $M'$ to $M$, is $e^{x(M' - M)}$. Then argue that gains and losses of equal size, both starting from $M$, do not have this ratio, and that what they give instead changes with time.

**3.2 A pump with no fuel.** A pump and a leak move ions across a membrane of capacitance $C$. Suppose each crossing feels only the voltage before it, and the pump and leak have their barriers at fractions $\alpha_{1}$ and $\alpha_{2}$ of the way across. Show that with no fuel at all the pump feels a false push of $(\alpha_{1} - \alpha_{2})e^{2}/C$. At what radius does it fall below $0.01\thinspace kT$ when $\alpha_{1} - \alpha_{2} = \tfrac12$?

**3.3 Dilution.** A culture is diluted a millionfold. By how much does the least dissipation of the dividing step rise? Compare it with the topological term in equation (3.14).

## Notes

The chapter assumes that the bath is held fixed, that the cells are dilute and independent, and that the contents of a cell are bounded. A cell that fuses with a bath cell is counted as a descendant, which is negligible at high dilution. Copying of a genetic parts list, which may add a term for information, is not treated.

- The general theorem behind equation (3.6), for probabilities, is reviewed by [Rao and Esposito](https://arxiv.org/pdf/1807.09242).
- The $K\thinspace\ln\thinspace2$ term appears in [Genthon and Lacoste](https://pmc.ncbi.nlm.nih.gov/articles/PMC7367869), as a relation between two ways of sampling a family tree.
- The argument of Section 3.5 is that of [England](https://www.englandlab.com/uploads/7/8/0/3/7803054/2013jcpsrep.pdf), who took the falling apart of a cell as the reverse path. [Kolchinsky](https://arxiv.org/html/2404.01130v3) discusses why that choice fails.
- [Sughiyama and co-workers](https://arxiv.org/html/2201.09417) treat the thermodynamics of steady growth without fluctuations or division. For a whole culture, the content of equation (3.12) is well known: [the second law sets a maximum yield of biomass from food](https://infoscience.epfl.ch/record/172092/files/jnetdy.2010.024.pdf?version=1). Here it is derived for single lines of descent, per division.
- The rule for the voltage, and the paradox behind Problem 3.2, are in [Freitas, Delvenne and Esposito](https://arxiv.org/pdf/2008.10578). The ratio $\bar{\kappa}/\kappa$ is from [this simulation study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3309410).
- The *E. coli* estimate rests on the [measured yield](https://pmc.ncbi.nlm.nih.gov/articles/PMC1392909) of cells grown on glucose, [a published formation energy](https://pmc.ncbi.nlm.nih.gov/articles/PMC6587057) for dry cells, and a typical dry mass.
- Equations (3.6) and (3.8) for counts of cells, with division reversed by fusion, were not found in a short search. No claim of priority is made.

## Solutions

**3.1 A lump that never divides.** Take any path from $M$ to $M'$. Its reverse passes through the same sizes and waits the same times in them, so the waiting factors cancel. Each step from $m$ to $m + 1$ has rate $km$ and its reverse has rate $kme^{-x}$. The factors $km$ cancel too, and each upward step leaves a factor $e^{x}$ and each downward step $e^{-x}$. Whatever the path, the ratio is $e^{x(M' - M)}$. Summing over all paths from $M$ to $M'$ gives the same ratio for the probabilities.

A gain of one part, $M \to M + 1$, and a loss of one part, $M \to M - 1$, are not a path and its reverse. The reverse of the loss starts at $M - 1$. Compare the two when losses are rare, so that at most one occurs. A gain is one upward step. A loss is one downward step with no other. Integrating over the moment of the step,

$$
P(M\to M+1) = M\thinspace e^{-kMt}\thinspace(1-e^{-kt}), \qquad P(M\to M-1) = (M-1)\thinspace e^{-x}\thinspace e^{-k(M-1)t}\thinspace(1-e^{-kt})
$$

$$
\frac{P(M\to M+1)}{P(M\to M-1)} = \frac{M}{M-1}\ e^{\thinspace x-kt}
$$

This is not $e^{x}$ even at the start, and it falls as time passes. A lump that has gained has a larger rate of gaining again, and so is less likely to be found just one part up. The fluctuation theorem in its familiar form compares equal gains and losses from one starting point. That form needs a system that looks the same after a step, and a growing lump doesn’t.

**3.2 A pump with no fuel.** Measure voltage in units of $kT/e$ and let $v = e^{2}/(CkT)$ be the change made by one crossing. Consider an inward crossing that takes the voltage from $\psi$ to $\psi+ v$. If it feels only the voltage before it, its rate is proportional to $e^{-\alpha\psi}$. The reverse crossing starts from $\psi+ v$, and its rate is proportional to $e^{(1 - \alpha)(\psi+ v)}$. So

$$
\ln\thinspace\frac{\text{inward}}{\text{outward}} = -\psi- (1-\alpha)\thinspace v
$$

The true free energy change is the change of the stored energy, which would give $-\psi- v/2$, the mean of the voltages before and after. The rule is wrong unless $\alpha= \tfrac12$. Now let an ion go in through the pump and out through the leak. The voltage returns to its first value, no fuel is used, and the sum of the logarithms round the cycle ought to be zero. It is

$$
-(1-\alpha_1)\thinspace v + (1-\alpha_2)\thinspace v = (\alpha_1-\alpha_2)\thinspace v
$$

or $(\alpha_{1} - \alpha_{2})e^{2}/C$ in units of energy. The model drives a current for ever from nothing.

With $\alpha_{1} - \alpha_{2} = \tfrac12$, the push is below $0.01\thinspace kT$ when $e^{2}/C$ is below $0.02\thinspace kT$. By the table in Section 3.6 this happens at a radius of 50 nm. Since $C$ grows as the area, the error falls as $1/R^{2}$.

**3.3 Dilution.** By (3.13) the least dissipation rises by $\ln\thinspace10^{6} = 13.8\thinspace kT$. The topological term is about $280\thinspace kT$, some twenty times larger. For dilution to matter as much as topology, the culture would have to be diluted by $e^{280}$, or about $10^{122}$. The logarithm keeps the cost of dilution small in any world of finite size.
