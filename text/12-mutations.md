# 12. Mutations

Copies carry errors, and some copies are copied more than others. A population of sequences is therefore a cloud, and it moves. This chapter is about its motion. **Errors and improvements are not two kinds of event. They are one landscape, read in two directions.** Because of this, errors push every cloud towards what is common, selection can move it only as far as it is spread, and the number of sequences acts as an inverse temperature.

The landscape is that of Chapter 11: the share $\Omega(\xi)$ of all sequences that have a function of quality $\xi$, in given surroundings and against a given reference $q$. Information is in nats, and time is counted in turns, from one copying to the next.

## 12.1 The motion of a cloud

Let sequence $s$ multiply at the rate $g_{s}$, and let it be miscopied as $t$ with the small chance $k_{ts}$ per turn. Its share $p_{s}$ of a large population obeys

$$
\frac{dp_s}{dt} = (g_s - \langle g\rangle)\thinspace p_s + \sum_{t}\big(k_{st}\thinspace p_t - k_{ts}\thinspace p_s\big) \qquad\qquad\text{(12.1)}
$$

where $\langle g\rangle$ is the mean over the cloud. Add the same amount to every $g_{s}$, even one that varies in time, and nothing changes. **Only differences of growth move a cloud.** Whether the population as a whole grows, holds or dwindles can’t be seen from inside it.

The rates $g_{s}$ are taken as given in this chapter. They say what the surroundings make of each sequence.

## 12.2 One table, read in two directions

Let a miscopied letter be redrawn from the bath, with the chance $\kappa$ for each letter and each turn. The bath supplies letter $a$ with the share $q_{a}$, and $q(s)$ is the product of the shares of the letters of $s$. If $s$ and $t$ differ in one place, then $k_{ts}$ is $\kappa$ times the share of the new letter, and

$$
q_s\thinspace k_{ts} = q_t\thinspace k_{st} \qquad\qquad\text{(12.2)}
$$

Now sort sequences by what they do. Let $J(\xi\to\xi')$ be the mean chance that one error takes a sequence of quality $\xi$ to quality $\xi'$, averaged over the sequences with $\xi$. Adding up (12.2) gives

$$
\Omega(\xi)\thinspace J(\xi\to\xi') = \Omega(\xi')\thinspace J(\xi'\to\xi) \qquad\qquad\text{(12.3)}
$$

Errors that spoil a function and errors that improve it stand in a fixed ratio, and the ratio is set by designability alone. If the sequences one step better are a million times fewer than those as good as the present one, then a step up is a million times rarer than the step back. **What is hard to find is easy to lose, and for the same reason.** There is no separate rate for improvement. To make improvement easier, by a richer landscape or by more errors, is to make loss easier too.

That errors destroy is thus not a law of its own. For a poor sequence most errors with an effect are improvements. A random sequence has nothing to lose.

*The push.* If single errors change $\xi$ by small amounts, (12.3) becomes a statement about drift and diffusion. Let $D_{\xi}$ be half the mean square change of $\xi$ per turn, and let it be the same for all $\xi$. Then $\xi$ drifts at the mean rate

$$
\langle\dot\xi\rangle_{\text{errors}} = D_\xi\thinspace\frac{d\thinspace\ln\thinspace\Omega}{d\xi} \qquad\qquad\text{(12.4)}
$$

This is the Einstein relation. The logarithm of $\Omega$ is an entropy, and errors push along its gradient, as thermal motion does. No single error has a direction. There are only more sequences on one side than on the other.

Equation (12.4) gives a way to measure a landscape without searching it: make single changes and look at the mean and the spread of what they do.

## 12.3 A cloud moves only as far as it is spread

Let $z$ be any property of a sequence. From (12.1), its mean over the cloud changes as

$$
\frac{d\langle z\rangle}{dt} = \operatorname{Cov}(g,z) + \langle\dot z\rangle_{\text{errors}} \qquad\qquad\text{(12.5)}
$$

This is the Price equation, and it is exact. The first term is all that selection can do. A covariance can’t exceed the product of the two spreads, so

$$
\Big|\frac{d\langle z\rangle}{dt}\Big|_{\text{selection}} \le\  \sigma_z\thinspace\sigma_g \qquad\qquad\text{(12.6)}
$$

**Selection has no force of its own. It moves the cloud by means of the differences already in it.** A cloud of one sequence can’t move at all, however steep the slope it stands on. With $z = g$, (12.5) says that selection raises the mean growth at a rate equal to its variance, which is Fisher’s theorem.

Equation (12.5) is not yet an equation of motion. To follow the mean one needs the spread, to follow the spread one needs the skewness, and so on without end. It closes in one important case. Let growth be a sum over places, $g(s) = \Sigma h_{i}(s_{i})$, and let the letters at different places be independent at the start. Then they stay independent, and the share $x_{a}$ of letter a at each place obeys

$$
\frac{dx_a}{dt} = \big(h_a - \bar h\big)\thinspace x_a + \kappa\thinspace(q_a - x_a), \qquad\bar h=\sum_b h_b x_b \qquad\qquad\text{(12.7)}
$$

with nothing neglected. A cloud over $m^{n}$ sequences is then described by $n(m - 1)$ numbers. If places act together, or if the cloud is small, the letters become correlated, and (12.7) is only approximate.

## 12.4 What never falls

The mean growth of a cloud can fall. Start with the best sequence alone, and errors can only make it worse. Is there a quantity that can’t fall?

Write $\varphi_{s} = p_{s}/\sqrt{q_{s}}$. By (12.2), the equation of motion in these variables has a symmetric matrix $A$, up to the overall growth. Define

$$
\Lambda = \frac{\sum_{st}\varphi_s A_{st}\varphi_t}{\sum_s \varphi_s^2} = \langle g\rangle_b - \rho[b], \qquad b_s = \frac{\varphi_s^2}{\sum_t \varphi_t^2} \qquad\qquad\text{(12.8)}
$$

Here $\rho[b]$ is the rent that a line would pay to live with the occupations $b$. A short calculation gives $d\Lambda/dt = 2(\langle A^{2}\rangle- \langle A\rangle^{2})$, with averages in the state $\varphi$. This is twice a variance, so

$$
\frac{d\Lambda}{dt}\ \ge\ 0 \qquad\qquad\text{(12.9)}
$$

and $\Lambda$ comes to rest at the growth rate $\lambda$, the greatest value it can have. Chapter 8 found that $\lambda$ is the maximum of growth less rent. **Here we see the cloud climb to that maximum by itself, and never turn back.** What rises is neither growth nor information but growth after rent.

The result holds for any landscape that doesn’t change in time. A cloud on a low broad hill may still have to wait very long before it finds a higher one. $\Lambda$ then stands almost still, but it doesn’t fall.

## 12.5 Life at the edge

Let all sequences with $\xi$ above some value $\xi_{0}$ do equally well, and let those below be lost. How far from the edge does the cloud live?

Take the smooth landscape of a sum of many small contributions, a Gaussian $\Omega$ of width $\sigma$, with $\xi$ measured from its middle. By (12.4) the density $n(\xi)$ of the cloud obeys

$$
\frac{\partial n}{\partial t} = D_\xi\frac{\partial}{\partial\xi}\Big(\frac{\partial n}{\partial\xi} + \frac{\xi}{\sigma^2}\thinspace n\Big), \qquad n(\xi_0)=0 \qquad\qquad\text{(12.10)}
$$

and after some time dies away as $e^{-rt}$, where $r$ is the rent. For some places of the edge the solution is simple:

**Table 12.1.** A function with an edge on a Gaussian landscape.

| Edge $\xi_{0}$ | Information needed, $I$ | Rent, in units of $D_{\xi}/\sigma^{2}$ | Mean height above the edge: all that work | The living |
| --- | --- | --- | --- | --- |
| 0 | 0.69 | 1 | $0.80\thinspace\sigma$ | $1.25\thinspace\sigma$ |
| $\sigma$ | 1.84 | 2 | $0.52\thinspace\sigma$ | $1.00\thinspace\sigma$ |
| $\sqrt{3}\thinspace\sigma$ | 3.18 | 3 | $0.41\thinspace\sigma$ | $0.87\thinspace\sigma$ |
| $4\sigma$ | 10.4 | 7.6 | $0.23\thinspace\sigma$ | $0.60\thinspace\sigma$ |

As the function gets rarer, the working sequences crowd towards the edge, and the cloud follows them. It lives a little further in than a working sequence taken at random, because lines close to the edge are soon lost (Figure 12.1, left). **Selection doesn’t hold a cloud where function is best. It holds it where function is just good enough.** Nothing beyond the edge is rewarded, and errors push back whatever strays there.

The rent approaches

$$
r \ \to\  \frac{D_\xi}{2\sigma^2}\thinspace I \qquad\qquad\text{(12.11)}
$$

for rare functions. With two equal letters this is exactly the least that the inequality of Chapter 11 allows, and with four it is within a tenth of it. On a smooth landscape, a rare function is about as cheap to keep as its rarity permits.

*The stability of folds.* Measured changes in proteins have a mean effect on stability of about $-1$ kcal/mol and a mean square of about 3. If the effects are Gaussian, (12.3) says that $\Omega$ falls by a factor of $e$ for each kcal/mol. Any excess of stability is thus worn away, until the fold is only as stable as it must be. In the terms of Chapter 10, stability above $\Delta G_{2}$ changes nothing for growth, and nothing holds a cloud there. This isn’t the only force. A fold that is too stable to open, or to be taken apart, also costs the cell something, and selection then pushes the same way as errors do. Proteins designed without errors or cells go to 60 kcal/mol. What evolves is held near the edge from both sides.

![Figure 12.1](../figures/edge-and-numbers.png)

**Figure 12.1.** Left: a function with an edge at $\sqrt{3}\thinspace\sigma$. The dashed curve shows all sequences that work, weighted by the reference, and the blue one the cloud that lives among them. Right: the advantage at which a function of 4.1 nats is present half of the time, from simulations of $N$ sequences (dots), with the two limits of Sections 12.7 and 12.8.

## 12.6 Few sequences

Equation (12.1) is for a population without end. In a real one, chance decides which copies last. Let there be $N$ sequences, all copied afresh each turn, each leaving a random number of copies with a mean of one and a variance of one.

Suppose a new sequence appears with the advantage $\Delta$, and let $x$ be its share. In one turn $x$ grows on average by $\Delta x(1 - x)$, with a variance of $x(1 - x)/N$. The mean of $e^{-2N\Delta x}$ then doesn’t change, because the two effects cancel. In the end $x$ is either 0 or 1. Starting from a single copy, $x = 1/N$, the chance that it takes over is therefore

$$
\pi(\Delta) = \frac{1-e^{-2\Delta}}{1-e^{-2N\Delta}} \qquad\qquad\text{(12.12)}
$$

A good change of small effect usually fails: its chance is about $2\Delta$. A change with no effect succeeds with the chance $1/N$. A bad change can succeed as well, if $2N|\Delta|$ is not large. An advantage smaller than $1/2N$ isn’t seen.

*The neutral walk.* Changes that do no harm arise in the whole population at the rate $Nu_{0}$ per turn, where $u_{0}$ is the chance of such a change per copy. Each takes over with the chance $1/N$. So the sequence of the population changes at the rate

$$
N u_0\cdot\frac1N = u_0 \qquad\qquad\text{(12.13)}
$$

The number has dropped out. **A sequence that is free to change does so at the rate at which it is miscopied, in a population of any size.** It has nowhere to go and no way to stay. It wanders among all the sequences that will do, and after about $1/\kappa$ turns nothing at a free place recalls what was there before. Evolution is, for the most part, a random walk through the sequences that work.

## 12.7 Number as inverse temperature

If errors are so rare that each is lost or has taken over before the next arrives, the whole population is at one sequence at a time, and steps from one to another. It goes from $s$ to $t$ at the rate $N k_{ts}\thinspace\pi(g_{t} - g_{s})$. From (12.12), $\pi(\Delta)/\pi(-\Delta)$ is $e^{2N\Delta}$, for small $\Delta$ and with $N$ in place of $N - 1$. Together with (12.2) this is detailed balance, and after a long time the population is found at $s$ with the probability

$$
P_s \ \propto\  q_s\thinspace e^{\thinspace2N g_s} \qquad\qquad\text{(12.14)}
$$

**This is Boltzmann’s distribution, with growth in place of the negative energy, and $2N$ in place of the inverse temperature.** A small population is hot. It wanders over the whole landscape and hardly feels the hills. A large one is cold, and sits on the peaks. A single sequence, too, has an entropy: it is the logarithm of the share of sequences that do as well.

Like every such distribution, (12.14) makes a certain quantity as large as possible:

$$
\langle g\rangle_P - \frac{1}{2N}\sum_s P_s\thinspace\ln\thinspace\frac{P_s}{q_s} \qquad\qquad\text{(12.15)}
$$

It is growth less the price of information, once more. For a population without end the price was the rent. For a small one it is $1/2N$ per nat.

Now let a share $e^{-I}$ of sequences have a function that is worth $\Delta$. By (12.14) the function is present for more than half of the time if

$$
2N\Delta \ >\  I \qquad\qquad\text{(12.16)}
$$

The advantage has to outweigh the sheer number of sequences that don’t work. For an additive function this says that each letter must earn its own place. A letter worth much less than $1/2N$ will be right no more often than chance would have it.

## 12.8 Two ways to lose a function

In a large population a function is lost if its advantage doesn’t cover its rent. In a small one it is lost if (12.16) fails. The first loss is an average, and happens to every cloud. The second is an accident, and must happen sooner or later. Put side by side, with the floor under the rent from Chapter 11,

$$
\Delta \ >\  \frac{I}{2N} \quad(\text{few}), \qquad\qquad\Delta \ >\  \rho\ \ge\  \kappa\thinspace\alpha\thinspace I \quad(\text{many}) \qquad\qquad\text{(12.17)}
$$

**Either way, a function must earn in proportion to its information.** The price of a nat is $1/2N$ or $\kappa\alpha$, whichever is the larger. They are equal at $N = 1/2\kappa\alpha$. Below that number more copies help. Above it only better copying does (Figure 12.1, right).

Condition (12.16) speaks of very long times. A population that already has the function may keep it for long without satisfying the condition for finding it again. Let $u$ be the chance per copy of losing the function. Then an accident happens after about

$$
T \ \approx\  \frac{e^{2N\Delta}-1}{2N\Delta\thinspace u} \qquad\qquad\text{(12.18)}
$$

turns. This has the form of an escape over a barrier, and it depends on $N$ exponentially. A few times $1/2N$ in advantage makes the difference between a function that is soon gone and one that lasts.

## 12.9 The speed of a climb

Let a large population stand on a long slope, where improvements worth $s$ each arise with the chance $u$ per copy, and $u$ is much less than $s$. How fast does its growth rise?

By Fisher’s theorem the speed $v$ is the variance of $g$ in the cloud. In a population without end, a few sequences would at once be far ahead, and the variance would grow without limit. But sequences come in whole numbers. The front of the cloud is where the expected number falls to one. For a Gaussian cloud of variance $v$ this is at a height $\ell$ above the mean, with

$$
\ell^2 = 2v\thinspace\ln\thinspace N \qquad\qquad\text{(12.19)}
$$

The front moves when one of the few sequences there is improved. They multiply at the rate $\ell$ relative to the mean, and it takes them a time of about $\ln(s/u)/\ell$ to become numerous enough to yield a sequence one step better. So $v = s\ell/\ln(s/u)$. Eliminating $\ell$,

$$
v \ \approx\  \frac{2s^2\thinspace\ln\thinspace N}{\ln^2(s/u)} \qquad\qquad\text{(12.20)}
$$

The speed rises only as the logarithm of the number. Improvements that arise in different lines can’t be joined. They compete, and all but one of them are lost. **What limits a large population is not the supply of improvements but the fact that each sequence has only one parent.** If sequences exchange pieces, improvements at different places need not compete, letters become independent as in (12.7), and the speed can rise with the number itself.

## 12.10 What mutations answer

**Table 12.2.** The questions, put to a cloud of sequences.

| Question | Answer in this chapter |
| --- | --- |
| What grows? | Growth less rent, $\Lambda$, until it reaches $\lambda$ |
| What dissipates? | Nothing new. Errors cost no more than right letters |
| What decays? | The excess of function over what is needed, by (12.4) |
| What crosses? | Improvements, from the front of the cloud to the whole |
| What could kill it? | An advantage smaller than the price of its information, (12.17) |
| What is inherited? | One parent’s sequence, with its errors |

## 12.11 Magnitudes

The price of a nat, for the two extremes of accuracy met before. For *E. coli* a round number of $10^{8}$ is taken for the sequences that count in the long run.

**Table 12.3.** The price of a nat.

| Quantity | Copying RNA | *E. coli* |
| --- | --- | --- |
| Chance of a wrong letter | 0.059 | $2.2 \times10^{-10}$ |
| Floor under the rent per nat and turn, $\kappa\alpha$ when errors are rare | 0.037 | $1.3 \times10^{-10}$ |
| Number at which chance and errors cost the same | 13 | $4 \times10^{9}$ |
| Price per nat for $10^{8}$ sequences | 0.037, set by errors | $5 \times10^{-9}$, set by chance |
| Turns until a free letter is forgotten, $1/\kappa$ | 13 | $3 \times10^{9}$ |

For the RNA more than some dozen copies are as good as an endless number, and only accuracy would help. For the bacterium it is the other way round. Its copying is so good that chance sets the price, and better copying would hold hardly anything more.

With $s = 0.02$ and $u = 10^{-5}$, simulated clouds climb at 0.8, 1.4 and $2.0 \times10^{-4}$ per turn for $10^{5}$, $10^{7}$ and $10^{9}$ sequences. Ten thousand times the number gives less than three times the speed.

## Problems

**12.1 One letter.** At one place there are two letters, equally common in the bath. The right one is worth $\Delta$ per turn, and each letter is redrawn with the chance $\kappa$ per turn. Write (12.7) for the share $x$ of the right letter, and find where it comes to rest. What does it become for $\Delta$ much larger than $\kappa$, and for $\Delta$ much smaller?

**12.2 Up or down.** A function of $\xi$ has a Gaussian landscape of width $\sigma= 3\thinspace kT$, centred at zero, and single errors change $\xi$ by small amounts. Compare a sequence at $\xi= 9\thinspace kT$ with one at $\xi= -9\thinspace kT$. In which direction does each drift under errors alone, and where do both end up? If $D_{\xi} = 0.01$ $(kT)^{2}$ per turn, how long does it take?

**12.3 An edge in the middle.** Let the edge of Section 12.5 lie at the middle of the landscape, $\xi_{0} = 0$. Show that $n = \xi e^{-\xi^{2}/2\sigma^{2}}$ solves (12.10) apart from a factor $e^{-rt}$, and find $r$. Find the mean height of the cloud, and compare it with that of all working sequences.

**12.4 How long it lasts.** A function is lost by an error with the chance $u = 10^{-6}$ per copy. In a population of 1,000 it is worth $\Delta = 0.001$. How long is it kept? How long if it is worth 0.005? How long if it is worth nothing?

**12.5 The tall and the broad.** Two functions exclude each other. The first is worth 0.10 per turn and has 30 essential letters. The second is worth 0.09 and has only 10. Any error in an essential letter is fatal, and there are four letters, equally common. In a large population, at what error per letter does the second replace the first? In a small population with very rare errors, below what number is the second found more often?

**12.6 A clock.** Two populations with a common ancestor have been apart for $t$ turns. At places where any of four equally common letters will do, their sequences now differ at one place in ten. Each letter is redrawn with the chance $\kappa$ per turn. Find $t$. Why need we not know the sizes of the populations?

## Notes

The landscape is fixed in time, all sequences have the same length, and errors replace single letters. Exchange of pieces between sequences is mentioned only in Section 12.9. The rates $g$ are given and don’t depend on the cloud. In a cell they would, since sequences are copied by machines that other sequences encode. How the two are joined is among the open questions of Chapter 13.

- **One landscape.** That errors and improvements are aspects of one landscape, and that the balance (12.3) ties them together through designability, is due to J. Brisendine. Detailed balance under neutral change is an old remark in population genetics. The use made of it here, as an entropic force, follows from it.
- **The Price equation** is due to Price, and Fisher’s theorem to Fisher. That (12.7) closes is a standard result for places that act independently. Pairs of places that act together with strength $J$ leave (12.7) nearly right if $J$ is below about 3% of the rates at which the two places relax.
- **What never falls.** The symmetric form of (12.1), and its link with the ground state of a quantum system, are used by [Hermisson, Redner, Wagner and Baake](https://arxiv.org/pdf/cond-mat/0202432). That such a quotient can’t fall is ordinary linear algebra.
- **The edge.** A population of proteins that diffuse in stability, with absorbing ends, was studied by [Zeldovich, Chen and Shakhnovich](https://pmc.ncbi.nlm.nih.gov/articles/PMC2042177). The mean and mean square of the effects of changes are theirs. The factor of $e$ assumes that the spread about the mean is Gaussian. Taverna and Goldstein showed that marginal stability can follow from drift alone. That it can’t be the whole story, given how stable designed proteins are, is argued by [Brisendine and Koder](https://pmc.ncbi.nlm.nih.gov/articles/PMC4856154), whose title calls evolution “fast, cheap and out of control”. The last three words refer to the random walk of Section 12.6. For rows 1 to 3 of the table the solutions are Hermite functions. The limit (12.11) is approached slowly: at an edge of $8\sigma$ the rent is still a quarter above it.
- **Few sequences.** Equation (12.12) is Kimura’s, and (12.13) is the foundation of the neutral theory. The number $N$ is an effective one. If the number of copies left by each sequence has a variance other than one, $N$ is divided by it.
- **Number as temperature.** Equation (12.15) is Iwasa’s free fitness, and (12.14) in this form is due to Berg and Lässig and to [Sella and Hirsh](https://centre.santafe.edu/complextime/The_application_of_statistical_physics_to_evolutionary_biology). A review is by [de Vladar and Barton](https://arxiv.org/pdf/1104.2854). That a letter worth less than $1/2N$ isn’t held is Ohta’s principle. The comparison (12.17), with both prices proportional to the information, was not found in a short search. No claim of priority is made.
- **The climb.** The argument follows [Desai and Fisher](https://arxiv.org/pdf/q-bio/0612016), whose formula is more precise. In the simulations of Section 12.11, (12.20) is too large by a factor of 1.4 to 2, and theirs too small by up to a third.
- **Tests.** Equation (12.3) was checked by exact counting with unequal letters, (12.7) against the exact motion over all sequences, and (12.9) in 100 runs on random landscapes, in 98 of which the mean growth fell at some time. The table of Section 12.5 was computed numerically. Equation (12.18) was compared with 4,000 simulated populations of 20 at each of four advantages, and is right to within 40%. In the simulations of Figure 12.1 the line $I/2N$ is approached to within about a quarter.

## Solutions

**12.1 One letter.** With $h = \Delta$ for the right letter and 0 for the other, the mean is $\Delta x$, and

$$
\frac{dx}{dt} = \Delta\thinspace x(1-x) + \kappa\big(\tfrac12 - x\big)
$$

At rest $\Delta x^{2} - (\Delta - \kappa)x - \kappa/2 = 0$, so

$$
x = \frac{(\Delta-\kappa) + \sqrt{\Delta^2+\kappa^2}}{2\Delta}
$$

For $\Delta \gg\kappa$ this is $1 - \kappa/2\Delta$. The share of wrong letters is the chance of an error, $\kappa/2$, divided by the disadvantage. For $\Delta \ll\kappa$ it is $\tfrac12 + \Delta/4\kappa$. The letter then does little better than chance, but there is no threshold: a single place always leans towards the right letter.

**12.2 Up or down.** Here $d\thinspace\ln\thinspace\Omega/d\xi= -\xi/\sigma^{2}$, so by (12.4) the mean drifts as

$$
\frac{d\langle\xi\rangle}{dt} = -\frac{D_\xi}{\sigma^2}\thinspace\langle\xi\rangle
$$

The first sequence gets worse and the second gets better, at the same rate, $0.01\thinspace kT$ per turn at the start. Both end at the middle of the landscape, with a spread of $\sigma$. The time is $\sigma^{2}/D_{\xi} = 900$ turns for each factor of $e$. The errors are the same in both cases. Whether we call them harmful depends on where we stand.

**12.3 An edge in the middle.** Let $n = \xi e^{-\xi^{2}/2\sigma^{2}}$. Then $n' + \xi n/\sigma^{2} = e^{-\xi^{2}/2\sigma^{2}}$, and the derivative of this is $-(\xi/\sigma^{2})e^{-\xi^{2}/2\sigma^{2}} = -n/\sigma^{2}$. So $\partial n/\partial t = -(D_{\xi}/\sigma^{2})n$, and $r = D_{\xi}/\sigma^{2}$. Also $n$ vanishes at $\xi= 0$ and is positive beyond it, as it must be. The mean height is

$$
\frac{\int_0^\infty\xi^2 e^{-\xi^2/2\sigma^2}d\xi}{\int_0^\infty\xi\thinspace  e^{-\xi^2/2\sigma^2}d\xi} = \sigma\sqrt{\frac{\pi}{2}} = 1.25\thinspace\sigma
$$

For all working sequences the density is the Gaussian itself, and the mean is $\sigma\sqrt{2/\pi} = 0.80\sigma$. The living are higher by the factor $\pi/2$.

**12.4 How long it lasts.** For $\Delta = 0.001$, $2N\Delta = 2$, and (12.18) gives $(e^{2} - 1)/(2 \times10^{-6}) = 3.2$ million turns. For $\Delta = 0.005$, $2N\Delta = 10$, and $T = 22{,}025/10^{-5} = 2.2 \times10^{9}$ turns. For $\Delta = 0$ the factor $(e^{2N\Delta} - 1)/2N\Delta$ is one, and $T = 1/u = 1$ million turns. That is the neutral rate (12.13), and has nothing to do with $N$. An advantage five times as large keeps the function 700 times as long.

**12.5 The tall and the broad.** In a large population each function grows at its worth less its rent, which is the number of essential letters times the error $\varepsilon$. They are equal when

$$
0.10 - 30\thinspace\varepsilon= 0.09 - 10\thinspace\varepsilon
$$

or $\varepsilon= 5 \times10^{-4}$. With more errors than that the second wins, though it is worth less.

In a small population the odds of the second against the first are, by (12.14), $e^{\Delta I - 2N \times0.01}$, where $\Delta I = 20\thinspace\ln\thinspace4 = 27.7$ is the difference of information. The second is found more often if $N$ is below $27.7/0.02 = 1{,}390$. Errors and small numbers favour the same thing, a function that many sequences can do.

**12.6 A clock.** At a free place the population takes on a redrawn letter at the rate $\kappa$, by (12.13). Neither line has had its letter redrawn since they parted with the probability $e^{-2\kappa t}$. In that case the letters agree. Otherwise they agree by chance, one time in four. So

$$
\tfrac34\thinspace\big(1-e^{-2\kappa t}\big) = \tfrac1{10}, \qquad t = \frac{0.143}{2\kappa} = \frac{0.072}{\kappa}
$$

The sizes don’t matter because in a larger population more changes arise, and each is less likely to take over, in the same proportion. A change of letter happens at the rate $\varepsilon= \tfrac34\kappa$, so $t$ is also $0.054/\varepsilon$. For *E. coli* this would be some 240 million turns.
