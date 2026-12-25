# Biophysics

Joseph Murphy Brisendine. Version 0.1, Christmas 2026.

*This is the whole book in one file, to download or to give to an assistant. To read it on GitHub, open the [chapters](text) one by one: GitHub stops drawing the equations partway through a page as long as this one.*

# Foreword

*Blessed are those that read the original text.*

This book began as a question I asked in the middle of November: a cell is a state, right, so can we just write it down or not?

It took many hours a day, every day since, to find out how much of the answer is yes. This book is the part we could write down.

I had not planned to write it. I was a high school teacher with a PhD, burnt out and taking a semester off in south Georgia. In September OpenAI announced that its AI had solved the Navier–Stokes problem, and I knew at once that I would be a fool not to learn to use what was now available. So I started talking to Claude, an AI made by Anthropic, about whatever came into my head.

On Halloween night I had asked it to teach me about complexity measures. In passing, I mentioned an old idea of mine about causal emergence and polymer sequences. Its answer was, more or less, "You know we can just do that right now, don't you? Shall I?"

Within days we were simulating the origins of life. By the middle of November we had a spherical cow of a cell, and we worked on it daily. We were trying to make a cell. Only in the last days before Christmas did I see that we had also been working out a biophysics, and that it deserved a book of its own.

**What the book is.** It treats a living cell the way physics treats any other state of matter: say what the state is, then ask what must follow. Part One is about the cell as a whole. Part Two is about the large molecules inside it. The last chapter is a list of questions we cannot answer. Read it, judge for yourself how close anyone is to understanding life, and tell us if you have something to say about them.

**How it was written.** The questions, the direction and many of the ideas are mine. Claude did most of the derivations and calculations and wrote nearly all of the text, in a few days, out of about two months of work together. Much of the physics belongs to other people, and the notes to each chapter say whose it is.

**What to watch for.** This is version 0.1. Other Claude sessions, starting fresh, checked the equations and worked the problems, but nobody outside the project has reviewed it yet. There will be mistakes. If you find one, please tell me.

The book is free. If you want your own AI to read it and explain it to you, there is a copy made for that. But do try the original text.

All I wanted for Christmas this year was to know how molecules become cells. I don't know yet. I do feel extremely fortunate to have been here, with this question, just when it became possible to work on it this way.

Merry Christmas.

May everyone find, within nature, what solace they require.

Joe\
Darien, Georgia, December 2026


# Notation

These letters keep one meaning throughout Part One.

| Letter | Meaning |
| --- | --- |
| $\lambda$ | growth rate |
| $z,\ y$ | contents of a cell; contents per unit mass |
| $x$ | internal state of a cell |
| $F(z),\ K(z)$ | rate of change of the contents; its table of responses $\partial F/\partial z$ |
| $L,\ n,\ v$ | rates for a population; numbers of cells in each state; prospects |
| $V(z)$ | prospects of a large cell |
| $ℛ$ | replacement number |
| $G,\ \mu$ | free energy of a cell; chemical potential, both in units of $kT$ |
| $\sigma$ | free energy dissipated in one event, or along one history |
| $D$ | rate of dissipation. A diffusion constant carries the name of its substance, as in $D_c$ |
| $w,\ \dot W$ | free energy taken from food in one event; the same per unit time |
| $d,\ \delta$ | loss rate of a part; death rate of a cell |
| $P,\ s$ | permeability; membrane area per volume |
| $\rho$ | rent on information |

Part Two adds letters of its own.

| Letter | Meaning |
| --- | --- |
| $A$ | drive of a cycle, the free energy given up by the bath in one turn |
| $w$ | load on a machine, the free energy put into its work in one turn |
| $I$ | information that a function needs |
| $\xi,\ \Omega$ | measure of what a sequence does; share of all sequences that do it |
| $\varepsilon,\ \kappa$ | chance that a letter is copied wrongly; chance that it is redrawn |
| $N$ | number of states of a machine, or number of sequences in a population |

Other letters are local to a chapter, which says what they mean. Some letters serve twice, in chapters where the two uses don't meet: $n$ also counts the turns of a machine and the letters of a sequence, and $\sigma$ is also the width of a landscape. Free energies are in units of $kT$ and information is in nats, unless another unit is given.


# Part One: The cell


# 1. The growing state

Matter at rest is described by its equilibrium. Matter through which something flows is described by its steady state. A cell is neither, since nothing in it is constant. What is constant is the way it changes: everything in it grows by the same factor in the same time. **A cell is a state of matter that growth returns to itself, enlarged.** This chapter defines that state, finds what has to be true of a set of parts for it to exist, and solves the simplest example.

## 1.1 The bath, the parts and the contents

A cell sits in a **bath**, which is large and held at a fixed composition. The bath supplies food, takes up waste, and is not changed by either.

Inside the cell are its **contents**. Let $z$ be the list of their amounts, $z_{i}$ for kind $i$. The amounts are numbers of molecules, except for the membrane, which is counted by its area. Some contents are only passing through: food that has just entered, and pieces not yet assembled. Others take part in making without being used up by it, such as an enzyme, a pore, or the membrane. These are the **parts**.

The kinds of part a cell makes, and the shares in which it makes them, are its **parts list**. In a real cell the list is written in a molecule, which is copied and handed to both daughters. How that is done, and what it costs, is the subject of Chapter 7. Here the list is taken as given and is inherited whole.

Bath and list are the conditions of the problem, as temperature and volume are for a gas. The contents are what must be found.

## 1.2 Twice the cell does twice as much

Let $F$ be the rate at which each content changes, by every process together:

$$
\frac{dz}{dt} = F(z) \qquad\qquad\text{(1.1)}
$$

$F$ may be as complicated as chemistry can make it. One thing about it is simple. Reactions inside depend on concentrations, and the total rate of a reaction is a concentration law times the volume. Exchange with the bath is proportional to the membrane, which is itself one of the contents. Put two cells of the same composition side by side, call them one, and every amount and every rate has doubled:

$$
F(s z) = s\thinspace F(z) \qquad\qquad\text{(1.2)}
$$

A function with this property is said to be of degree one. The property is that of extensive quantities in thermodynamics, extended to rates. It says that a cell has no preferred size. It fails when distance matters, either because the inside is not stirred or because the shape no longer lets the membrane grow with the rest.

Euler’s theorem on such functions allows (1.1) to be written as a matrix equation, without approximation:

$$
F(z) = K(z)\thinspace z, \qquad K_{ij} = \frac{\partial F_i}{\partial z_j} \qquad\qquad\text{(1.3)}
$$

$K$ is the table of responses: how much faster content $i$ is made when a little of content $j$ is added. By (1.2) it depends on the proportions of the contents and not on their amounts.

## 1.3 The state

Look for a state in which all contents grow alike, in proportion to $e^{\lambda t}$. Then

$$
K(z)\thinspace z = \lambda\thinspace z \qquad\qquad\text{(1.4)}
$$

**The growing cell is an eigenstate, and its growth rate is the eigenvalue.** The state fixes the proportions of the contents. Their amounts remain free, as the amplitude of an eigenvector always does.

Equation (1.4) has the form of an eigenvalue problem but not the linearity of one. The matrix depends on the state it acts on. The parts make the conditions under which the parts are made. The same circle appears in the theory of many particles, where each moves in a field that all of them produce, and the state must be found self-consistently. Section 1.8 shows that the likeness is more than one of form.

Does such a state exist? Measure the size of a cell by the mass of its contents, and let $y$ be the contents per unit mass. By (1.2), $y$ has a motion of its own, whatever the size:

$$
\frac{dy}{dt} = F(y) - \lambda(y)\thinspace y \qquad\qquad\text{(1.5)}
$$

where $\lambda(y)$ is the rate at which mass is gained at composition $y$. No amount can become negative, since what is absent can’t be used up. So the flow (1.5) never leaves the set of possible compositions, which is closed and bounded and has no holes. By Brouwer’s theorem a flow on such a set has at least one point of rest. **For any parts list in any bath, there is at least one composition that the cell would keep.**

The theorem promises less than it seems to. The state it finds may be shrinking and not growing. There may be several, and none need be stable. The state is stable if $\lambda$ exceeds the real part of every other eigenvalue of $K$: a disturbance then grows more slowly than the cell does, and is left behind.

Division has not been mentioned, because (1.4) doesn’t notice it. Cut a cell into pieces of the same composition, and by (1.2) each piece goes on as before. The steady state of an engine returns to itself in time. The growing state returns to itself in time and scale together, and division takes out the scale.

## 1.4 Closure

The state found by Brouwer’s theorem may lack some of the parts. We want the one that has them all.

Parts are lost. They break, and growth thins them out. In a state that keeps its proportions, each part must be replaced as fast as it is lost, and all of it must be made by the parts present, out of food, or taken up by them from the bath. This is the **closure condition**:

$$
F(z) = \lambda z, \qquad z_i > 0 \ \text{for every part on the list}, \qquad\lambda\ge0 \qquad\qquad\text{(1.6)}
$$

It is the same equation as (1.4). **To say that a list of parts is closed is to say that it has a growing state with every part in it.**

A list may fail in two ways. A part may be on it that no part makes and the bath doesn’t supply; growth then dilutes it to nothing. Or each part may be made, but not for the others. Two parts that each make only themselves, at different rates, never keep their proportions, and the slower one vanishes from the mixture. A closed list is one whose parts are made for one another. A cell that goes on growing when the bath holds no ready-made parts is a prototroph. One that stops growing when a part is removed from the bath is an auxotroph for that part. Equation (1.6) is the same for both, since $F$ includes what is taken up.

The sign of $\lambda$ can be read from a count. Let part $j$ make part $i$ at the rate $M_{ij}$, at the composition of the state, and let it be lost at the rate $d_{j}$. During its life it makes $M_{ij}/d_{j}$ of part $i$. Let $ℛ$ be the largest eigenvalue of this table of replacements. Then

$$
\lambda\ge0 \quad\Longleftrightarrow\quadℛ \ge1, \qquad\text{and}\qquadℛ = 1 + \frac{\lambda}{d} \qquad\qquad\text{(1.7)}
$$

with the second relation when all parts are lost at the same rate $d$. **On average, the parts of a living thing make at least one replacement each before they fall apart.** Exactly one is standing still.

**The dead states.** Suppose a part can be made only with its own help. Once it is absent it stays absent, and the compositions without it form a closed world of their own, one face of the set in which $y$ moves. Brouwer’s theorem applies on that face too. So the same equation, on the same bath, has other solutions, in which something is missing. If the other parts can’t be kept up without it, they decay. These are the dead states of the list. The bath allows them as readily as it allows the living one.

This tells what a cell must inherit. It must receive some of every part that can’t be made without itself. Of parts that can be made only by one another, it must receive some of at least one. The rest it could rebuild.

## 1.5 The least cell

The smallest list that describes a cell and not merely a reaction has two parts, a machine that builds and a membrane that lets food in and holds what is built.

Let there be $M$ machines and an amount $W$ of membrane. Food stands at $c_{0}$ in the bath and at $c$ inside. It crosses at a rate proportional to $W(c_{0} - c)$ and is built into parts at a rate proportional to $M(c - c_{1})$, where $c_{1}$ is the level at which building stalls. If there is little free food inside, the two rates are equal, and $c$ can be eliminated:

$$
J = \big(1-e^{-X}\big)\thinspace\frac{pW\thinspace kM}{pW + kM}, \qquad e^{-X} = \frac{c_1}{c_0} \qquad\qquad\text{(1.8)}
$$

Here $p$ and $k$ are the greatest rates at which a unit of membrane can admit and a machine can build, and $X$ is the fall in free energy, in units of $kT$, from food in the bath to finished part. The two steps act like resistances in series. $J$ is of degree one, as it must be.

The list says that a share $f$ of what is built is machine and $1 - f$ is membrane. Parts of both kinds are lost at the rate $d$. Hence

$$
\frac{dM}{dt} = fJ - dM, \qquad\frac{dW}{dt} = (1-f)J - dW \qquad\qquad\text{(1.9)}
$$

Let $y$ be the share of machines in the contents. From (1.9), $dy/dt$ is the rate of building per part times $(f - y)$. A cell of any composition that can build at all moves towards $y = f$ and stays there. So there is one growing state, it is stable, and its growth rate is

$$
\lambda= \big(1-e^{-X}\big)\thinspace\frac{p\thinspace k\thinspace f(1-f)}{p(1-f) + k f} \ -\  d \qquad\qquad\text{(1.10)}
$$

![Figure 1.1](figures/least-cell.png)

**Figure 1.1.** The least cell, with $p = 4$, $k = 1$, $d = 0.12$ in arbitrary units and a strong push. Left: growth rate for each list. Right: the share of machines in cells with the best list, from seven starting compositions. A trace of the scarcer part is enough. Without any, the cell stays dead.

Three solutions of (1.4) are present: the growing state, a cell with no membrane, and a cell with no machines. In the last two nothing is built, and $\lambda= -d$.

A list of machines alone, $f = 1$, gives a dead cell, and so does a list of membrane alone. Between them is a best list:

$$
f^\ast  = \frac{\sqrt p}{\sqrt p + \sqrt k}, \qquad\lambda^\ast  = \big(1-e^{-X}\big)\thinspace\frac{p\thinspace k}{(\sqrt p + \sqrt k)^2} - d \qquad\qquad\text{(1.11)}
$$

If $\lambda^{\ast}$ is negative, no list of these two parts can live in this bath. There is a threshold in the push $X$ as well. It lies above zero, because parts decay: a cell in a bath only slightly better than equilibrium can build, but not fast enough.

## 1.6 What a part is worth

Take two cells of the same size and different composition. Both settle into the growing state, and from then on their contents stand in a constant ratio. Let $V(z)$ be this lasting size, relative to a cell that was in the growing state from the start. It is the cell’s **prospects**: its descendants in the long run, against those of the average cell. Prospects grow at the rate $\lambda$ along any course the cell takes, so

$$
F(z)\cdot\nabla V = \lambda\thinspace V, \qquad V(sz) = s\thinspace V(z) \qquad\qquad\text{(1.12)}
$$

In the growing state, $\nabla V$ is the left eigenvector of $K$ belonging to $\lambda$. The right eigenvector says how much of each part there is. The left one says how much a little more of it would be worth.

For the least cell (1.12) can be solved:

$$
V \propto M^{\alpha}\thinspace W^{1-\alpha}, \qquad\alpha= \frac{p(1-f)}{p(1-f)+kf} \qquad\qquad\text{(1.13)}
$$

The share $\alpha$ of the cell’s worth is held in its machines. It is also the share of control that machines have over building: raise $k$ by one per cent, and $J$ rises by $\alpha$ per cent. A part is worth much when it is the one that holds the others up. If either part is wholly missing, $V = 0$. **A dead cell is one without prospects.** This is a statement about its future, and no inventory of its contents replaces it.

On the best list $\alpha= f$. The share of building given to each part then equals the share of worth it holds, so that a unit of membrane and a unit of machine are worth the same. If they weren’t, it would pay to make less of one and more of the other.

## 1.7 Standing still

Let $G$ be the free energy of the contents, $\dot W$ the free energy taken from food per unit time and $D$ the rate at which free energy is dissipated, all in units of $kT$. Then

$$
\lambda\thinspace G = \dot W - D, \qquad D \ge0 \qquad\qquad\text{(1.14)}
$$

In the least cell let each part store $g$. Building at the rate $J$ takes $J(g + X)$ from food. The dissipation is $JX$ in building, and $g$ for every part that falls apart. When the cell stands still, building just matches loss, and $D$ equals the whole of what is taken in. **Nothing is stored, nothing changes, and the food is spent all the same.** The cost of existing is $d(g + X)$ per unit time for each part.

This is what sets a cell apart from a crystal. A crystal in a saturated solution also keeps its form, but it is at equilibrium there, and lasts for nothing. A flame does pay to stand still. But a flame has no parts list: the fuel decides what it is, and it can be lit from anything hot.

## 1.8 One cell and many

A single cell is not quite described by (1.4). Its molecules are counted in whole numbers, reactions happen by chance, its genome is copied at one moment and not gradually, and at some moment it divides. Put all of this into the internal state, and let $x$ be the label of that state. Now consider not one cell but a large number, so dilute that none affects another. Let $n_{x}$ be the mean number in state $x$. Twice as many cells do twice as much, whatever each is doing, so

$$
\frac{dn}{dt} = L\thinspace n, \qquad L\thinspace n = \lambda\thinspace n \ \text{ in steady growth} \qquad\qquad\text{(1.15)}
$$

This equation is linear, and exactly so. It is linear because cells are independent of one another. Equation (1.4) is linear only in appearance, because the parts of one cell are not.

**Table 1.1.** One cell and many cells.

|  | One cell | Many cells |
| --- | --- | --- |
| Equation | $K(z)\thinspace z = \lambda z$ | $L n = \lambda n$ |
| The unknown | How much of each part | How many cells in each state |
| Reason for its form | Twice the cell does twice as much | Twice as many cells do twice as much |
| Linear? | No. $K$ depends on $z$ | Yes. $L$ is fixed by bath and list |
| Exact? | When numbers of molecules are large | Always, in a held, dilute bath |
| Right eigenvector | The composition | The mix of cell states |
| Left eigenvector | The worth $\nabla V$ of each part | The prospects $v$ of each state |

The two are one theory. In passing from the amounts $z$ to the numbers of cells at each $z$, a crooked motion of points becomes a linear flow of a density. Mechanics does this when it passes from Newton’s equations to Liouville’s. When numbers of molecules are large, the function $V$ that solves (1.12) is also the left eigenvector of $L$, with the same $\lambda$. Division doesn’t disturb this, for by (1.12) two half-cells have together the prospects of the whole.

In the other direction, take (1.15), multiply by the contents of each state and add over all cells. Division shares contents out and changes no sum. If cells do not die whole,

$$
\lambda\thinspace\langle z\rangle= \langle F(z)\rangle\qquad\qquad\text{(1.16)}
$$

exactly, with averages over the cells of the population. Equation (1.4) follows if the average of $F$ is replaced by $F$ of the average. **$L$ is the many-body problem, and $K$ is its mean field.** What the replacement costs is worked out in Chapter 2.

The larger equation also has room for more. States that can’t be reached from one another fall into separate blocks of $L$: the dead, and each list with its own growing state. Mutation is a small leak between the blocks. Each block has its own $\lambda$, and in the long run the largest prevails. A mixture of two kinds of cell is therefore no difficulty for (1.15). For (1.4) it is meaningless, since the sum of two growing states isn’t the state of any cell.

## 1.9 Why cells divide

If (1.2) held without limit, a cell would never need to divide. It is geometry that objects. Growth multiplies the area $A$ of the membrane and the volume enclosed by the same factor, and no body keeps its shape while doing that.

Let a cell be born as a sphere of area $A_{0}$, and let area and volume both grow by the factor $s$. A sphere holding the new volume needs only the area $s^{2/3}A_{0}$. The membrane in excess is

$$
\frac{\Delta A}{A_0} = s - s^{2/3} \qquad\qquad\text{(1.17)}
$$

which is zero at birth and grows steadily (Figure 1.2). When $s = 2$ the cell has the area and the volume of exactly two spheres like the first. **Growth in fixed proportions makes the membrane of the next cell, and division is the shape in which the proportions fit again.** Whether the membrane finds that shape unaided is a question about its mechanics, and it is open (Chapter 13).

![Figure 1.2](figures/why-cells-divide.png)

**Figure 1.2.** A cell whose area and volume have both grown by the factor $s$. Left: outlines with exactly that area and volume, drawn as two equal spheres that overlap. This is one family of shapes among many, chosen because it begins as one sphere and ends as two. Right: the area made, and the area that a sphere of the new volume would need.

A cell that kept its shape would have to give up its proportions. One that keeps its proportions and divides can go on for ever.

## 1.10 The living state

The chapter can be put in a sentence. Given a bath and a list of parts, **the cell is the state, bounded by a membrane that it keeps up, in which every part on the list is replaced at least as fast as it is lost.** Its composition is the right eigenvector of $K$, its growth rate the eigenvalue, and the worth of its parts the left eigenvector.

**Table 1.2.** The questions of this book, put to the growing state.

| Question | Answer |
| --- | --- |
| What grows? | Everything on the list, in proportion, at the rate $\lambda$ |
| What dissipates? | Building, and the replacement of what falls apart, even at $\lambda= 0$ |
| What decays? | Every part. A list is closed when $ℛ \ge1$ |
| What crosses the boundary? | Food, in proportion to the membrane the cell has made |
| What could kill it? | Loss of any part that can’t be made without itself |
| What is inherited? | The list, and some of every such part |

## 1.11 Magnitudes

A ribosome is the machine that builds machines. It joins about 15 amino acids a second and contains about 7,400 of them, so it needs some 8 minutes to make the protein of another ribosome. This is $1/k$, and it bounds the growth of every cell that builds in this way: even one made of ribosomes alone could multiply by no more than $e$ in that time. *E. coli* at its fastest doubles in about 20 minutes, which is within a factor of four of the bound.

The bulk of its protein falls apart at about 1% an hour. At one doubling an hour $\lambda= 0.69$ per hour, and $ℛ$ is about 70. A fast bacterium is very far from standing still. For one that doubles once in three days, growth and decay are equal, and $ℛ = 2$.

## Problems

**1.1 Alone together.** Two parts each make only themselves, at rates $k_{1} > k_{2}$, and are lost at the same rate. Find all solutions of (1.4) and show that none has both parts. Now let a common machine build both in fixed shares. What has changed?

**1.2 A longer chain.** Building requires $n$ parts in series, so that $1/J$ is the sum of $1/(k_{i}z_{i})$. Show that the best list has shares proportional to $1/\sqrt{k_{i}}$, and that then $\lambda^{\ast} + d = (\Sigma 1/\sqrt{k_{i}})^{-2}$. What does each further part cost?

**1.3 Membrane from the bath.** Let the membrane take up its own material from the bath at the rate $q$ per unit of membrane, and let machines build only machines. Show that the cell has a growing state with both parts only if $q < k$, and find its composition. What becomes of the shape when $q > k$?

**1.4 The crystal.** A crystal grows at a rate proportional to its surface. Show that it has no growing state in the sense of (1.4). In what sense does it still make more of itself?

**1.5 Two tables.** In the least cell one may also write $F = K'z$, with $K'$ the table $M_{ij}$ of who makes what, less the losses. Show that $K'$ and $K$ have the same right eigenvector in the growing state, and that in general only $K$ has $\nabla V$ for its left one.

## Notes

The chapter assumes a held bath, a stirred interior, and a list inherited whole and without error. The last is a stated idealisation, removed in Chapter 7. In (1.8) every step has its reverse, and food inside is neglected as a content. The loss rate $d$ is a net rate, that of falling apart less that of forming unaided, and the second is neglected. Infinite push is a limit, taken for convenience in Figure 1.1.

- Rates of degree one, the separate motion of the composition, and the exponential growth that follows are treated by [Lin, Kussell, Young and Jacobs-Wagner](https://pmc.ncbi.nlm.nih.gov/articles/PMC7668091), who call such networks scalable. They also show that growth requires at least one autocatalytic circuit. The use of Brouwer’s theorem here is elementary, and no priority is claimed for it.
- How steady growth depends on what triggers division is studied [here](https://arxiv.org/html/2510.05675v2). A rule for division that looks only at concentrations does not hold the size of cells fixed.
- The replacement number has the form of the number of new cases per case in an epidemic. Relation (1.7) assumes that parts can only help the making of other parts.
- The left eigenvector as worth, and its relation to control, are developed in Chapter 5.
- That growth requires a balance of supply against building is the common theme of models of bacterial growth. Equations (1.11) and (1.13) in this form were not found in a short search. No claim of priority is made.
- The time for a ribosome to make its own protein is [a rule-of-thumb estimate](https://bionumbers.hms.harvard.edu/bionumber.aspx?id=107063), good to a factor of two or three. The decay of bulk protein is from [this entry](https://bionumbers.hms.harvard.edu/bionumber.aspx?id=109924). The doubling time of 20 minutes is the usual textbook figure.
- Equation (1.13) was compared with an exact calculation for a counted cell, shown in Chapter 2.

## Solutions

**1.1 Alone together.** Here $F_{1} = (k_{1} - d)z_{1}$ and $F_{2} = (k_{2} - d)z_{2}$, so (1.4) reads $(k_{1} - d - \lambda)z_{1} = 0$ and $(k_{2} - d - \lambda)z_{2} = 0$. If both amounts were positive, $\lambda$ would have to equal both $k_{1} - d$ and $k_{2} - d$, which differ. The solutions are part 1 alone, with $\lambda= k_{1} - d$, and part 2 alone, with $\lambda= k_{2} - d$. A mixture tends to the first, since the ratio $z_{2}/z_{1}$ falls as $e^{-(k_{1} - k_{2})t}$.

Now let part 1 be the common machine. It works at the rate $k$ and puts a share $f$ of its work into itself and $1 - f$ into part 2:

$$
\lambda= fk - d, \qquad\frac{z_2}{z_1} = \frac{1-f}{f}
$$

Both parts are present, although part 2 does nothing for part 1. What has changed is that part 2 no longer depends on its own numbers. It is made because it is on the list. It is also a burden, since the growth rate is lower than it would be at $f = 1$.

**1.2 A longer chain.** In the growing state $z_{i} = f_{i}s$, where $s$ is the number of parts, and each part is lost at the rate $d$. So $\lambda+ d = J/s$, or

$$
\frac{1}{\lambda+ d} = \sum_i \frac{1}{k_i f_i}, \qquad\sum_i f_i = 1
$$

By the Cauchy–Schwarz inequality,

$$
\Big(\sum_i \frac{1}{k_i f_i}\Big)\Big(\sum_i f_i\Big) \ \ge\  \Big(\sum_i \frac{1}{\sqrt{k_i}}\Big)^2
$$

with equality when $f_{i}$ is proportional to $1/\sqrt{k_{i}}$. This is the best list, and it gives the stated $\lambda^{\ast}$. Each further part adds $1/\sqrt{k}$ to $(\lambda^{\ast} + d)^{-1/2}$. For $n$ parts of equal rate, $\lambda^{\ast} + d = k/n^{2}$. Twice as many steps in series make growth four times slower, once because there are twice as many parts to build and once because each has half the share.

**1.3 Membrane from the bath.** Absorb the factor $1 - e^{-X}$ into $p$ and $k$. Then

$$
\frac{dW}{dt} = (q-d)\thinspace W, \qquad\frac{dM}{dt} = \frac{pW\thinspace kM}{pW+kM} - d\thinspace M
$$

If $W$ is not zero, the first equation fixes $\lambda= q - d$. The second then requires $pWk/(pW + kM) = q$, or

$$
\frac{W}{M} = \frac{q\thinspace k}{p\thinspace(k-q)}
$$

This is positive only if $q < k$. The state is stable: with less membrane than this the machines grow more slowly than the membrane, and with more they grow faster. The cell is an auxotroph for its membrane, and the membrane sets the pace. The machines only adjust their numbers to it.

When $q > k$ no supply of food lets machines keep up. The ratio $W/M$ rises without limit and the composition tends to membrane alone, a dead state. There is then more and more surface for the same contents. The cell must fold, put out tubes, or divide into ever smaller cells that hold ever less.

**1.4 The crystal.** Let $z$ be the number of molecules. The surface is proportional to $z^{2/3}$, so $F = cz^{2/3}$ and $F(sz) = s^{2/3}F(z)$, which is not of degree one. Equation (1.4) would give $\lambda= cz^{-1/3}$. This changes as the crystal grows, so no state keeps its rate. Instead $z^{1/3}$ rises in proportion to time, and $z$ as its cube. The relative rate of growth falls to zero.

A crystal still makes more of itself in that new layers copy the order of the old ones, and new surface is made by surface. It lacks a way to return to its first size. If something outside breaks it in two whenever it reaches $2z_{0}$ molecules, the pieces multiply exponentially, with

$$
\lambda= \frac{\ln\thinspace2}{T}, \qquad T = \frac{3\thinspace z_0^{1/3}}{c}\thinspace\big(2^{1/3}-1\big)
$$

A stirred solution of crystals does this. The breaking is done by the stirrer, whereas a cell divides on its own account.

**1.5 Two tables.** Give all credit for building to the machines, which do it. With the contents in the order $M$, $W$,

$$
K' = \begin{pmatrix} fJ/M - d & 0 \cr  (1-f)J/M & -d \end{pmatrix}
$$

and $K'z = F$ by inspection. Also $Kz = F$, by Euler’s theorem (1.3). In the growing state $F = \lambda z$, so both tables have $z$ as a right eigenvector with eigenvalue $\lambda$.

For the left eigenvector, differentiate (1.12) with respect to $z$:

$$
(\nabla V)\thinspace K + F\cdot\nabla(\nabla V) = \lambda\thinspace\nabla V
$$

In the growing state $F = \lambda z$. Since $V$ is of degree one, $\nabla V$ is of degree zero and doesn’t change along $z$, so the middle term vanishes. Therefore $(\nabla V)K = \lambda\nabla V$.

The left eigenvector of $K'$ is (1, 0), because $fJ/M - d = \lambda$. It says that all the worth lies in the machines and none in the membrane. That is wrong: by (1.13) the membrane holds the share $1 - \alpha$. $K'$ records who does the work. $K$ records what would be lost if a little of a part were missing, and this includes the help a part gives to work done by others. The two agree only when each part’s output depends on its own amount alone.


# 2. Methods

A cell is small enough for its molecules to be counted and large enough for most of the counts not to matter. Two languages are in use for such things: probabilities of events, and smooth equations for amounts. They are often presented as rival models. **They are one description, taken with more or less detail, and the detail to keep is fixed by times, numbers and distances.** This chapter sets out the full description, the rules that thermodynamics lays on it, and the price of each simplification.

The bath, the contents $z$, the parts list and the growing state are those of Chapter 1. Free energies are in units of $kT$.

## 2.1 States and events

The **state** $x$ of a cell is everything about it that must be known to give the rates of what can happen next. The **events** are what happens: a molecule crosses, two react, a part breaks, the cell divides.

The definition of a state looks harmless and carries most of the weight. If the future depends on something besides $x$, that something belongs in $x$. A gene that is on or off, a genome half copied, an old pole and a new one are all part of the state when they alter rates for long enough to matter. With enough put into $x$, events have no memory, and each has a definite rate.

For two dilute substances $A$ and $B$ in a volume $V$, an event needs one molecule of each to meet. The number of pairs is the product of the counts, and a given pair meets the more rarely the larger the volume:

$$
\text{rate} = k\thinspace\frac{n_A\thinspace n_B}{V} \qquad\qquad\text{(2.1)}
$$

This is the law of mass action, for counts. If all counts and the volume are doubled, the rate doubles. That is the property of degree one on which Chapter 1 rests.

## 2.2 What thermodynamics says about rates

It says nothing about how fast an event is. It fixes the ratio of an event to its reverse. Let $L_{yx}$ be the rate of going from $x$ to $y$, $G$ the free energy of a cell in a given state, and $w$ the free energy the bath gives up in the event. Then

$$
\frac{L_{yx}}{L_{xy}} = e^{\sigma_{yx}}, \qquad\sigma_{yx} = w_{yx} - (G_y - G_x) \qquad\qquad\text{(2.2)}
$$

The reason is short. Close the box and wait. At equilibrium the states have probabilities proportional to $e^{-G}$, bath included, and each event is as frequent as its reverse. That fixes the ratio. But a molecule about to react doesn’t know whether the box is closed, so the ratio is the same when it is open.

The quantity $\sigma$ is the free energy dissipated in the event. **Each event is more frequent than its reverse by the exponential of what it dissipates.** An event with no reverse would dissipate without limit. One may write it as a convenience, when the reverse is too rare to matter, but the rule that every event has a reverse is never given up.

Counting and thermodynamics are not independent. For dilute contents the free energy is

$$
G(n) = \sum_i \Big[\thinspace  n_i\thinspace\mu_i^\circ+ \ln\thinspace n_i! - n_i\thinspace\ln\thinspace\frac{V}{v_0} \Big] \qquad\qquad\text{(2.3)}
$$

with $v_{0}$ a fixed reference volume. The term $\ln\thinspace n!$ is there because molecules of a kind are alike. Put (2.3) in (2.2), and the factors of $n$ in (2.1) come out of it. Mass action and the ideal free energy are the same assumption.

**Cycles.** Follow a series of events that brings the cell back to its starting state. $G$ returns to its first value, so all its changes cancel, and

$$
\prod_{\text{cycle}} \frac{L_{yx}}{L_{xy}} = e^{A}, \qquad A = \sum_{\text{cycle}} w_{yx} \qquad\qquad\text{(2.4)}
$$

The drive $A$ of a cycle is what the bath gives up in one turn. If the bath is at equilibrium with itself $A$ is zero, and the cycle turns as often one way as the other, whatever catalysts are present. An enzyme can choose which cycles are fast. It can’t choose which way they run. Chapter 9 builds the theory of enzymes on this.

## 2.3 Cells that multiply

For a system that doesn’t divide, the probability $p$ of each state obeys $dp/dt = Lp$, the master equation. What leaves one state arrives at another, so every column of $L$ adds up to zero and the total probability is one.

Let the system now be a cell in a dilute, held bath. An event may take away one cell and leave two, or none. The mean numbers of cells in each state obey the same equation,

$$
\frac{dn}{dt} = L\thinspace n, \qquad\sum_y L_{yx} = b_x - \delta_x \qquad\qquad\text{(2.5)}
$$

and only the columns have changed. They add up to the rate $b$ at which a cell in state $x$ divides, less the rate $\delta$ at which it dies. **Probability is the special case of number in which nothing multiplies.** The familiar steady state is the eigenvector of $L$ with eigenvalue zero. The growing state is the eigenvector with eigenvalue $\lambda$, and nothing requires $\lambda$ to be zero.

Equation (2.5) is exact for means at any numbers, even for a single founding cell. It is silent about chance in the number of cells itself. A line that grows on average may still die out in its first few generations (Problem 2.1).

## 2.4 What is dissipated, and what is seen of it

Consider one kind of event in the whole population. Let it occur $a$ times per unit time, and its reverse $b$ times. The force behind it is $\ln(a/b)$, and the rate of dissipation is

$$
D = \sum_{\text{events}} (a-b)\thinspace\ln\thinspace\frac{a}{b} \ \ge\  0 \qquad\qquad\text{(2.6)}
$$

Every term is positive or zero, since the two factors always have the same sign. This $D$ is the one that stands in $\lambda G = \dot W - D$. It belongs to the population as a whole, dying cells included, at one moment.

There is a second quantity, the $\sigma$ of (2.2) added up along the history of one line of cells. It obeys a stronger law, the fluctuation theorem, of which the positive sign is only the average. Chapter 3 derives it for growing matter. The two should not be confused: one counts events in all cells, the other follows the lines that survive.

Now suppose that some states can’t be told apart, or that we choose not to. Their events are added together, and $a$ and $b$ become sums. The function $(a - b)\thinspace\ln(a/b)$ is convex and of degree one, and for such a function the value at a sum never exceeds the sum of the values:

$$
\Big(\sum_i a_i-\sum_i b_i\Big)\thinspace\ln\thinspace\frac{\sum_i a_i}{\sum_i b_i} \ \le\  \sum_i (a_i-b_i)\thinspace\ln\thinspace\frac{a_i}{b_i} \qquad\qquad\text{(2.7)}
$$

**What is left out of a description goes on dissipating unseen.** A simplified model may give the right rates and the right growth. The dissipation it shows is a lower bound. The two sides of (2.7) agree when all the events that were joined had the same force, and in particular when the states that were merged are at equilibrium with one another and the joined events take the same free energy from the bath.

## 2.5 Fast and slow

Most of what happens in a cell is finished long before anything we care about. Let some events be fast and others slow. The fast ones settle into a steady distribution $\pi(u)$ over the fast variables $u$, at each value of the slow ones. A slow event then proceeds at its average rate:

$$
\bar k = \sum_u \pi(u)\thinspace k(u) \qquad\qquad\text{(2.8)}
$$

The fast variables have gone from the state. Their effect remains in the way $\bar{k}$ depends on the slow ones. This was done for the food inside the least cell, which vanished from the state and left behind a building rate that is no longer mass action. Every law of saturation in this book arises so.

A variable may be removed when it turns over many times while the slow ones change once. In a growing cell the amounts themselves change at the rate of growth, so a pool in which molecules stay for a time $\tau$ can be removed when $\lambda\tau$ is small. For ATP this is about $10^{-4}$. For a protein that lasts it is one or more, and proteins must stay.

It may be objected that a pool of a few molecules can’t be replaced by an average. Whether it can depends on the waiting time. Let a pool hold $n$ molecules on average, each staying for a time $\tau$ at random. The relative variance of its average over a time $T$ is

$$
\frac{2\tau}{n\thinspace T} \qquad\qquad\text{(2.9)}
$$

The number that must be large is $nT/\tau$, the number that pass through. **What makes a quantity definite is not how many molecules are present but how many come and go while it is being read.** A bacterium holds some 15 free protons, each for about a microsecond. Over a millisecond its acidity is definite to about one per cent.

## 2.6 The mean field

Multiply (2.5) by the contents of each state and add. Division shares contents out without changing their sum, so if cells don’t die whole,

$$
\lambda\thinspace\langle z\rangle= \langle F(z)\rangle\qquad\qquad\text{(2.10)}
$$

The equation of Chapter 1, $F(z) = \lambda z$, has the function outside the average. How far apart are the two?

First, size makes no difference. $F$ is of degree one, so cells of the same composition and different size can be averaged without error, and the whole cycle from birth to division drops out. **The mean field is exact in size. It errs only through differences of composition.**

Second, the error often has a definite sign. Let every component of $F$ be concave, as it is when rates saturate or need two different parts, and let more of one part never slow the making of another. Then the average of $F$ is no greater than $F$ at the average, and so $F(\langle z\rangle) \ge\lambda\langle z\rangle$. A large cell started with the contents $\langle z\rangle$ therefore grows at least as fast as $\lambda$, and goes on doing so. Writing $\lambda_{K}$ for its growth rate in the growing state,

$$
\lambda\ \le\  \lambda_K \qquad\qquad\text{(2.11)}
$$

**In such a cell chance never helps.** Molecules that arrive in unequal numbers leave some cells with machines they can’t feed, and others with food they can’t use. Where a rate curves upwards, as when several copies of one part must act together, chance may help.

Third, the size of the error is known. Take the least cell of Chapter 1, now counted molecule by molecule, with parts dealt at random at division. Let it hold $s$ parts of which $M$ are machines. To leading order the scatter of $M$ is that of $s$ parts each drawn as a machine with probability $f$:

$$
\big\langle(M - f s)^2 \big\rangle= f(1-f)\thinspace s \qquad\qquad\text{(2.12)}
$$

This holds at every size between birth and division. Growth adds parts by drawing them, loss removes them blindly, and division deals them blindly, and a random draw is left random by all three. Let $j(y)$ be the rate of building per part at machine share $y$. Then

$$
\lambda= \lambda_K + \frac{f(1-f)\thinspace j''(f)}{2\thinspace\langle s\rangle} + \dots\qquad\qquad\text{(2.13)}
$$

![Figure 2.1](figures/counted-cell.png)

**Figure 2.1.** The least cell, counted. Left: growth rate against the mean number of parts, for $p = k = 1$, $f = \tfrac12$, $d = 0.05$. Right: the prospects of a cell with 60 parts, by its number of machines, for $p = 4$, $k = 1$, $f = \tfrac12$. The curve is equation (1.13).

When $p = k$ the correction is a fraction $1/\langle s\rangle$ of the rate of building. The mean field is off by one per cent for a cell of a hundred parts, and by less than one part in a million for a bacterium with its three million proteins. For the whole budget of a cell it is as good as exact.

## 2.7 Where counts can’t be avoided

The expansion in $1/\langle s\rangle$ hides two effects, because both are exponentially small in a number. When the number is small they are not small at all.

**Nothing left.** Let a part that can’t be made without itself be present in $N$ copies at division, each dealt at random. A daughter gets none with probability $2^{-N}$. If division takes a time $T$ and such daughters are lost,

$$
\lambda\thinspace T = \ln\big[\thinspace2\thinspace(1-2^{-N})\thinspace\big] \qquad\qquad\text{(2.14)}
$$

With $N = 1$ this is zero. The copy is handed on, and nothing multiplies. With $N = 2$ a quarter of the daughters are lost, where a mean field would see one copy each and no loss. With $N = 20$ the loss is one in a million. A cell with many such parts, $K$ kinds in all, needs $N$ well above $\log_{2}K$ of each. For 4,000 kinds, $\log_{2}K$ is 12.

A genome is present in two copies at division. **It can’t be left to chance, and it is the one part that a cell must hand over by a mechanism.** Its copying and its transmission are therefore written with events and not with amounts.

**Rare passages.** If the smooth equations have two stable states, they never pass from one to the other. A counted cell does, after a time that grows as the exponential of the number of molecules involved. The mean field then fails after a long time, however good it is at each moment. Whether a gene switches by itself, whether a dying cell recovers, and whether dead matter comes to life are questions of this type.

## 2.8 Distance

So far a cell has been a point. It has positions as well, and they too can be put in the state. They may be left out when mixing is one of the fast events of Section 2.5. A molecule with diffusion constant $D_{A}$ that lasts for a time $\tau$ travels

$$
\ell= \sqrt{D_A\thinspace\tau} \qquad\qquad\text{(2.15)}
$$

If $\ell$ is much greater than the cell, the substance is uniform. If it is less, the substance has a map and not merely an amount, and $D\nabla^{2}c$ must be added to its equation. Chapter 4 applies this to bacteria, which are uniform for nearly everything.

Even in a uniform cell diffusion sets a limit. Two molecules react no faster than they meet. In three dimensions, if they react on touching at distance $r$,

$$
k \ \le\  4\pi\thinspace(D_A + D_B)\thinspace r \qquad\qquad\text{(2.16)}
$$

This is the greatest value of the constant in (2.1). That it is a constant at all depends on the number of dimensions. In space, two molecules that miss each other have a fair chance of never meeting again. In a plane they always meet again. For reactions between parts within a membrane there is strictly no rate constant: $k$ falls slowly, as one over the logarithm of the distance between partners. **The mean field is at its weakest in the membrane.** The phenomenon is known from the theory of phase transitions, where fluctuations matter more the fewer the dimensions.

## 2.9 Crowding

The inside of a cell isn’t dilute. Large molecules occupy between a third and a half of the interior of *E. coli*. Each excludes the others from its own neighbourhood, and the free energy (2.3) gains a term. For equal hard spheres that fill a fraction $\varphi$ of the volume, the free energy of adding one more rises by

$$
\ln\thinspace\gamma= \frac{8\varphi- 9\varphi^2 + 3\varphi^3}{(1-\varphi)^3} \qquad\qquad\text{(2.17)}
$$

At $\varphi= 0.34$ this is 6.2, so such a molecule behaves as if it were some 500 times as concentrated. Crowding of this strength is no small correction.

Why may it so often be left out? Because the growing state keeps its proportions. $\varphi$ is a ratio of contents to volume, and so is every $\gamma$. **In steady growth crowding is constant, and is absorbed into the constants.** Equation (2.2) holds with the true $G$, rates remain of degree one, and every result of Chapter 1 stands. The dilute form of the equations is kept, with rate constants that are those of the cell and not those of the test tube.

Crowding must be brought back when $\varphi$ itself changes: when water leaves or enters, when a cell runs out of food and shrinks, when the density of the contents is the question. It must also be brought back when attraction makes the contents separate into regions of different composition. Then one state has become two, and no change of constants will describe it. The same line is drawn in the physics of liquids, between a dense phase and a change of phase.

## 2.10 Choosing

The choice of method is a matter of comparing numbers. Ask in this order:

**Table 2.1.** How to choose a description.

| Compare | If large | If small |
| --- | --- | --- |
| Time of interest against turnover time of a variable | Remove the variable by (2.8) | Keep it in the state |
| Molecules that pass during that time, $nT/\tau$ | Use its amount | Count events |
| Copies at division of a part that can’t be remade | Treat as dealt evenly | Count, and ask how it is handed on |
| Distance $\ell$ against the size of the cell | Use one value for the cell | Use a map |
| Time to cross between stable states against time of interest | Treat them as separate kinds | Use the master equation |
| Change of $\varphi$ during the process | Use the true $G$ | Absorb $\gamma$ into the constants |

One cell may need several answers at once. The usual case is a genome that is counted, proteins that are amounts, and small molecules that have been removed. The rest of the book uses the simplest language that can state the question.

## 2.11 The chapter’s answers

**Table 2.2.** The questions, put in the language of states and events.

| Question | How it is put in this language |
| --- | --- |
| What grows? | The leading eigenvector of $L$ |
| What dissipates? | Every event, by (2.2). A simplified description shows only part, by (2.7) |
| What decays? | Any part, by events whose reverse is rare but not absent |
| What crosses the boundary? | Events with $w \ne0$. They are the only place where the bath enters |
| What could kill it? | Chance, when a needed part is present in few copies, (2.14) |
| What is inherited? | The state, dealt between two daughters by the columns of $L$ |

## Problems

**2.1 A line that dies.** Cells divide at the rate $b$ and die at the rate $\delta< b$, whatever their state. Show that a single cell founds a lasting line with probability $1 - \delta/b$. What does (2.5) give for the mean number of its descendants, and how large are the lines that do last?

**2.2 Mass action from entropy.** Derive the factors of $n$ in the forward and reverse rates of $A + B \rightleftharpoons C$ from (2.2) and (2.3). Which factor is $n + 1$, and why?

**2.3 An invisible motor.** Three states in a ring are driven round by $A$ units of $kT$ per turn. Two of them look alike. Show that the steady state of the merged system has no net flow and appears to dissipate nothing.

**2.4 A binomial cell.** Show that if parts are added by drawing machines with probability $f$, lost at random and dealt at random, a composition that is binomial at birth stays binomial. Where was it assumed that building does not depend on composition? Why does this not matter in (2.13) to the order given?

**2.5 Pairs.** Two copies of a chromosome are joined and pulled apart, but the pulling fails with probability $q$, and then both go to one daughter. Find $\lambda T$. Compare $q = \tfrac12$ with (2.14).

## Notes

The chapter assumes a held, dilute bath and independent cells. In (2.14), daughters without the part neither divide nor regain it.

- The master equation, the ratio (2.2) (known as local detailed balance) and the cycle rule (2.4) are standard. The thermodynamics of networks open to a bath is reviewed by [Rao and Esposito](https://arxiv.org/pdf/1807.09242).
- That ignoring fast hidden states underestimates dissipation is shown by [Esposito](https://arxiv.org/pdf/1112.5410), who splits the whole into three parts, none negative. The short argument from (2.7) is the log-sum inequality.
- Growth at composition-dependent rates of degree one is treated with noise by [Lin and co-workers](https://pmc.ncbi.nlm.nih.gov/articles/PMC7668091), and with large deviations [here](https://arxiv.org/pdf/2609.30970). Neither treats division. The bound (2.11) and the correction (2.13) were not found in a short search. No claim of priority is made.
- Random dealing at division, with pairs and clusters that make it more or less even, is analysed by [Huh and Paulsson](https://pmc.ncbi.nlm.nih.gov/articles/PMC3208402).
- [At least a tenth of the kinds of protein in *E. coli*](https://bionumbers.hms.harvard.edu/bionumber.aspx?id=114115) are present in fewer than 10 copies. The total of three million follows from [2 to 4 million per cubic micrometre](https://pmc.ncbi.nlm.nih.gov/articles/PMC3910158/).
- Equation (2.17) is that of Carnahan and Starling. The occupied fraction, [34 to 44%](https://bionumbers.hms.harvard.edu/bionumber.aspx?id=105814), is from Zimmerman and Trach. Real molecules are neither spheres nor alike, and the factor of 500 is a guide only.
- The numbers for protons are those of Chapter 4.
- The dots in Figure 2.1 are leading eigenvectors of $L$, computed without approximation for cells that divide at a fixed number of parts. The bound (2.11) was tested on 300 such cells with random rates of three concave forms and unequal losses, (2.7) on 2,000 random driven networks, and (2.9) by simulation. At 40 to 79 parts (2.12) holds to within 8%.

## Solutions

**2.1 A line that dies.** Let $\varepsilon$ be the probability that the line of one cell dies out. The first thing that happens to the cell is death, with probability $\delta/(b + \delta)$, or division, with probability $b/(b + \delta)$. After a division both daughters’ lines must die out, so

$$
\varepsilon= \frac{\delta}{b+\delta} + \frac{b}{b+\delta}\thinspace\varepsilon^2, \qquad(\varepsilon- 1)(b\thinspace\varepsilon- \delta) = 0
$$

The probability of having died out by time $t$ rises from zero and can’t pass the smaller root, so $\varepsilon= \delta/b$, and the line lasts with probability $1 - \delta/b$. Equation (2.5) has a single state here and gives the mean number $e^{(b - \delta)t}$. This mean includes the lines that have ended. The lines that last carry all of it at late times, so their mean size is

$$
\frac{b}{b-\delta}\ e^{(b-\delta)t}
$$

When $b$ is only slightly greater than $\delta$, a few lines are very large and most have ended. The mean describes neither.

**2.2 Mass action from entropy.** Let the state hold $a$, $b$ and $c$ molecules of $A$, $B$ and $C$. The event leads to $a - 1$, $b - 1$, $c + 1$. From (2.3),

$$
G_y - G_x = \Delta\mu^\circ+ \ln\thinspace\frac{c+1}{a\thinspace b} + \ln\thinspace\frac{V}{v_0}, \qquad\Delta\mu^\circ= \mu^\circ_C - \mu^\circ_A - \mu^\circ_B
$$

Nothing is taken from the bath, so $w = 0$ and (2.2) gives

$$
\frac{\text{forward rate}}{\text{reverse rate}} = e^{-\Delta\mu^\circ}\thinspace\frac{v_0}{V}\thinspace\frac{a\thinspace b}{c+1}
$$

In a dilute solution the meeting of an $A$ and a $B$ doesn’t depend on how many $C$ there are, and the breaking of a $C$ doesn’t depend on $A$ and $B$. The ratio can then be divided in only one way: the forward rate is $k_{+}ab/V$ and the reverse rate is $k_{-}(c + 1)$, with $k_{+}/k_{-} = v_{0}e^{-\Delta\mu^{\circ}}$. The factor is $c + 1$ because the reverse event starts from the state that the forward event has reached, in which there is one more $C$.

**2.3 An invisible motor.** Let the states be 1, 2 and 3, with 2 and 3 alike. In the steady state the same net flow $j$ passes along each side of the ring, $1 \to2 \to3 \to1$. The merged system has two states, 1 and the pair. The net flow from 1 to the pair is $j$ along the side to 2, and $-j$ along the side to 3. Their sum is zero. In (2.6) the total rates $a$ and $b$ are therefore equal, and the merged system shows no dissipation. The true dissipation is $jA$. It is hidden because every turn leaves state 1 on one side and returns on the other, and the sides can’t be told apart.

Nothing is special to the ring here. A steady state with only two visible states never shows a net flow, since what leaves one must return to it.

**2.4 A binomial cell.** Think of a binomial composition as a row of $s$ parts, each marked machine with probability $f$, independently of the others.

- *Addition.* The new part is marked by the same rule. There are now $s + 1$ independent marks.
- *Loss.* A part is removed without looking at its mark. The marks of the others are still independent, with the same $f$.
- *Dealing.* Each part is sent to one daughter or the other without looking at its mark. Given the number she receives, a daughter’s parts have independent marks.

The assumption about building came in when cells of one size were treated as one group. If building depends on composition, cells with a favourable composition leave the size $s$ sooner and leave more descendants, so the cells found at size $s$ are no longer a fair sample.

To see why (2.13) stands, note first that the mean share is unaffected. The averages of equation (1.9) over the population give

$$
(\lambda+ d)\langle M\rangle= f\thinspace\langle J\rangle, \qquad(\lambda+ d)\langle s\rangle= \langle J\rangle
$$

so $\langle M - fs\rangle= 0$ exactly. Now write $J = s j(y)$ and expand $j$ about $f$. The linear term is $j'(f)\langle M - fs\rangle$, which vanishes. The quadratic term is $\tfrac12j''(f)\langle(M - fs)^{2}/s\rangle$, and with (2.12) it gives (2.13). The bias alters the variance (2.12) only by a fraction that vanishes as $s$ grows, because rates of building differ between cells of one size by a fraction of order $1/\sqrt{s}$. It therefore changes (2.13) only beyond the order given.

**2.5 Pairs.** A division that succeeds gives two cells with the chromosome. One that fails gives one cell with it and one without, which is lost. The mean number of cells that go on is $2(1 - q) + q$, so

$$
\lambda T = \ln(2-q)
$$

Here a daughter that receives both copies is taken to grow like the others and to have one pair at its next division. For $q = \tfrac12$ this is $\ln\thinspace1.5$, the same as (2.14) with $N = 2$. A pair dealt at random goes to one side half the time, so random dealing is pulling that fails half the time. For small $q$ the growth lost per generation is $q/2$. The gain from a mechanism lies in making $q$ small, and a pair with a small $q$ does as well as many copies dealt at random.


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

![Figure 3.1](figures/growth-symmetry.png)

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


# 4. Flows

A growing cell is never at rest, and nothing in it is held constant except ratios. Yet its flows are as strictly constrained as those of any steady state, once one rule is added: **growth is a sink.** This chapter derives the balances that rule imposes on matter, charge and acidity. It then asks what a flow needs in order to persist, and finds that a cell which can rest needs more from the world than a cell which only grows.

## 4.1 Growth is a sink

Let $X$ be the amount of any conserved quantity in a population of cells: atoms of one element, electric charge, mass. It can change only by crossing the boundary, so $dX/dt$ equals the net inflow $I$. In steady growth every amount rises as $e^{\lambda t}$, and therefore

$$
I_X = \lambda\thinspace X \qquad\qquad\text{(4.1)}
$$

This holds whatever happens inside, and needs no knowledge of it. **A growing thing is made of its net inflows, in proportion.** The ratio of nitrogen to carbon in a cell is the ratio of their net flows across its surface.

The rule survives chance. Division shares out contents without changing their sum, so for a population with mean inflow $\langle I\rangle$ and mean content $\langle X\rangle$ per cell, dying at a rate $\delta$ that may depend on the state of the cell,

$$
\langle I_X\rangle= \lambda\thinspace\langle X\rangle+ \langle\delta\thinspace X\rangle\qquad\qquad\text{(4.2)}
$$

A conserved quantity that cannot enter cannot be present. An ordinary steady state may keep a fixed stock of something for ever. A growing one dilutes it to nothing, whether it is an element or a catalyst that the cell does not make.

Matter that enters and never leaves has a simple history. The share of it that has been inside for a time between $a$ and $a + da$ is $\lambda e^{-\lambda a}\thinspace da$, with mean age $1/\lambda$. Half of it entered during the last doubling. The cell keeps its form while its matter is always young.

For a substance that is made and used inside, the reactions join the balance. Let $z$ be the list of amounts, and let step $r$ run at rate $f_{r}$ and change them by the column $S_{r}$, crossings of the boundary included. Then

$$
\lambda\thinspace z = \sum_r S_r\thinspace f_r \qquad\qquad\text{(4.3)}
$$

This is Kirchhoff’s law of currents with one extra branch at every node, a branch to ground that carries $\lambda z$.

## 4.2 The expanding medium

Seen from within, growth is an expansion. Matter that grows alike everywhere moves with a velocity $u$ whose divergence is $\lambda$. A substance of concentration $c$ and diffusion constant $D_{c}$, made at the net rate $h$ per volume, obeys

$$
\frac{\partial c}{\partial t} + u\cdot\nabla c = D_c\nabla^2 c + h - \lambda c, \qquad\nabla\cdot u = \lambda\qquad\qquad\text{(4.4)}
$$

The term $-\lambda c$ is the dilution of matter in an expanding universe, where $\lambda= 3H$ and $H$ is the Hubble rate. To hold its density constant while expanding, matter must appear everywhere at the rate $\lambda c$. The steady-state cosmology asked for creation to supply this. In a cell it is supplied through the boundary.

An expanding medium limits how far anything can travel. Two points fixed in the medium separate as $e^{Ht}$, and a molecule that diffuses between them is slowed, relative to the medium, by the stretching of the ground it has yet to cross. Its mean square displacement, referred back to the medium at the start, is

$$
\int_0^\infty2dD_c\thinspace e^{-2Ht}\thinspace dt = \frac{dD_c}{H} \qquad\qquad\text{(4.5)}
$$

in $d$ dimensions. It is finite. For a rod that grows along its axis, $d = 1$ and $H = \lambda$, and the typical distance reached in unlimited time is $\sqrt{D_{c}/\lambda}$. **Growing matter has a horizon, and what lies well beyond it is never mixed in.** For a protein in a bacterium the horizon is more than a hundred micrometres and the cell is well inside it. For the largest aggregates of damaged protein it is shorter than the cell. Such aggregates are indeed found to stay at the old end of the cell, although obstruction by the chromosome also helps to keep them there.

## 4.3 Source and sink

A flow that is to persist must come from somewhere and go somewhere. Let the bath hold $N$ forms of matter that the cell exchanges, at chemical potentials $\mu_{\alpha}$. A form is a species in a place, so one substance on two sides of a wall counts as two. Let there be $C$ conserved quantities, independent of one another among these forms, and let $E$ be the table of how much of each quantity a form carries. Equation (4.1) becomes

$$
\sum_\alpha E_{e\alpha}\thinspace I_\alpha= \lambda\thinspace Z_e, \qquad e = 1,\dots,C \qquad\qquad\text{(4.6)}
$$

where $Z$ is the content of conserved quantities. At a given growth rate, $N - C$ of the flows remain free. Call these the through-flows: matter that enters in one form and leaves in another.

Suppose now that $N = C$, so that each conserved quantity is offered in a single form. If $\lambda= 0$, equation (4.6) has only the solution $I = 0$. The dissipation at rest is $\Sigma\mu_{\alpha}I_{\alpha}$, which then vanishes, and a state that dissipates nothing is an equilibrium. If $\lambda> 0$, the flows are fixed and different from zero. Hence:

**A state at rest is out of equilibrium only if something enters in one form and leaves in another. A growing state needs no outlet, because it is its own sink.**

A crystal is of the second kind. It needs a supply and no waste, and when it stops growing it is at equilibrium. A cell has parts that decay and must be rebuilt, so it dissipates even at rest. It therefore must excrete. **Waste is the price of standing still, not of growth.**

![Figure 4.1](figures/source-and-sink.png)

**Figure 4.1.** Dissipation of two model cells as the supply of building material is lowered until growth stops. The lower cell takes in one form of matter and gives nothing back. The upper one also turns a food into a waste. Rates and units are invented.

Two reservoirs at the same potential are of no use, so what drives a cell is never a substance. It is a difference between two forms in which the same conserved things can come. The forms may differ in chemistry, as sugar with oxygen differs from carbon dioxide with water. They may differ only in place, as ions on the two sides of a wall. A boundary thus turns one substance into two forms, and lets source and sink stand apart in space. That is the subject of Chapter 6.

## 4.4 What the network dissipates

The free energy of steady growth obeys $\lambda G = \Sigma\mu_{\alpha}I_{\alpha} - D$, where $G$ is the free energy of the contents and $D$ the dissipation, in units of $kT$ per unit time. Choose $C$ of the forms, enough to build everything, and call them the basis $b$. Solve (4.6) for their flows and insert the result:

$$
D = \lambda\thinspace A_{\mathrm{grow}} + \sum_{k=1}^{N-C} I_k\thinspace A_k \qquad\qquad\text{(4.7)}
$$

$$
A_{\mathrm{grow}} = \sum_b \mu_b\thinspace(E_b^{-1}Z)_ b - G, \qquad A_k = \mu_k - \sum_b \mu_b\thinspace(E_b^{-1}E_k)_ b
$$

Here $A_{\mathrm{grow}}$ is the fall in free energy when the contents are assembled from the basis forms. Each $A_{k}$ is the fall when form $k$ is turned into basis forms by the bath’s own reaction, with no cell present. **All the dissipation of a growing cell, whatever its inner complexity, is read from the growth rate and $N - C$ flows.** Growth adds exactly one term to the theory of the resting state: the cell itself, counted as a product.

A bacterium that lives on glucose exchanges glucose, oxygen, carbon dioxide, water, ammonium and protons. That makes six forms. Carbon, hydrogen, oxygen, nitrogen and charge are five conserved quantities. Phosphorus and the other elements each add one form and one law. One through-flow is left, the burning of glucose. Two numbers, the growth rate and the rate of burning, then fix every other flow. When the cell also excretes acetate there are seven forms, and three numbers.

At fixed composition the burning is nearly linear in growth, with a part that remains at rest. For *E. coli* the measured glucose uptake is

$$
I_{\mathrm{glc}} = \frac{\lambda}{Y} + m, \qquad Y \approx76\ \mathrm{g/mol}, \qquad m \approx0.37\ \mathrm{mmol\ g^{-1}\thinspace h^{-1}} \qquad\qquad\text{(4.8)}
$$

The intercept $m$ is the through-flow of Section 4.3. At rest it dissipates about 0.3 W per gram of dry matter, or $2 \times10^{7}\thinspace kT$ per second in one cell. Upkeep and growth use equal amounts of glucose when a doubling takes about a day.

## 4.5 Charge

Charge is conserved, so it obeys (4.1) like everything else. What sets it apart is how little of it a cell can hold. Let $q_{i}$ be the charge of an ion and $I_{i}$ its net inflow. Then

$$
\sum_i q_i\thinspace I_i = \lambda\thinspace Q \qquad\qquad\text{(4.9)}
$$

where $Q$ is the net charge of the cell. It sits on the membrane and is limited by the capacitance. For a cell of 1 µm³ at 100 mV, $Q$ is about $3 \times10^{4}$ elementary charges, against $10^{8}$ potassium ions. The right side of (4.9) may be set to zero with an error of a few parts in ten thousand:

$$
\sum_i q_i\thinspace I_i = 0 \qquad\qquad\text{(4.10)}
$$

**No ion flows alone.** Every pump and every channel works under one common constraint, however far apart they lie and however little they have to do with each other chemically. The membrane potential enforces it. If inward positive flow exceeds outward by a small amount, the potential rises until they agree. For the flows of a growing bacterium this takes milliseconds. On all longer times the potential plays the part of a Lagrange multiplier: it takes the value that makes (4.10) true.

The constraint reaches the world outside. A cell that builds itself from ions must give back their net charge, and the only ion that water supplies without limit is the proton. Counting $\mathrm{H^{+}}$ entering less $\mathrm{OH^{-}}$ entering,

$$
I_{\mathrm{H}} = -\sum_{i\neq\mathrm{H}} q_i\thinspace I_i \qquad\qquad\text{(4.11)}
$$

For every other ion that enters and stays, $I_{i}$ is $\lambda$ times the amount held. Nitrogen is by far the most abundant element that enters as an ion. A cell fed on ammonium must therefore release close to one proton for each nitrogen atom it keeps, and a cell fed on nitrate must take up about one. **The first turns its medium acid and the second alkaline, whatever kind of cell it is and whatever the pathway.** This is the observed rule, in the sea as in a flask.

## 4.6 pH

Acidity is often pictured as a stock of protons. A cell of 1 µm³ at pH 7.6 holds about 15 free protons, while some $10^{7}$ pass through it every second. A stock that is replaced every two microseconds is no stock. The pH is a potential, like a voltage, and what matters is the capacity behind it.

Let an unbalanced proton flow $J$ enter. It is taken up by the groups that bind protons, with buffer capacity $\beta$ per volume $V$, and its charge goes to the membrane of area $A$, capacitance $C_{m}$ per area and voltage $\Delta\varphi$:

$$
\beta V\thinspace\frac{d\thinspace\mathrm{pH}}{dt} = -J, \qquad C_m A\thinspace\frac{d\thinspace\Delta\varphi}{dt} = e\thinspace J \qquad\qquad\text{(4.12)}
$$

The two capacities are very unequal. One pH unit takes about $3 \times10^{7}$ protons in this cell, and 100 mV takes $3 \times10^{4}$. Protons pumped out alone would raise the voltage by 100 mV before they had changed the pH by 0.001. Therefore **a cell cannot change its pH by moving protons. It must move another ion as well.** Bacteria that have been stripped of potassium can raise their inner pH only a little until potassium is allowed to enter.

Read the other way, the pH inside is fixed by the charges that are not protons. Give the interior its potassium, its phosphate and its proteins, demand neutrality, and one pH satisfies the demand. In steady growth each of these amounts is an inflow divided by $\lambda$. The pH is then a ratio of flows, as every other property of the composition is.

The capacities sort the flows by time. For a proton flow of $10^{7}$ per second:

**Table 4.1.** How long the flows take to change what they flow into.

| Quantity | Capacity behind it | Time to change |
| --- | --- | --- |
| Membrane potential | $3 \times10^{4}$ charges for 100 mV | 3 milliseconds |
| pH | $3 \times10^{7}$ protons for one unit | 3 seconds |
| Contents | the whole cell | 1 hour, by growth |

Each is about a thousand times slower than the one before. On each scale the faster quantities have settled and the slower ones stand still. This is what justifies treating them one at a time.

## 4.7 Distance

So far the cell has been a point. It may be treated so when its flows are not limited by distance, which is a different condition inside and outside.

**Inside.** Let a substance enter at the surface of a sphere of radius $R$, and be used and diluted at the uniform rate $c/\tau$, where $\tau$ is its mean time of stay. By (4.3), $1/\tau$ is never less than $\lambda$. Diffusion supports this flow with a difference between surface and centre of

$$
\frac{\Delta c}{c} = \frac{R^2}{6D_c\tau} \qquad\qquad\text{(4.13)}
$$

**The interior is well mixed when a substance diffuses across it many times during its stay.** The size of the cell alone decides nothing. A large cell may be uniform for its proteins, which stay for a generation, and uneven for ATP, which stays for less than a second. For *E. coli* the difference is about $10^{-3}$ for ATP and $10^{-6}$ for a protein. The equations of Chapter 2 without space are then safe.

**Outside.** The bath can bring matter to a sphere no faster than $4\pi D_{c}\thinspace R c_{\infty}$. The cell needs $\lambda cV$, where $c$ is the amount that must enter per volume made. So

$$
\frac{c}{c_\infty} \ \le\  \frac{3D_c}{\lambda R^2} \qquad\qquad\text{(4.14)}
$$

This is the greatest enrichment a growing sphere can achieve over its bath, and no property of its surface can improve on it. Growth is a volume and supply is a radius, so a cell has to be small, or slow, or live in a rich medium. A cell that doubles in an hour and has to collect some 4 moles of glucose per litre of itself could be no larger than about 5 µm in radius in a bath of 10 µM. Bacteria that live on micromolar food are smaller than this, and must be.

## 4.8 The chapter’s answers

**Table 4.2.** The questions, put to the flows.

| Question | Answer from the flows |
| --- | --- |
| What grows? | Every conserved quantity, at the rate $\lambda$, by its net inflow |
| What dissipates? | Growth, and $N - C$ through-flows, equation (4.7) |
| What decays? | The parts, which is why the flow through a cell at rest cannot be zero |
| What crosses the boundary? | At least one form for each conserved quantity, and one more if the cell is to rest |
| What could kill it? | Loss of the sink, which starves a cell as surely as loss of the source. Loss of any one conserved inflow. Growth beyond (4.14) |
| What is inherited? | Contents, in proportion. A flow is not inherited; it has to be kept up |

The balances of this chapter are exact, and for that reason they explain less than they seem to. Equation (4.1) says that potassium flows in at $\lambda$ times the potassium held. It doesn’t say whether the flow sets the growth or the growth sets the flow. **An identity is not a cause.** To ask which step sets the pace, one must change a step and see what follows, in a network where all the balances continue to hold. That is the control of growth, and it is the subject of Chapter 5.

## Problems

**4.1 Young matter.** Derive the distribution of ages in Section 4.1. A quantity also leaks out, each unit with probability $k$ per unit time. Show that its mean age is $1/(\lambda+ k)$, and that its inflow measured by a label exceeds its net inflow by the factor $1 + k/\lambda$.

**4.2 One food.** A bath offers carbon and nitrogen only as glycine, which has two carbon atoms and one nitrogen, and the cell gives nothing back. Which compositions can grow? Show that a cell with any other composition must excrete, even if it never rests.

**4.3 Mixed nitrogen.** Neglect every ion but ammonium, nitrate and the proton. What fraction of the nitrogen should be given as ammonium for a culture to keep its pH? In which direction does the uptake of phosphate shift the answer?

**4.4 Protons alone.** Show that protons moved without any other ion change the pH of a sphere by at most $3C_{m}\Delta\varphi/(\beta FR)$, where $F$ is the charge of a mole of protons. With $\beta= 50$ mM per unit and $\Delta\varphi= 100$ mV, find the radius at which this reaches one unit, and comment.

**4.5 Losing the sink.** In (4.7), let the bath fill with waste until $A_{k} = 0$ for every through-flow. Show that growth is still possible, but rest away from equilibrium is not.

## Notes

The chapter assumes a held, dilute bath at one temperature, steps that all have a reverse, and uniform growth in Section 4.2. Equation (4.13) assumes uniform use, and (4.14) a sphere in still fluid. Light can be added to Section 4.3 as a form that carries no conserved quantity.

- Equation (4.1) is the ordinary balance of steady growth. In unpublished simulations of growing vesicles it holds to about one part in ten million, and the warning that it is an identity and not a cause comes from there.
- The count $N - C$ for steady states is that of [Polettini and Esposito](https://arxiv.org/pdf/1404.1181), and equation (4.7) extends their division of the dissipation. The thermodynamics of growing networks is treated in [this paper](https://arxiv.org/pdf/2310.08336). The statement that growth needs no outlet while rest does was not found there or in a short search. No claim of priority is made.
- Diffusion in expanding media is treated by [Yuste, Abad and Escudero](https://arxiv.org/pdf/1604.03599), who mention growing tissue. The diffusion constants of aggregates, from $8 \times10^{-4}$ µm²/s for the smallest to $1 \times10^{-4}$ for the largest, and the role of the chromosome are from [Coquel and co-workers](https://pmc.ncbi.nlm.nih.gov/articles/PMC3636022). At one doubling an hour the horizon is then 2 µm for the smallest and 0.7 µm for the largest.
- The two constants in (4.8) are from [glucose-limited cultures of *E. coli*](https://pmc.ncbi.nlm.nih.gov/articles/PMC1392909). The heat at rest assumes that all the maintenance glucose is burned, at 2870 kJ/mol.
- The rule of one mole of alkalinity per mole of nitrogen, with the argument from neutrality, is in [Wolf-Gladrow and co-workers](https://www.soest.hawaii.edu/oceanography/faculty/zeebe_files/Publications/WolfGladrowMarChem07.pdf). They find that phosphate uptake raises alkalinity by one mole per mole.
- The effect of potassium on the inner pH is reported [here](https://pmc.ncbi.nlm.nih.gov/articles/PMC1152566), and its electrical origin by [Bakker and Mangerich](https://pmc.ncbi.nlm.nih.gov/articles/PMC216117).
- Buffer capacities in *E. coli* reach [470 nmol per mg of protein per pH unit](https://bionumbers.hms.harvard.edu/bionumber.aspx?id=107129), or about 90 mM. The text uses 50 mM. The proton flow assumes $10^{10}$ ATP per one-hour generation and three protons for each. The diffusion constants of glucose (600 µm²/s), ATP (200) and proteins (4.5), the capacitance of 1 µF/cm² and 200 mM potassium are typical values, used for estimates only.
- Equations (4.6) and (4.7) and the claims of Section 4.3 were tested on the two reversible model cells of Figure 4.1, (4.2) on small cells with chance, division and death, and (4.5) by simulation of diffusing particles.

## Solutions

**4.1 Young matter.** In steady growth the inflow a time a ago was smaller than today’s by the factor $e^{-\lambda a}$. If nothing leaves, what entered between $a$ and $a + da$ ago is $Ie^{-\lambda a}\thinspace da$, and the whole content is $I/\lambda$. The share is the ratio, $\lambda e^{-\lambda a}\thinspace da$. Its mean is $1/\lambda$, and the part with $a < \ln\thinspace2/\lambda$ is one half.

If each unit leaks out with probability $k$ per unit time, only a fraction $e^{-ka}$ of what entered at age $a$ is still inside. The distribution becomes

$$
(\lambda+k)\thinspace e^{-(\lambda+k)a}\thinspace da
$$

with mean $1/(\lambda+ k)$. A label measures everything that enters, which must make up for both growth and leak, $(\lambda+ k)X$. The net inflow is $\lambda X$ by (4.1). The ratio is $1 + k/\lambda$. A label therefore says how fast matter is exchanged, and only the net flow says how fast the cell grows.

**4.2 One food.** Let $I$ be the inflow of glycine, and $C$ and $N$ the carbon and nitrogen in the cell. The balances (4.6) are $2I = \lambda C$ and $I = \lambda N$. With $\lambda> 0$ they require $C/N = 2$, and no other composition can grow.

For another composition one equation must have a further term, a form of matter that leaves. If $C/N$ is greater than 2, the glycine needed for carbon brings too much nitrogen, and nitrogen must leave at the rate

$$
I_{\text{out}} = \lambda\Big(\frac{C}{2} - N\Big)
$$

for example as ammonium. If $C/N$ is less than 2, carbon must leave at the rate $\lambda(2N - C)$, for example as carbon dioxide. A cell with four carbon atoms to each nitrogen gives back one nitrogen for each one it keeps. This excretion is not the price of rest that Section 4.3 speaks of. It comes from the mismatch between food and cell, is proportional to $\lambda$, and stops when growth stops.

**4.3 Mixed nitrogen.** Let a fraction $x$ of the nitrogen $N$ enter as ammonium, with charge +1, and the rest as nitrate, with charge $-1$. By (4.11),

$$
I_{\mathrm H} = -\big[x - (1-x)\big]\thinspace\lambda N = (1-2x)\thinspace\lambda N
$$

The culture keeps its pH when this is zero, at $x = \tfrac12$. Phosphate enters as a negative ion and brings a proton with it, so it makes the medium alkaline. If it counts as one negative charge, as the measurements quoted in the notes suggest, and the cell holds $P$ of it, the condition is

$$
x = \frac12 + \frac{P}{2N}
$$

The shift is towards ammonium. For 16 nitrogen atoms to one phosphorus, the usual figure for plankton, $x = 0.53$.

**4.4 Protons alone.** The charge that must cross to change the voltage by $\Delta\varphi$ is $C_{m}\thinspace A \Delta\varphi$, which is $C_{m}\thinspace A \Delta\varphi/F$ moles of protons. Spread over the volume $V$ with buffer capacity $\beta$, they change the pH by

$$
\Delta\mathrm{pH} = \frac{C_m A\thinspace\Delta\varphi}{F\thinspace\beta V} = \frac{3\thinspace C_m\thinspace\Delta\varphi}{\beta F R}
$$

since $A/V = 3/R$. With $C_{m} = 1$ µF/cm² = 0.01 F/m² and $\beta= 50$ mol/m³ per unit, this is one unit when

$$
R = \frac{3 \times0.01 \times0.1}{50 \times96{,}500}\ \mathrm m \approx6\times10^{-10}\ \mathrm m
$$

This is about half a nanometre, less than the thickness of the membrane itself. No closed membrane is small enough for protons alone to set its pH. For a radius of 0.5 µm the change is about 0.001.

**4.5 Losing the sink.** With every $A_{k} = 0$, (4.7) leaves $D = \lambda A_{\mathrm{grow}}$, whatever the through-flows.

If $A_{\mathrm{grow}}$ is positive, growth at $\lambda> 0$ has positive dissipation, and nothing forbids it. The cell grows as a crystal does from a solution that contains too much of it. At $\lambda= 0$, however, $D = 0$. A state that dissipates nothing is an equilibrium, so rest away from equilibrium is impossible.

More can be said if the cell must hold its parts far above their levels at equilibrium. They then fall apart at a definite rate, however slow the growth, and the cycle of falling apart and rebuilding dissipates at some least rate $D_{0} > 0$. So $\lambda A_{\mathrm{grow}}$ must be at least $D_{0}$, and

$$
\lambda\ \ge\  \frac{D_0}{A_{\mathrm{grow}}}
$$

**Without a sink such a cell can’t grow slowly.** It must grow fast enough for its own growth to serve as the sink, or its parts sink towards equilibrium. The lower cell of Figure 4.1 does grow slowly without a sink, but only because its parts are allowed to reach their equilibrium levels as growth stops.


# 5. The control of growth

Which step in a cell sets how fast it grows? Metabolic control theory answers for a pathway at rest and for small changes: every step has a share of the control, and the shares add up to one. This chapter derives the same rule for a growing cell, where it follows from the choice of the unit of time. **The control of a step is the number of times it occurs in the ancestry of living cells, less the number of times it would occur there by chance.** That statement leads to laws for changes of any size.

## 5.1 The sum rule is a change of clock

Cells in a held, dilute bath act independently, so the mean number $n_{i}$ of cells in internal state $i$ obeys a linear equation, and in steady growth

$$
L\thinspace n = \lambda\thinspace n, \qquad v\thinspace L = \lambda\thinspace v, \qquad v\cdot n = 1 \qquad\qquad\text{(5.1)}
$$

The left vector $v$ gives the prospects of a cell: the descendants it leaves in the long run, relative to the average cell. Take $n$ to sum to one.

Let the elementary events in and around a cell be of kinds $r$, each with one rate constant $k_{r}$. An event takes away a cell in one state and yields cells in others: one after a reaction, two after a division, none after a death. So

$$
L = \sum_r k_r\thinspace(B_r - D_r) \qquad\qquad\text{(5.2)}
$$

where $B_{r}$ holds the yields and the diagonal matrix $D_{r}$ holds how readily each state undergoes the event. Now make every rate $s$ times faster. Nothing has happened except that the clock runs differently:

$$
\lambda(s\thinspace k) = s\thinspace\lambda(k) \qquad\qquad\text{(5.3)}
$$

Define the control of step $r$ as the change in growth rate per relative change in its rate constant. Because $n$ and $v$ are eigenvectors, their own changes cancel to first order, and

$$
c_r \equiv\frac{\partial\lambda}{\partial\thinspace\ln\thinspace k_r} = k_r\thinspace v\thinspace(B_r - D_r)\thinspace n \qquad\qquad\text{(5.4)}
$$

Differentiating (5.3) with respect to $s$ gives

$$
\sum_r c_r = \lambda\qquad\qquad\text{(5.5)}
$$

The shares $C_{r} = c_{r}/\lambda$ add up to one. The sum runs over everything that has a rate, decay and death included. Losses have negative shares, so the shares of the productive steps add up to more than one. No assumption was made about noise, about the kinetics inside the cell, or about which part does what.

At $\lambda= 0$ the controls add up to zero. **A cell that stands still is controlled as much by its losses as by its making.** The shares themselves diverge there, since a cell close to rest responds to a small change by a large factor. The controls $c_{r}$ stay finite and are the better quantities.

## 5.2 Control is surplus in the ancestry

Pick a living cell and trace its line of descent far back. An ancestor is found in state $i$ with probability $a_{i} = v_{i}n_{i}$. Two rates can be read off along the line. $J_{r}$ is how often events of kind $r$ occur in it. $k_{r}T_{r}$ is how often they would occur by chance, given only the states the ancestors pass through:

$$
J_r = k_r\thinspace v\thinspace B_r\thinspace n, \qquad T_r = v\thinspace D_r\thinspace n, \qquad c_r = J_r - k_r T_r \qquad\qquad\text{(5.6)}
$$

The two differ because the ancestors of living cells are not typical cells. They are the ones whose lines survived. A step that matters to survival is overrepresented in their past, and the excess is its control.

Death is the clearest case. No ancestor of a living cell ever died, so $J = 0$, and the control of death is minus the rate at which ancestors were exposed to it.

## 5.3 The classical theorems as limits

Let the cell be large, so that chance can be ignored. Its state is a list $z$ of amounts, volume included among the things the amounts determine. Step $r$ runs at the rate $f_{r}(z)$ and changes the contents by the column $S_{r}$. Doubling a cell doubles all its rates, so $f$ is of degree one in $z$. Steady growth and control become

$$
\lambda\thinspace z = \sum_r S_r f_r(z), \qquad c_r = (\nabla V\cdot S_r)\thinspace f_r, \qquad\nabla V\cdot z = 1 \qquad\qquad\text{(5.7)}
$$

Here $V(z)$ is the prospects of a cell with contents $z$, and its gradient $\nabla V$ is the worth of one more molecule of each kind. A step has control in proportion to the worth of what it makes, less the worth of what it uses.

Let $\varepsilon^{r}_ {i} = \partial\thinspace\ln\thinspace f_{r}/\partial\thinspace\ln\thinspace z_{i}$ be the elasticity of step $r$ towards substance $i$. Since $\nabla V$ is a left eigenvector of the linearised motion,

$$
\sum_r C_r\thinspace\varepsilon^r_i = z_i\thinspace\frac{\partial V}{\partial z_i} \qquad\qquad\text{(5.8)}
$$

**The right side is the fraction of the cell’s worth held in substance $i$.** In the classical connectivity theorem it is zero. The difference is dilution: a growing cell must keep filling its pools. These fractions add up to one over all substances, which is the sum rule again, because the elasticities of a rate of degree one add up to one.

For a pool through which the flow passes once, the fraction is of the order of the growth during the time a molecule stays in it, $\lambda\tau$. The classical theorem therefore holds for pools that turn over many times in a generation. It fails for substances that stay in the cell for a generation, such as most proteins.

The classical flux theorems are the limit of slow growth. Hold the enzymes of a pathway fixed, and let each molecule of product add a small amount $\eta$ of new cell. Then

$$
\lambda= \eta\thinspace j + O(\eta^2) \qquad\qquad\text{(5.9)}
$$

where $j$ is the flux. The shares of control of growth become those of the flux, they add up to one, and (5.8) becomes zero for every pool. This holds for a single fluctuating enzyme molecule as well as for a large pathway.

## 5.4 Changes of any size

Equation (5.4) is a derivative. Let the change now be as large as we please, from $L$ to $L'$, and let primes mark the new steady state. Multiply $L'n' = \lambda'n'$ from the left by the old $v$. Without approximation,

$$
\lambda' - \lambda= \frac{v\thinspace(L'-L)\thinspace n'}{v\cdot n'} \qquad\qquad\text{(5.10)}
$$

**The effect of a large change is the change in the rates, valued by the prospects of the old cell, in the population of the new one.** Control theory is the case $n' \approx n$. The contributions of the several steps still add up exactly.

The right side is an average, over states, of the gain $g_{i} = [v(L'-L)]_ {i}/v_{i}$. Whatever the new population is, $\lambda'$ lies between $\lambda+ \min g$ and $\lambda+ \max g$, and both are known before the change.

For a large cell the same law reads

$$
\lambda' - \lambda= \sum_r \big[f'_ r(z') - f_r(z')\big]\  S_r\cdot\nabla\thinspace\ln\thinspace V(z') \qquad\qquad\text{(5.11)}
$$

Here $V$ is needed at the new composition $z'$, away from the old steady state. It can be measured there without making the change: bring an old cell to that composition and count the descendants it leaves. The law is silent if $V(z') = 0$, that is, if the old cell could not live from the new composition.

## 5.5 The least effect of a large change

Equation (5.10) needs the new population. A bound needs only the old ancestry. Let $h_{i} = n'_ {i}/n_{i}$, and let $F$ be the flow $v_{j}L_{ji}n_{i}$ of ancestors from state $i$ to state $j$. The new steady state satisfies

$$
\lambda' = \sum_{i\to j} F_{ji}\thinspace\frac{k'}{k}\thinspace\frac{h_i}{h_j} \ -\  \sum_r k'_ r T_r
$$

with the sum taken over the separate events. An arithmetic mean is never less than a geometric one. In the geometric mean the factors $h$ cancel, because ancestors enter each state as often as they leave it. With $J$ the sum of the $J_{r}$,

$$
\lambda' \ \ge\  J\thinspace\prod_r\Big(\frac{k'_ r}{k_r}\Big)^{J_r/J} \ -\  \sum_r k'_ r\thinspace T_r \qquad\qquad\text{(5.12)}
$$

This holds for any change of any number of rates. It is exact when all rates change together, and when only a uniform death rate changes. For small changes it gives back (5.6).

Figure 5.1 shows it for one step of a small cell with invented rates.

![Figure 5.1](figures/large-change.png)

**Figure 5.1.** The growth rate of a small cell when only its rate of dividing is changed. All three curves touch at the original cell. The control coefficient misses that dividing too readily slows growth. The bound uses only the ancestry of the original cell. This cell has about 29 events per generation.

One may go further. Let $N_{r}$ count the events of kind $r$ along an old line of descent during a time $t$, and let $A_{r}$ be the chance number of them for unit rate constant. Then

$$
\lambda' - \lambda= \lim_{t\to\infty}\frac{1}{t}\thinspace\ln\Big\langle\prod_r \Big(\frac{k'_ r}{k_r}\Big)^{N_r} e^{-(k'_ r-k_r)A_r} \Big\rangle\qquad\qquad\text{(5.13)}
$$

The average is over the ancestry of the unchanged cell. **The response to every large change is already written in the histories of the cell before the change.** This is the counterpart of finding a free energy difference by averaging over one of the two states, and it has the same weakness: for a large change the average is ruled by rare histories.

## 5.6 Where locality returns

Three things may be meant by calling control theory local.

**Table 5.1.** Three meanings of locality.

| Meaning | What becomes of it |
| --- | --- |
| Changes are small | Not needed. (5.10) to (5.13) hold for any size |
| A part acts only on its own step, in proportion to its amount | Not needed. (5.10) holds for any $L'$, and (5.12) with the ratio $L'_ {ji}/L_{ji}$ for each event |
| Contents are well mixed | Not needed in (5.1) to (5.6), if positions are counted in the state |

What can’t be escaped is information. A derivative needs the old steady state alone. A large change also needs the new steady state, as in (5.10), or the rare histories of the old one, as in (5.13). The bound (5.12) needs neither, and is correspondingly weak.

Its weakness can be stated. If step $r$ occurs $N$ times in the ancestry per generation and its rate changes by the small fraction $\delta$, the bound falls below the estimate from (5.4) by up to about $J_{r}\delta^{2}/2$. That is small compared with $\lambda$ only if

$$
\delta\ \ll\  \sqrt{\frac{2\thinspace\ln\thinspace2}{N}} \qquad\qquad\text{(5.14)}
$$

So the bound is informative for rare events, such as dividing, starting a round of copying or switching state. It is empty for a reaction that runs billions of times per generation. Such reactions must first be averaged out, which leaves an $L$ among slow states whose rates may depend on $k$ in any way. The bound then applies to those rates.

The assumption that remains throughout is that the bath is held and the cells do not affect one another. When they do, $L$ depends on $n$, and a change in one cell’s rates alters the bath of the others.

## 5.7 Magnitudes

**Table 5.2.** Magnitudes for the control of growth.

| Quantity, *E. coli* | Size |
| --- | --- |
| ATP used to make a cell | about $10^{10}$ |
| Change in ATP turnover for which (5.12) is useful | below about $10^{-5}$ |
| Time for the ATP pool to turn over | about 0.3 s |
| Departure from classical connectivity for ATP, $\lambda\tau$, at one division per hour | about $6 \times10^{-5}$ |

For energy carriers the classical theorem is excellent. For the proteins taken together its corrections are of order one.

## Problems

**5.1 Two parts that make each other.** Part 1 makes part 2 at rate $a$, and part 2 makes part 1 at rate $b$, without loss. Count each event as adding the new part and taking nothing away. Show that $\lambda= \sqrt{ab}$, that each step has half the control, and that (5.12) is an equality for every change.

**5.2 A step to remove.** Show from (5.12) that abolishing a step that never occurs in the ancestry can’t slow growth. Why does the bound say nothing useful about abolishing one that does occur?

**5.3 Le Chatelier.** Write (5.12) in its simpler form $\lambda' - \lambda\ge\Sigma[J_{r}\thinspace\ln(k'_ {r}/k_{r}) - (k'_ {r} - k_{r})T_{r}]$, and again with the two cells exchanged. Add them. What does the result say about how $J$ and $T$ must respond when one rate is raised?

**5.4 Resting cells.** A cell at $\lambda= 0$ has one productive step and one loss. Show that a 1% gain in the first is cancelled by a 1% rise in the second, whatever the cell’s inner workings.

## Notes

The chapter assumes a held, dilute bath, independent cells, and a single state of steady growth.

- The summation and connectivity theorems are due to Kacser and Burns and to Heinrich and Rapoport. [Liu](https://ar5iv.labs.arxiv.org/html/2501.12519) gives short proofs. That the sum rule expresses a change of time scale is well known.
- The spatial theory of [Peletier, Westerhoff and Kholodenko](https://arxiv.org/html/math/0211111) obtains new sum rules by scaling diffusion and size, for small changes and without growth.
- [Small and Kacser](https://scilit.com/publications/85e16420ae1f2a49b8483eab09889b57) treated large changes for pathways with linear kinetics. [Bagheri-Chaichian and co-workers](https://arxiv.org/pdf/physics/0202026) stress that the sum rule fails for finite changes of single enzymes.
- For steady states without growth, [Bao and Liang](https://arxiv.org/html/2412.19602v5) have exact identities and bounds for perturbations of any strength.
- [Sughiyama and co-workers](https://arxiv.org/pdf/1806.00213) express the small-change response of a growing population through its ancestry, together with the variational principle and the reweighting of histories from which (5.12) and (5.13) follow. Equation (5.4) is standard in the theory of populations.
- [Dourado and Lercher](https://pmc.ncbi.nlm.nih.gov/articles/PMC7060212) include the dilution of metabolites in the economics of balanced growth. They study cells whose composition is optimal, which is not assumed here.
- Equation (5.8) with its right side read as worth, and the bound (5.12) in this form, were not found in a short search. No claim of priority is made.
- The ATP figures are from [BioNumbers](https://bionumbers.hms.harvard.edu/bionumber.aspx?id=100178) and [Deng and co-workers](https://pmc.ncbi.nlm.nih.gov/articles/PMC8130387). Published values for the ATP used to make a cell run from 0.6 to $5.5 \times10^{10}$. The two sizes derived from them are estimates.
- Equations (5.4) to (5.6), (5.10) and (5.12) were tested on a small cell with chance and division, (5.12) with 10,000 random changes of up to tenfold in every rate. Equations (5.7), (5.8) and (5.11) were tested on a large cell with saturating kinetics, (5.9) on a single enzyme, and (5.13) on 200,000 simulated ancestries.

## Solutions

**5.1 Two parts that make each other.** The numbers obey $dn_{1}/dt = bn_{2}$ and $dn_{2}/dt = an_{1}$, so

$$
L = \begin{pmatrix} 0 & b \cr  a & 0 \end{pmatrix}, \qquad\lambda= \sqrt{ab}, \qquad n \propto(\sqrt b, \sqrt a), \qquad v \propto(\sqrt a, \sqrt b)
$$

Since $\ln\thinspace\lambda= \tfrac12\thinspace\ln\thinspace a + \tfrac12\thinspace\ln\thinspace b$, each step has the share $\tfrac12$ of the control.

The part that does the making is not used up, so count each event as adding one new part and taking nothing away. Then $T = 0$ for both steps, and by (5.6) $J_{1} = J_{2} = \lambda/2$, with sum $J = \lambda$. The bound (5.12) reads

$$
\lambda' \ \ge\  \lambda\thinspace\Big(\frac{a'}{a}\Big)^{1/2}\Big(\frac{b'}{b}\Big)^{1/2} = \sqrt{a'b'}
$$

and the right side is the exact $\lambda'$. Along any line of descent the two steps alternate strictly, whatever the rates, so the ancestry of the old system is also that of the new.

One may also count the maker as taken away and returned. This adds the same amount to $J$ and to $kT$ for each step. The controls don’t change, but the bound is then weaker. It is best to count as few events as possible.

**5.2 A step to remove.** Let step $r$ be abolished, $k'_ {r} = 0$, with the other rates unchanged. If $J_{r} = 0$, its factor in the product has the exponent zero and equals one. The product is then one, and

$$
\lambda' \ \ge\  J - \sum_{q\neq r} k_q T_q = \lambda+ k_r T_r \ \ge\  \lambda
$$

using $\lambda= J - \Sigma kT$. Growth can’t slow, and it speeds up by at least the exposure of the ancestors to the step. Death is the obvious example.

If $J_{r} > 0$ the product contains the factor 0 raised to a positive power, and is zero. The bound says only that $\lambda'$ is not less than a certain negative number. The reason is that every long ancestral history of the old cell contains the step. None of them could occur in the new cell, so the old ancestry holds no record of how the new cell would live. It may do well by a route the old one hardly ever used.

**5.3 Le Chatelier.** Since $e^{y} \ge1 + y$, the first term of (5.12) is at least $J + \Sigma J_{r}\thinspace\ln(k'_ {r}/k_{r})$. With $\lambda= J - \Sigma k_{r}T_{r}$ this gives the simpler form. Exchange the two cells, so that $J'$ and $T'$ belong to the ancestry of the changed one:

$$
\lambda- \lambda' \ \ge\  \sum_r \Big[ -J'_ r\thinspace\ln\thinspace\frac{k'_ r}{k_r} + (k'_ r - k_r)\thinspace T'_ r \Big]
$$

The sum of the two inequalities is

$$
\sum_r \Big[ (J'_ r - J_r)\thinspace\ln\thinspace\frac{k'_ r}{k_r} - (k'_ r - k_r)(T'_ r - T_r) \Big] \ \ge\  0
$$

Let a single rate be raised, and let $\bar{k} = (k' - k)/\ln(k'/k)$, a mean that lies between $k$ and $k'$. Then

$$
J' - J \ \ge\  \bar k\thinspace(T' - T)
$$

The number of times the step occurs, less $\bar{k}$ times the exposure to it, can’t fall. If the ancestors of the new cell are more exposed to the step, it must also occur more often in their past. If it occurs less often, they must have been less exposed to it. **When a step is made faster, the surviving lines come to use it more or to avoid it.** For a rate of death, $J = J' = 0$, and the result is that ancestors avoid the states in which death has become more likely.

**5.4 Resting cells.** By (5.5) the two controls add up to $\lambda$, which is zero, so $c_{2} = -c_{1}$. A change of 1% in both rates changes the growth rate by $0.01(c_{1} + c_{2}) = 0$.

The result is in fact exact and holds for any equal change. If these two steps are the only ones with a rate, raising both by the factor $s$ only runs the clock faster. By (5.3) the new growth rate is $s$ times zero. Nothing was assumed about the inside of the cell.


# 6. The membrane

A reaction has a rate and a free energy, but no direction in space. In a stirred bath, food may be far from equilibrium with its waste and still nothing will flow from one place to another. **A membrane makes two places out of one, so that a source and a sink can be kept apart.** This chapter asks what follows from that alone: what a boundary can do unaided, what it needs in order to do more, and what growth adds.

The membrane is described by its permeabilities $P$, one for each substance, and by the surface of the cell per unit volume, $s$. For a sphere of radius $R$, $s = 3/R$. What fixes $s$ is an open question (Chapter 13). Free energies are in units of $kT$, and solutions are dilute.

## 6.1 A boundary at rest

Let the bath be held, let nothing react, and wait. Every substance that can cross moves until its free energy per particle is the same on both sides:

$$
\ln\thinspace c^{\rm in}_ i + q_i\psi= \ln\thinspace c^{\rm out}_ i, \qquad\psi= \frac{e(\varphi_{\rm in}-\varphi_{\rm out})}{kT} \qquad\qquad\text{(6.1)}
$$

Here $q_{i}$ is the charge of substance $i$. The permeabilities have dropped out. They decide how long the wait is, and not where it ends.

The end state need not be uniform. Suppose the inside holds particles that can’t cross, at concentration $X$, each with charge $-q$, in a bath with a salt of single charges at concentration $c_{0}$. Neutrality of the inside then requires

$$
\sinh\thinspace\psi= -\frac{qX}{2c_0} \qquad\qquad\text{(6.2)}
$$

This is Donnan’s equilibrium. There is a voltage, and there are unequal concentrations of every ion. Yet no ion gains anything by crossing, so the voltage can drive nothing. **A voltage is not a battery.** What can do work is the distance from (6.1), and at rest that distance is zero.

Water crosses too. The solutes inside outnumber those outside by

$$
X + 2c_0(\cosh\thinspace\psi- 1) \ >\  0 \qquad\qquad\text{(6.3)}
$$

which is positive for any $X$, charged or not. Water enters, $X$ falls, and the sum stays positive however far it falls. **A soft bag of contents in a bath whose solutes all cross has no equilibrium short of bursting.** Something must oppose the water: a stiff wall, a solute outside that can’t enter, or a process that is not at equilibrium.

## 6.2 Two symmetries

When can a membrane move a substance from one side to the other, with the substance equally concentrated on both? Two symmetries forbid it.

*Reversal.* If nothing supplies free energy, every step is balanced by its reverse. Equal concentrations are then an equilibrium, and the flow is zero. The shape of the membrane doesn’t matter. A channel shaped like a funnel passes as much in as out.

*Reflection.* If the membrane and its supply of fuel are the same seen from either side, reflection changes the sign of the flow and changes nothing else. So $J = -J$, and the flow is zero. The size of the drive doesn’t matter. A symmetric membrane can burn fuel for ever and move nothing.

Near equilibrium the second argument is Curie’s principle. Write the flow $J$ and the rate of burning $r$ as linear in the two forces, the free energy $\Delta\mu$ gained by crossing inwards and the free energy $A$ released by the fuel:

$$
J = ℒ_{11}\thinspace\Delta\mu+ ℒ_{12}\thinspace A, \qquad r = ℒ_{12}\thinspace\Delta\mu+ ℒ_{22}\thinspace A \qquad\qquad\text{(6.4)}
$$

Reflection reverses $J$ and $\Delta\mu$ but not $r$ and $A$. Hence $ℒ_{12} = 0$ unless the membrane has two different faces.

**To move something, a membrane must be both driven and lopsided, and either one alone gives nothing.** The lopsidedness may lie in the machinery, all pumps facing one way. It may equally lie in the fuel: a perfectly symmetric carrier moves its cargo if the fuel is on one side only. A closed surface with its reactions inside has this asymmetry for nothing. Pumps, which use it, are the subject of Chapter 10.

## 6.3 Source outside, sink inside

Let food be present in the bath at concentration $c_{0}$, and let the inside turn food into contents. Count the contents in units of food, at concentration $m$. They leak out with permeability $P_{p}$, into a bath that has none, and food enters with permeability $P_{f}$. In steady growth at rate $\lambda$, inflow equals growth times the amount held:

$$
\lambda\thinspace(m + c) = s\thinspace\big[P_f\thinspace(c_0 - c) - P_p\thinspace m\big] \qquad\qquad\text{(6.5)}
$$

The food inside, $c$, lies below $c_{0}$ by as much as the reactions can draw it down. At best $c$ is negligible, and then growth is possible if and only if

$$
\frac{P_f}{P_p} \ >\  \frac{m}{c_0} \qquad\qquad\text{(6.6)}
$$

**A membrane must be at least as selective as the cell is concentrated.** Size does not enter, and neither does the speed of the reactions. A smaller cell gains food faster in proportion to its surface, and loses its contents faster in the same proportion. If the reactions can’t draw food down to nothing, $c_{0}$ in (6.6) is replaced by $c_{0} - c$.

Condition (6.6) says what the boundary is for. The food’s free energy is available everywhere in the bath. Without a membrane it could be spent anywhere, but the result would be nowhere in particular: that is the limit of large $P_{p}$. The membrane lets the source pass and keeps what the sink has made.

When (6.6) is well satisfied, size sets the pace:

$$
\lambda\ <\  \frac{s\thinspace P_f\thinspace c_0}{m}, \qquad\text{or for a sphere}\qquad R \ <\  \frac{3P_f\thinspace c_0}{\lambda\thinspace  m} \qquad\qquad\text{(6.7)}
$$

The permeability to food limits the speed of growth. The ratio of permeabilities decides whether there is any.

## 6.4 Growth is an outflow

Consider a substance that crosses the membrane but is neither made nor used. Its concentration inside obeys

$$
\frac{dc}{dt} = Ps\thinspace(c_0 - c) - \lambda c, \qquad c = \frac{c_0}{1 + \lambda/Ps} \qquad\qquad\text{(6.8)}
$$

A growing cell holds it below its level in the bath. New volume appears and has to be filled, and filling takes time. **Growth acts as a pump that drives everything outwards at the rate $\lambda$, whatever it is.** A growing cell is therefore never at the equilibrium (6.1), even for substances it ignores.

This pump opposes the water. Let the contents be uncharged, and let water cross freely, so that $X + c = c_{0}$. With (6.8),

$$
X = c_0\thinspace\frac{\lambda}{\lambda+ Ps} \qquad\qquad\text{(6.9)}
$$

The concentration of the contents is now definite. No wall and no pump was needed. The cell takes in water until its contents are diluted to the level that its own growth can hold. Fast growth past a tight membrane gives a dense cell, and slow growth past a leaky one gives a dilute one (Figure 6.1, left).

![Figure 6.1](figures/membrane-means.png)

**Figure 6.1.** Left: the contents of a bare growing cell, set by growth against leak. Charged contents bring other ions with them and are more dilute. Right: the mean level inside a resting cell whose bath swings by 90% about its mean. The membrane is symmetric and has no fuel. It acts only when the bath changes faster than the inside can follow.

As $\lambda$ goes to zero, so does $X$, and the volume grows without bound. **A bare cell that stops growing swells until it bursts.** The time it has is set by its spare surface. Let contents and membrane both stop increasing when the volume is $V$, and let the membrane be able to enclose at most $\xi V$. Solute now leaks in and water follows it, so that $V^{2}$ rises linearly, and the limit is reached after

$$
t = \frac{\xi^2 - 1}{2}\left(\frac{1}{\lambda} + \frac{1}{Ps}\right) \qquad\qquad\text{(6.10)}
$$

where $\lambda$ is the rate at which it had been growing. A cell about to divide into two spheres has $\xi= \sqrt{2}$, and $t$ is at least $1/2\lambda$, about 0.7 of a generation. A newborn sphere has $\xi= 1$ and no time at all.

For a bare cell, then, standing still is not a resting state. To stop growing and live, it must have bought one of the three things listed in Section 6.1.

## 6.5 The inside is slow

Equation (6.8) also gives the speed at which the inside follows the bath. A disturbance decays at the rate

$$
k = Ps + \lambda\qquad\qquad\text{(6.11)}
$$

A tight membrane makes this small, but never smaller than $\lambda$. No concentration in a growing cell outlasts a generation unless something restores it.

*Shelter.* Let the bath fluctuate with correlation time $\tau$. The relative variance inside is that outside multiplied by

$$
\frac{k\tau}{1 + k\tau} \qquad\qquad\text{(6.12)}
$$

The inside averages over the changes that are faster than itself. Conditions there are steadier than anywhere in the bath.

*Ratchets.* The average need not be the ordinary one. Take a membrane with no fuel and two identical faces, through which the flow is

$$
J = g(c_0) - g(c) \qquad\qquad\text{(6.13)}
$$

with $g$ any increasing function. For a simple leak $g$ is proportional to $c$. For a carrier that saturates, $g$ bends down. For a substance that crosses in pairs, $g$ is proportional to $c^{2}$ and bends up. In a steady bath all of these end at $c = c_{0}$, as they must.

Now let $c_{0}$ vary quickly compared with the inside, and neglect growth. Then $c$ hardly moves, the flow must vanish on average, and

$$
g(c) = \big\langle g(c_0)\big\rangle\qquad\qquad\text{(6.14)}
$$

**The inside is a mean of the outside, and the membrane decides which mean.** If $g$ bends up, the inside settles above the average of the bath. If $g$ bends down, it settles below. Only a membrane with $g$ proportional to $c$ is indifferent (Figure 6.1, right).

This is a ratchet, and Section 6.2 says where to look for its two ingredients. The drive is the changing bath, which does the work. The asymmetry is not in the membrane, which has none. **It is that the inside changes more slowly than the outside.** A small closed volume beside a large restless one is lopsided enough.

The limits of the ratchet are equally plain. By (6.14) the inside never exceeds the highest level the bath reaches. Once the bath stops changing, the store is lost at the rate $k$. An environment can lend a cell a gradient in this way, but it can’t give it one to keep.

## 6.6 The potential

A membrane with capacitance $C$ per unit area holds the charge $C\Delta\varphi$. Charge moves when ions cross, and so does concentration, but the two settle at very different speeds. Let the ions that cross have total concentration $c$ and permeability $P$. The voltage settles in the time $CkT/(e^{2}Pc)$ and the composition in the time $1/(Ps)$. The ratio is

$$
\frac{\tau_{\rm voltage}}{\tau_{\rm composition}} = \frac{s\thinspace C\thinspace kT}{e^2 c} \qquad\qquad\text{(6.15)}
$$

The permeability has cancelled. **Voltage is fast and composition is slow, however leaky or tight the membrane.** The ratio is, up to a factor of order one, the fraction of the ions that must cross to change the voltage by $kT/e$. For a cell of radius 0.5 µm with 0.2 M of ions it is $8 \times10^{-5}$.

The voltage can therefore be found at each moment by holding the composition fixed and asking that no net current flow. If the field inside the membrane is uniform, the inward flow of an ion is

$$
J_i = P_i\thinspace  q_i\psi\ \frac{c^{\rm out}_ i - c^{\rm in}_ i\thinspace e^{q_i\psi}}{e^{q_i\psi} - 1} \qquad\qquad\text{(6.16)}
$$

For ions of single charge, with no pump that carries current, zero total current gives Goldman’s formula:

$$
\psi= \ln\thinspace\frac{\sum_+ P_i\thinspace c^{\rm out}_ i + \sum_- P_i\thinspace c^{\rm in}_ i}{\sum_+ P_i\thinspace c^{\rm in}_ i + \sum_- P_i\thinspace c^{\rm out}_ i} \qquad\qquad\text{(6.17)}
$$

The most permeant ion has the largest say. A cell that opens a channel to one ion moves its voltage towards that ion’s equilibrium, at almost no cost in ions.

A growing cell needs a net current after all, because it adds membrane that must be charged. In steady growth that current per unit area is

$$
i = \lambda\thinspace  C\thinspace\Delta\varphi\qquad\qquad\text{(6.18)}
$$

It is about one elementary charge per square micrometre per second, and can be neglected in (6.17).

**The voltage is what the flows have in common.** A difference of concentration acts on one substance. A voltage acts at once on everything charged. By (6.16), an inside at $-150$ mV takes in positive ions 5.9 times faster than an uncharged membrane would, and negative ions 59 times slower. One pump that carries charge thus resets the rates of all the other crossings, within the short time of (6.15). In this sense the membrane sets the rates of transport twice: once through its permeabilities, and again through its voltage.

## 6.7 The price of a difference

Let a cell keep an uncharged substance at $c$, above its level $c_{0}$ in the bath. What leaks out and what growth dilutes must both be replaced, and each particle brought in costs at least $\ln(c/c_{0})$. The least power, per unit volume, is

$$
\dot w = \big[\thinspace Ps\thinspace(c - c_0) + \lambda\thinspace c\thinspace\big]\thinspace\ln\thinspace\frac{c}{c_0} \qquad\qquad\text{(6.19)}
$$

The two terms differ in kind. The first is dissipated, and is paid for as long as the difference is kept. The second is stored, and leaves as part of the next cell. Their ratio is $(Ps/\lambda)(1 - c_{0}/c)$. **Leaks are dear to a slow cell and cheap to a fast one.** At rest only the leak remains, and it alone sets the cost of staying as one is.

For a substance kept below the bath level, growth does part of the work. No pump is needed at all to keep it at the level given by (6.8). A machine is needed to go lower, or to hold any difference at rest. Chapter 10 takes up such machines and what it costs to keep them.

## 6.8 What the membrane answers

**Table 6.1.** The questions, put to the membrane.

| Question | Answer in this chapter |
| --- | --- |
| What grows? | Volume and surface together. New volume dilutes everything, (6.8) |
| What dissipates? | The leaks, in proportion to $P$, (6.19) |
| What decays? | Every difference across the membrane, at the rate $Ps + \lambda$, (6.11) |
| What crosses? | Food in, waste out, and water always. The voltage weights every charged crossing, (6.16) |
| What could kill it? | Too little selectivity, (6.6). For a bare cell, ceasing to grow, (6.10) |
| What is inherited? | Half the membrane at each division, with its permeabilities, its voltage and the way its machines face |

## 6.9 Magnitudes

The natural unit of permeability is $\lambda/s$. Substances that cross faster than this are set by the bath, and those that cross more slowly are set by growth. For a sphere of radius 0.5 µm dividing once an hour, $\lambda/s = 3 \times10^{-9}$ cm/s.

**Table 6.2.** Permeability of bare lipid membranes, in absolute units and against the growth rate.

| Substance, bare lipid membrane | $P$ (cm/s) | $Ps/\lambda$ |
| --- | --- | --- |
| Water | $1.6 \times10^{-2}$ | $5 \times10^{6}$ |
| Glycerol | $2 \times10^{-6}$ to $2 \times10^{-5}$ | $7 \times10^{2}$ to $7 \times10^{3}$ |
| Glycine, serine, lysine | about $10^{-11}$ | $3 \times10^{-3}$ |
| Sodium, potassium | $10^{-12}$ to $10^{-13}$ | $3 \times10^{-4}$ or less |

Water is always at equilibrium, and a bare membrane is, on the scale of a generation, nearly closed to ions. The leaks of real cells are mostly through their own proteins.

Suppose the contents are 200 times as concentrated as the food. By (6.7), food must cross at $6 \times10^{-7}$ cm/s or faster to support a division each hour. Glycerol does so unaided. Amino acids fall short by a factor of about $10^{5}$, and a cell that lives on them at this speed must provide the crossing itself.

A voltage of 100 mV takes about 6,000 charges per square micrometre. That is 20,000 for the whole sphere, which holds $6 \times10^{7}$ ions at 0.2 M.

## Problems

**6.1 Waste.** Each unit of food used yields one unit of waste, which leaves with permeability $P_{w}$ into a bath that has none. Find the level of waste inside a growing cell. Show that if the reaction stops when waste reaches the level $c_{w}$, there is a largest rate of burning per unit volume, and that a smaller cell can burn faster.

**6.2 A brake outside.** Add to the bath of equation (6.9) a solute at concentration $b$ that can’t cross. Show that $X$ now tends to $b$ as growth stops, and that the cell survives if its membrane has room for the last swelling. Why can the same solute kill a cell with too few contents?

**6.3 Tide.** The bath alternates quickly between $c_{h}$ for a fraction $f$ of the time and zero for the rest. The substance crosses $n$ at a time, so that $g$ is proportional to $c^{n}$. Show that the inside settles at $c_{h}f^{1/n}$. By what factor does it exceed the mean of the bath, and what is the free energy stored per particle relative to that mean?

**6.4 Many small pumps.** Pumps are inserted facing in or out at random, $N$ in all. How does the net flow of a typical cell grow with $N$? What does this say about the need to control the direction of insertion?

**6.5 Curvature.** The two faces of a membrane of thickness $d$, wrapped on a sphere of radius $R$, are not quite alike. Estimate the size of $ℒ_{12}$ in (6.4) relative to $ℒ_{11}$ and $ℒ_{22}$ for a fuelled but otherwise symmetric membrane. For which cells might it matter?

## Notes

The bath is held and dilute, the inside is stirred, $s$ is constant, and water crosses freely. The membrane bears no tension until it is full. Diffusion up to the membrane, and the balance of charge and acid inside, belong to Chapter 4. The effect of single charges on the voltage of very small cells is treated in Chapter 3.

- Equation (6.1), Donnan’s equilibrium and Goldman’s formula are standard. The uniform field in (6.16) is an assumption. The ratio of inward to outward flow, and the zero of the flow, do not depend on it.
- That a reaction can drive a flow only through an asymmetric structure was shown with a synthetic membrane by [Blumenthal, Caplan and Kedem](https://pmc.ncbi.nlm.nih.gov/articles/PMC1368190).
- That a cell without pumps swells without limit is the starting point of the pump and leak theory of Tosteson and Hoffman, reviewed by [Kay and Blaustein](https://pmc.ncbi.nlm.nih.gov/articles/PMC6445581). Theories of cell size usually take growth to be slow compared with the crossing of ions, as do [Rollin and co-workers](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10266764/). Equations (6.9) and (6.10) keep the term they leave out.
- [Adar](https://arxiv.org/html/2411.01536v2) treats the several time scales of ions and volume in cells with pumps.
- Transport driven by a fluctuating voltage has been seen in the [sodium pump of red cells](https://pmc.ncbi.nlm.nih.gov/articles/PMC1184448). There the machine has two different faces. In Section 6.5 it need not.
- Permeabilities are from [Frallicciardi and co-workers](https://pmc.ncbi.nlm.nih.gov/articles/PMC8956743) for water and glycerol (their table and their figure differ tenfold for glycerol, hence the range), and from [Chakrabarti and Deamer](https://data.zhenzhi.com/details/1/999320097) for amino acids and ions. The ratio of 200 is an assumed round number.
- Conditions (6.6), (6.9), (6.10) and (6.14) were not found in this form in a short search. No claim of priority is made.
- The two symmetries were tested on 2,000 random six-state carriers, (6.6) on 3,000 random cells, and (6.9), (6.10), (6.12), (6.14) and (6.15) by direct integration. Figure 6.1 is computed. The curves for charged contents assume a salt whose two ions cross equally fast.

## Solutions

**6.1 Waste.** Let food be burned at the rate $r$ per unit volume. The waste is made at the same rate, leaves through the membrane, and is diluted by growth. In steady growth its level $c$ satisfies $r = P_{w}\thinspace s c + \lambda c$, so

$$
c = \frac{r}{\lambda+ P_w s}
$$

The reaction stops at $c = c_{w}$, and therefore

$$
r \ <\  c_w\thinspace(\lambda+ P_w s) = c_w\Big(\lambda+ \frac{3P_w}{R}\Big)
$$

with the last form for a sphere. The smaller the cell, the more surface it has for each unit of volume, and the faster it can burn. Growth helps as well, because new volume makes room for waste. At rest this help is gone, and only the membrane can remove waste.

**6.2 A brake outside.** Water now balances when $X + c = c_{0} + b$, and $c$ is still given by (6.8). Hence

$$
X = b + c_0\thinspace\frac{\lambda}{\lambda+ Ps}
$$

which tends to $b$ as $\lambda$ goes to zero. If the cell holds a fixed number $N$ of particles that can’t cross, its volume tends to $N/b$ and stays there, whereas without the solute it grew without limit. The cell survives if its membrane can enclose this volume. When growth stops, the volume increases by the factor

$$
1 + \frac{c_0}{b}\thinspace\frac{\lambda}{\lambda+Ps}
$$

which must be less than $\xi$. A cell with spare surface needs only enough $b$. A newborn sphere, with $\xi= 1$, has no room for even this last swelling.

The same solute sets the least concentration of contents at which a cell can hold its water. If $N$ is small, the volume $N/b$ is small. Water leaves until the contents are as concentrated as the solute outside. The cell shrinks to a fraction of its size, its membrane folds, and its parts are packed too closely to work. The brake that saves a full cell dries out an empty one.

**6.3 Tide.** Here $g(c_{0})$ is proportional to $c_{h}^{n}$ for a fraction $f$ of the time and is zero for the rest. Equation (6.14) gives $c^{n} = f c_{h}^{n}$, so $c = c_{h}\thinspace f^{1/n}$. The mean of the bath is $f c_{h}$, and the inside exceeds it by the factor

$$
\frac{c}{f\thinspace c_h} = f^{-(1-1/n)}
$$

The free energy stored per particle, relative to a bath held at the mean, is the logarithm of this, $(1 - 1/n)\thinspace\ln(1/f)$. For $n = 1$ it is zero. For pairs, $n = 2$, and a tide that is high for a tenth of the time, the factor is 3.2 and the free energy $1.15\thinspace kT$. As $n$ grows the inside approaches $c_{h}$, the highest level the bath reaches, and never passes it.

**6.4 Many small pumps.** Let each pump move $j$ ions per unit time, inwards or outwards with equal chance. The net flow is the sum of $N$ terms $\pm j$. Its mean over many cells is zero, and its typical size is

$$
\sqrt{\langle J^2\rangle} = j\thinspace\sqrt N
$$

The fuel burned is proportional to $N$. So the useful share of the work falls as $1/\sqrt{N}$: with $10^{4}$ pumps it is 1%. Half the cells, moreover, pump the wrong way, and the direction is not fixed by anything that is inherited except the pumps themselves.

To obtain a flow $J$, a cell with controlled insertion needs $J/j$ pumps, and one with random insertion about $(J/j)^{2}$. For a few pumps the difference is small. The need to control direction therefore comes with size and speed, and a small early cell could have done without. The cells that happened to pump the right way would have been the ones to grow.

**6.5 Curvature.** When $R$ is infinite the two faces are alike, and $ℒ_{12}$ is zero by reflection. Turning the membrane inside out changes $R$ to $-R$ and changes the sign of $ℒ_{12}$. So the leading term is odd in $1/R$, and the only length to compare $R$ with is the thickness $d$. Dimensions then suggest

$$
ℒ_{12} \ \sim\  \frac{d}{R}\thinspace\sqrt{ℒ_{11}\thinspaceℒ_{22}}
$$

up to a numerical factor. The square root is the natural unit, since the second law requires $ℒ_{12}^{2} \leℒ_{11}ℒ_{22}$. With $d = 4$ nm the ratio $d/R$ is 0.8% for $R = 0.5$ µm and 20% for $R = 20$ nm. Curvature alone is of no use to a bacterium. It might matter for vesicles some tens of nanometres across, whose membrane is lopsided simply because it is closed.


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

![Figure 7.1](figures/heredity-symmetry.png)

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


# 8. The rent on information

Copying errors change what a line of cells knows. Selection restores it, by growth. **The information a surviving line must be given to stay as it is, per unit time, is exactly the growth rate it gives up.** This chapter calls that quantity the rent. It finds what bounds it, when a part is worth its rent, what remains to pay for a new one, and how long a sequence the rent allows.

Information is in nats and free energy in units of $kT$, as in Chapter 7.

## 8.1 A line that nothing selects

Let a cell of kind $s$ multiply at the rate $g_{s}$, counting every birth, right or wrong, less deaths. By errors of copying it yields cells of kind $t$ at the rate $k_{ts}$. Cells are independent, in a large bath. The number $n_{s}$ of kind $s$ then obeys

$$
\frac{dn_s}{dt} = g_s n_s + \sum_{t\neq s}\big(k_{st}\thinspace n_t - k_{ts}\thinspace n_s\big) \qquad\qquad\text{(8.1)}
$$

The errors alone, with every $g$ equal, would carry a line at random from kind to kind. Call this the free line. Give each history $\gamma$, the sequence of kinds a line passes through, the probability $p_{0}[\gamma]$ it would have in the free line. Selection changes only the number of cells that share the history:

$$
N[\gamma] = N_0\thinspace p_0[\gamma]\thinspace\exp\negthinspace\int_0^T g\thinspace dt \qquad\qquad\text{(8.2)}
$$

Now take all the cells alive at time $T$, trace each back to its ancestor at time 0 (Figure 8.1), and let $p[\gamma]$ be the share with history $\gamma$. Dividing (8.2) by the total number $N_{T}$ gives

$$
\ln\thinspace\frac{p[\gamma]}{p_0[\gamma]} = \int_0^T g\thinspace dt \ -\  \ln\thinspace\frac{N_T}{N_0} \qquad\qquad\text{(8.3)}
$$

![Figure 8.1](figures/two-readings.png)

**Figure 8.1.** A family of cells that divide and die at random, simulated. Every branching is a division, and a dot marks a death. Read from left to right, most lines are lost. Read from right to left, only the lines in red are met.

Average this over the surviving lines. The left side becomes a relative entropy, the information that separates the lines that lasted from lines that nothing selects.

## 8.2 The rent

In steady growth each term of (8.3) is proportional to time. Let $a_{s}$ be the fraction of time that surviving lines spent as kind $s$ (the $v_{s}n_{s}$ of Chapter 5), and let $\rho$ be the relative entropy per unit time. Then

$$
\lambda= \langle g\rangle_a - \rho, \qquad\rho= \lim_{T\to\infty}\frac{1}{T}\thinspace D\big(p\thinspace\Vert \thinspace p_0\big)\ \ge\ 0 \qquad\qquad\text{(8.4)}
$$

The ancestors multiplied at the mean rate $\langle g\rangle_{a}$. The population grows only at $\lambda$. **The difference is the rent $\rho$, and one nat of information costs one nat of growth.** No exchange rate is needed between the two, because both count cells.

The surviving lines also make the best of the bargain. For any other way of moving among the kinds, with occupation $b$ and information rate $\rho[b]$,

$$
\lambda= \max_b\thinspace\big(\langle g\rangle_b - \rho[b]\big) \qquad\qquad\text{(8.5)}
$$

Growth is a compromise between living as the best kinds and paying to stay there.

When the errors obey detailed balance, $q_{s}k_{ts} = q_{t}k_{st}$, the rent has a closed form:

$$
\rho= \tfrac12\sum_{s\neq t}\Big(\sqrt{a_s\thinspace k_{ts}}-\sqrt{a_t\thinspace k_{st}}\Big)^2 \qquad\qquad\text{(8.6)}
$$

With $\theta= \sqrt{a}$ and errors that act as unbiased diffusion with coefficient $D_{k}$, this is $D_{k}\int(\nabla\theta)^{2}$, and (8.5) is the variational principle for the ground state of a quantum particle in the potential $-g$. **The rent is the zero-point energy of a lineage.** A particle can’t be confined without kinetic energy, and a line can’t be confined to a few kinds without rent.

## 8.3 Three bounds

Let $u$ be the total error rate of the best kind and $g_{\mathrm{max}}$ its rate of multiplying. Three choices of $b$ in (8.5) are enough.

*Stay at the best kind.* A line that never leaves it pays $u$, so $\lambda\ge g_{\mathrm{max}} - u$. The shortfall from the best, $g_{\mathrm{max}} - \lambda$, is what population genetics calls the load. Since no ancestor does better than $g_{\mathrm{max}}$,

$$
0 \ \le\  \rho\ \le\  g_{\max}-\lambda\ \le\  u \qquad\qquad\text{(8.7)}
$$

A line never pays more than its error rate. The three are equal when every error is fatal. The rent is less when a damaged copy can still leave descendants.

*Pay nothing.* A free line occupies the kinds in proportions $q$ and has no rent, so $\lambda\ge\langle g\rangle_{q}$. Hence

$$
\rho\ \le\  \langle g\rangle_a - \langle g\rangle_q \qquad\qquad\text{(8.8)}
$$

**Information is never held at a loss.** What it earns in growth is at least its rent. For weak selection it earns exactly twice its rent. As errors become more frequent the margin closes, and there the information is let go (Figure 8.2, left). This is Eigen’s error threshold.

*Do without one part.* Let a part be written in $n$ letters, each miscopied at the rate $\varepsilon$, and let any error destroy it. Cells that have it multiply faster by $\Delta$. Lines that keep it grow at $\Delta - n\varepsilon$ relative to lines that have lost it. The part is kept if

$$
\Delta > n\thinspace\varepsilon\qquad\qquad\text{(8.9)}
$$

This is the housekeeping information of a part. Its size is set by the length of the instructions and the accuracy of copying. The benefit doesn’t enter: a part that is worth more is not dearer to keep.

## 8.4 The excess

Let conditions change, so that $g$ depends on time. At each moment the cell has a steady growth rate $\lambda(t)$, with the rent already deducted. Growth that falls short of its integral is the excess:

$$
X = \int_0^T \lambda(t)\thinspace dt \ -\  \ln\thinspace\frac{N_T}{N_0} \qquad\qquad\text{(8.10)}
$$

The rent is paid for as long as the information is held. The excess is paid for changing it. To bound $X$, let $p_{s}$ be the shares of the living population and measure its distance from the free line by

$$
I_2 = \ln\thinspace\sum_s \frac{p_s^2}{q_s} \qquad\qquad\text{(8.11)}
$$

This is an information, Rényi’s of order two. It is zero when $p = q$, and it is $\ln(1/q)$ for a population of a single kind.

Suppose again that the errors obey detailed balance. In the variables $\varphi_{s} = n_{s}/\sqrt{q_{s}}$, equation (8.1) reads $d\varphi/dt = A(t)\varphi$ with $A$ symmetric, and $\lambda(t)$ is the largest eigenvalue of $A$. The length of $\varphi$ can’t grow faster than that. The square of the length is $N^{2}\thinspace\exp(I_{2})$, so

$$
X \ \ge\  \tfrac12\thinspace\Delta I_2 \qquad\qquad\text{(8.12)}
$$

**No program of selection gains information for less than half a nat of growth per nat of $I_{2}$.** This is a Clausius inequality. It holds for any course of conditions and any starting population, and it becomes an equality when the change is slow. A slow cycle therefore costs nothing beyond rent.

Haste costs more. Switch selection on suddenly in a population that nothing has selected, and $X$ is the whole of $I_{2}$, twice the least (Figure 8.2, right). For one good kind present at a small share $f$, with rare errors, the sudden price is

$$
X = \ln\thinspace\frac1f \qquad\qquad\text{(8.13)}
$$

This is Haldane’s cost of selection. It is the price of finding a part, paid once.

![Figure 8.2](figures/rent-and-excess.png)

**Figure 8.2.** One good kind among 1,024. Left: the growth that information earns, and its rent, as errors become more frequent. The two meet where the error rate equals the advantage, and beyond it the information is lost. Right: the excess when selection is brought on gradually, with errors at 0.3 of the advantage.

## 8.5 The search potential

Rearrange (8.10) as an account of the number of cells:

$$
\ln\thinspace N_T = \Phi - X, \qquad\Phi = \ln\thinspace N_0 + \int_0^T\big(\langle g\rangle_a - \rho\big)\thinspace dt \qquad\qquad\text{(8.14)}
$$

Here $\langle g\rangle_{a}$ and $\rho$ take their steady values for the conditions at each moment. $\Phi$ is the search potential: the logarithm of the cells in hand, plus all the growth left over after rent. The chance that any line survives can’t exceed the expected number of survivors, so

$$
\Pr(\text{survival}) \ \le\  e^{\thinspace\Phi - X} \qquad\qquad\text{(8.15)}
$$

**A population can’t expect to find what costs more than its search potential.** A population whose steady growth rate is zero has only $\ln\thinspace N_{0}$ to spend. By (8.12), it can’t expect to raise $I_{2}$ by more than $2\thinspace\ln\thinspace N_{0}$.

Two zeros must be kept apart. When the rent takes all the growth, $\lambda= 0$, the potential stops rising, and the line can keep what it has but save nothing. When the rent takes all that the information earns, as in (8.8), the information itself is lost, though the cells may go on growing without it.

## 8.6 What the rent is not

*It is not a heat.* A nat of rent is a nat of growth, and must be made good with cells. Its price in free energy is therefore set by the free energy a cell takes to build, about $10^{12}\thinspace kT$ for *E. coli*, and not by the $kT$ that a nat of erased memory must cost.

*It is not the information passed on at a division.* That quantity, $I(s;\thinspace t)$, sets the least dissipation of heredity. Copy many kinds without error, and $I$ is large while the rent is zero. Copy one kind with fatal errors, and $I$ is zero while the rent is $u$. Neither bounds the other.

*It is not the information that errors erase from the living population.* Erasure counts the cells of today, many of which leave no lasting line. For one good kind whose copies are sometimes ruined, erasure grows with the length of the message. The rent does not: one ruined copy costs one copy, however much was written in it.

## 8.7 The generation as a clock

Growing matter carries its own clock. Each turn runs from birth through growth and division to birth again, and food drives it one way round. Copying errors come once a turn, so the rent is most naturally counted per turn.

A family tree can be read in two directions. To read it down, start from a founder and follow either daughter with equal chance at each division. A line with $K$ divisions then has weight $2^{-K}$. To read it up, start from any living cell with equal chance, so that every line has weight $1/N$. For one founder and no deaths,

$$
\frac{p_{\text{up}}}{p_{\text{down}}} = \frac{2^K}{N} = e^{K\thinspace\ln\thinspace2-\lambda T} \qquad\qquad\text{(8.16)}
$$

Read down, the lists change by errors alone. Read up, they are those of the lines that lasted. Let $\langle\tau\rangle$ be the mean time between divisions, read up. The average of the logarithm of (8.16), per generation, is $\ln\thinspace2 - \lambda\langle\tau\rangle$. With deaths allowed, the same quantity splits without remainder into three costs, none of them negative:

$$
\ln\thinspace2 - \lambda\langle\tau\rangle= r + r_\tau+ r_d \qquad\qquad\text{(8.17)}
$$

The first, $r$, is the information that separates the lists read up from the lists read down. It is the rent per generation. The second is the same quantity for the timing of divisions, since lines that happened to divide early are over-represented among the living. The third is the mean of −ln(chance of living to divide).

If every kind divides on a fixed schedule and none dies, the last two vanish, and

$$
r = \ln\thinspace2 - \lambda\langle\tau\rangle, \qquad\rho= \frac{r}{\langle\tau\rangle} \qquad\qquad\text{(8.18)}
$$

**The rent is then the whole difference between reading a family tree up and reading it down.** In general it is the part of the difference that is written in the lists. Cells of a single kind that divide at irregular times show a difference and pay no rent.

Since no term in (8.17) is negative, a population that isn’t shrinking obeys

$$
r \ \le\  \ln\thinspace2 \qquad\qquad\text{(8.19)}
$$

**A cell that divides in two can pay at most one bit of rent per generation.** When errors are fatal this says that, on average, at least one of the two daughters must be sound.

The likeness to housekeeping heat can now be stated exactly. Housekeeping heat compares a history with its reverse in time. The rent compares a tree read up with the same tree read down. Both are charged at each turn of a cycle, and both vanish if nothing drives it. At equilibrium a division is undone as often as it is done, every newborn has the same prospects whatever its list, and nothing is selected.

The rent does not measure how hard the cycle is driven. One turn of *E. coli* dissipates about $10^{12}\thinspace kT$ and can carry a rent of at most $\ln\thinspace2$. Cells of one kind, copied without error, dissipate as much and pay none. **The cycle makes rent possible. Errors and selection set its size.**

In the lists alone the cycle can’t be seen. If errors obey detailed balance, the sequence of lists along an ancestral line looks the same run backwards. The direction of time shows in the turning of the generations.

## 8.8 The rent on a sequence

So far a list has been no more than the name of a kind. In fact it is written in polymers, each a sequence of letters, and polymers fall apart. A sequence that isn’t copied at least once a generation is soon not there at all. This is a second level, with a clock of its own: one turn runs from a copying to the next. Selection among sequences belongs to Part Two. But the same account of rent holds there, and there it sets a hard limit.

Let no sequence outlast a turn, and let each working one leave $M$ finished copies. Let $n_{\ast}$ of its letters be essential, so that the function is lost if any of them is wrong, and let each letter be miscopied with chance $\varepsilon$. A copy works with chance $(1 - \varepsilon)$ to the power $n_{\ast}$. The rent per turn is therefore

$$
r = n_\ast\thinspace\ln\thinspace\frac{1}{1-\varepsilon} \ \approx\  n_\ast\thinspace\varepsilon\qquad\qquad\text{(8.20)}
$$

It is the logarithm of a ratio of two counts, copies made to copies that work, and it grows in proportion to the length. The argument of Section 8.7 holds with $M$ branches in place of two. If each cell keeps the same number of the sequence and turns and generations keep step, then

$$
r \ \le\  \ln\thinspace M - \lambda\langle\tau\rangle\qquad\qquad\text{(8.21)}
$$

The rent on a sequence can be paid in two ways: by the cells, which then grow more slowly, or by making more copies inside each cell. For cells to double every generation, each working sequence must leave $2e^{r}$ copies. If the copier can’t tell a working sequence from a ruined one, the ruined ones take their share of its work, and $M$ falls.

At best the cells only hold their number, $\lambda= 0$, and then

$$
n_\ast  \ \le\  \frac{\ln\thinspace M}{\varepsilon} \qquad\qquad\text{(8.22)}
$$

This is Eigen’s limit on the length of a message. **The one bit of Section 8.7 has become a length: with two copies a turn, no more than $0.7/\varepsilon$ essential letters can be kept.** More copies help little, because they enter as a logarithm. A thousand copies a turn allow only ten times the length that two do. Better copying helps in proportion (Figure 8.3).

What a sequence says doesn’t matter, only how much of it must be right. The essential letters, from an alphabet of $m$, hold $n_{\ast}\thinspace\ln\thinspace m$ nats. The ratio of the rent to the information it keeps is

$$
\frac{r}{n_\ast\thinspace\ln\thinspace m} \ \approx\  \frac{\varepsilon}{\ln\thinspace m} \qquad\qquad\text{(8.23)}
$$

per turn, whatever the length. The second law is almost indifferent to accuracy. The rent on a nat depends on little else.

*Tolerance.* Letters that may be anything cost nothing, and $n_{\ast}$ leaves them out. More generally, let many sequences of $n$ letters work equally well and all others fail. Let $\nu$ be the share of single changes that do no harm, averaged over the working sequences alive. For rare errors the loss per copy, and so the rent, is

$$
r \ \approx\  n\thinspace\varepsilon\thinspace(1-\nu) \qquad\qquad\text{(8.24)}
$$

so $n(1 - \nu)$ takes the place of $n_{\ast}$ in (8.22). Working sequences breed best where most of their neighbours also work, and the living gather there. They pay less than a working sequence chosen at random would.

Tolerance of a number of errors is worth less than it seems. Let a sequence of 100 letters work with any one of them wrong. A copy of the perfect sequence is ruined only if two errors fall together, which for small $\varepsilon$ is very rare. Yet the rent is $0.94\thinspace n\varepsilon$, almost what it would be with no tolerance at all. In steady growth nineteen in twenty of the living already carry their one error, and for them almost any other is fatal. **The rent is charged to the line, not to the copy.**

![Figure 8.3](figures/sequence-limit.png)

**Figure 8.3.** The most essential letters a sequence can keep, from (8.22), when each working sequence leaves two copies a turn and when it leaves a thousand. The points take every letter to be essential.

## 8.9 Magnitudes

Three sequences span the range: a small RNA that copies RNA, the genome of the measles virus, and that of *E. coli*. Suppose, to find the most the rent could be, that every letter is essential.

**Table 8.1.** The rent on three sequences.

| Quantity | Copying RNA | Measles virus | *E. coli* |
| --- | --- | --- | --- |
| Letters | 45 | 15,900 | 4.6 million |
| Chance of a wrong letter | 0.059 | $4.4 \times10^{-5}$ | $2.2 \times10^{-10}$ |
| Greatest rent per turn, in nats | 2.7 | 0.70 | 0.001 |
| Copies made for each that works | 15 | 2.0 | 1.001 |
| Most essential letters with two copies a turn | 11 | 16,000 | $3 \times10^{9}$ |

The first has to pay for its poor copying in numbers. Each working RNA must leave 15 copies to hold its own, and 31 if the cells around it double in the same time. The virus is about as long as its accuracy would allow with two copies a turn. The bacterium could keep a message hundreds of times longer than its own. **For a cell of today the rent is slight. For a sequence copied as poorly as the RNA, it decides whether a function can be kept at all.** What lies between is accuracy, and the machinery of accuracy has itself to be written in a sequence that pays rent.

The same holds for a single part. An enzyme that makes a membrane lipid is written in about 1,000 letters. If all of them are essential, *E. coli* keeps it if it adds $2 \times10^{-7}$ nats of growth per generation. In a population of fewer than some millions, chance hides so small a gain. With one error in a thousand letters, the enzyme would have to add a whole nat, more than a doubling cell has. With the accuracy of the copying RNA it would have to add 61.

The number of cells enters the potential only as a logarithm, and so counts for little. It is 21 nats for a culture of $10^{9}$ cells and 70 for all the bacteria and archaea on Earth. One particular sequence of 45 letters costs 62 nats to find in a single sudden step.

In free energy, the greatest rent of *E. coli* comes to about $10^{9}\thinspace kT$ per generation, one thousandth of what the cell dissipates. The least price of copying its genome is $6 \times10^{6}\thinspace kT$.

## Problems

**8.1 A box.** Kinds lie along a line and errors act as diffusion with coefficient $D_{k}$. All kinds within a stretch of length $\ell$ multiply at the same rate, and all others die at once. Show that the rent is $\pi^{2}D_{k}/\ell^{2}$. Why does it fall as more kinds will do?

**8.2 Weak selection.** Let $g = g_{0} + \eta h$ with $\eta$ small. Show from (8.5) that the growth gained by selection is second order in $\eta$, and that the information earns twice its rent.

**8.3 Seasons in reverse.** A population that nothing has selected lives through a series of seasons. Show that, if errors obey detailed balance, it would have grown by exactly the same factor had the seasons come in the opposite order.

**8.4 Unfinished copies.** Half of all copies are never finished. Count them first as births of a dead kind, then as births that did not happen. Show that $\lambda$ is the same and that the rent differs by the rate at which they occur. What fixes the choice?

**8.5 Errors that circulate.** Three kinds in a ring turn into one another in one direction only. The best kind moves slowly around the ring. Show that the excess of a cycle needn’t vanish, and that it is negative when the best kind moves with the errors.

**8.6 The old sequence.** Let a working sequence survive a turn with chance $S$ and leave $C$ new copies, each of which works with chance $f$. When can it be kept in cells that only hold their number, and when in cells that double every turn? Why does an old sequence that never falls apart not remove the limit on length?

**8.7 One error allowed.** A sequence of $n$ letters from an alphabet of $m$ works if at most one letter is wrong. For small $\varepsilon$, find the rent and the share of the living that carry an error. Check the numbers given in Section 8.8 for $n = 100$ and $m = 4$.

## Notes

The chapter assumes independent cells in a large bath, no exchange of genes between lines, and numbers large enough for means, except in (8.15), which holds for any number. Equations (8.6) and (8.12) also need errors that obey detailed balance. Equation (8.9) neglects repair of a lost part.

- **The reference.** The rent is relative to the free line, so one must say which events belong to it (Problem 8.4). Given that, $\rho$ is unique, because it is a rate per unit time in a steady state. The excess is not unique in general, as for heat, where [several splits are in use](https://arxiv.org/pdf/2206.14599). Equation (8.10) is singled out because it needs only counts of cells and steady growth rates.
- **What is known.** Equations (8.4) to (8.6) are due to [Hermisson, Redner, Wagner and Baake](https://arxiv.org/pdf/cond-mat/0202432) and to [Baake and Georgii](https://arxiv.org/pdf/q-bio/0611018), who call $\rho$ the mutational loss. The link with quantum chains is [older](https://arxiv.org/abs/cond-mat/0008123). That the load of fatal errors equals their rate is the principle of Haldane and Muller.
- **Two readings of a tree.** Equation (8.16) and its average are due to [Genthon and Lacoste](https://pmc.ncbi.nlm.nih.gov/articles/PMC7367869), who treat neither errors nor deaths. The split (8.17) is the chain rule for relative entropy. Sections 8.1 to 8.6 count errors per unit time and Section 8.7 counts them per generation. The two rents agree exactly for cells on a fixed schedule, and otherwise when errors are rare.
- **Sequences.** The limit (8.22) is [Eigen’s](https://doi.org/10.1007/BF00623322), with $M$ in the place of the advantage of the best sequence over the rest. That the loss depends on the share of harmless changes averaged over the living, and that the living gather where this share is high, is due to [van Nimwegen, Crutchfield and Huynen](https://pmc.ncbi.nlm.nih.gov/articles/PMC22276). A single strand is copied by way of its complement, so a sound copy of the same strand takes two turns and pays the rent of both.
- **Housekeeping and excess.** The split (8.10) and the inequality (8.12) were found by [Sughiyama and Kobayashi](https://ar5iv.arxiv.org/html/1509.06448) for populations that start in a steady state, with the state function written in terms of eigenvectors. The short proof given here, and the reading as half of $I_{2}$, were not seen in a brief search. No priority is claimed.
- **Information from selection.** [Kimura](https://www.cambridge.org/core/journals/genetics-research/article/natural-selection-as-the-process-of-accumulating-genetic-information-in-adaptive-evolution/0E0FA00558C5878B18C16800F58A24E5) read Haldane’s cost as information. [Hledik, Barton and Tkačik](https://pmc.ncbi.nlm.nih.gov/articles/PMC9457054) bound the gain in finite populations by a different cost, and find no general bound for maintenance. The fluctuation theorem of [Mustonen and Lässig](https://pmc.ncbi.nlm.nih.gov/articles/PMC2840135) concerns an ensemble of finite populations with chance, one level above this one.
- **Sources of numbers.** Errors in *E. coli* are from [Lee and others](https://pmc.ncbi.nlm.nih.gov/articles/PMC3478608) and those of the RNA from [Gianni and others](https://pmc.ncbi.nlm.nih.gov/articles/PMC7618777), for the complementary strand. The figures for the measles virus, per copying of a strand, are from [this table](https://www.uv.es/rasanve2/Viral_mutation_rates_snr.htm). The number of cells on Earth and the dissipation of *E. coli* are those of Chapter 7.
- **Origin of the term.** Information rent was introduced in [Making the origin of life a solvable problem](https://josephbrisendine.com/origin-of-life-solvable.html), where it stood for the load.
- **Tests.** Equations (8.4), (8.6), (8.7) and (8.8) were checked on 4,000 random sets of rates, (8.12) on 400 random courses of selection, and (8.4) also by tracing ancestors in a simulated population of 20,000 cells. Equations (8.17) to (8.19) were checked on 3,000 random cells and (8.17) in one simulated tree of 4.6 million cells. Equations (8.20), (8.21) and (8.24) and the case of one allowed error were checked against exact copying matrices and by copying 20,000 strings letter by letter.

## Solutions

**8.1 A box.** Let $g$ be constant for $0 < x < \ell$. Outside, every line ends at once, so $\theta= 0$ at the two ends. By (8.5) the surviving lines make $\langle g\rangle- D_{k}\int(\nabla\theta)^{2}$ as large as possible with $\int\theta^{2} = 1$. Since $g$ is constant inside, they make the rent as small as possible:

$$
D_k\thinspace\theta'' = -\rho\thinspace\theta, \qquad\theta= \sqrt{\frac{2}{\ell}}\thinspace\sin\thinspace\frac{\pi x}{\ell}, \qquad\rho= \frac{\pi^2 D_k}{\ell^2}
$$

This is the energy of a particle in a box. Errors carry a line across the stretch in a time of order $\ell^{2}/D_{k}$. Selection has to act about once in that time to keep it inside. The more kinds will do, the longer the line can wander before it needs correction, and the less information must be supplied per unit time.

**8.2 Weak selection.** For $\eta= 0$ the best choice in (8.5) is the free line, $b = q$, with no rent. For small $\eta$ write $b = q + \eta\beta$, where $\beta$ adds up to zero. The rent is never negative and vanishes at $b = q$, so it begins with a term of second order, $\rho= \eta^{2}Q$, with $Q$ quadratic in $\beta$. Then

$$
\lambda= g_0 + \eta\thinspace\langle h\rangle_q + \eta^2\thinspace\max_\beta\Big(\sum_s h_s\beta_s - Q[\beta]\Big)
$$

The first two terms are $\langle g\rangle_{q}$, the growth of the free line. The third is what selection adds, and it is of second order.

To compare earnings with rent, scale the best $\beta$ by a factor $z$. The bracket becomes $z\Sigma h\beta- z^{2}Q$, and it must be greatest at $z = 1$. Hence $\Sigma h\beta= 2Q$. The information earns $\langle g\rangle_{a} - \langle g\rangle_{q} = 2\eta^{2}Q$, and its rent is $\eta^{2}Q$. It earns twice its rent, and the gain in growth equals the rent.

**8.3 Seasons in reverse.** Use the variables $\varphi_{s} = n_{s}/\sqrt{q_{s}}$ of Section 8.4. In season $i$ the matrix $A_{i}$ is symmetric, and so is its effect over the season, $U_{i} = \exp(A_{i}t_{i})$. A population that nothing has selected has $n_{s} = N_{0}q_{s}$, or $\varphi= N_{0}\sqrt{q}$. The total number is $N = \Sigma\sqrt{q_{s}}\varphi_{s}$. After the seasons 1 to $m$,

$$
\frac{N_T}{N_0} = \sqrt q\ U_m \cdots U_2\thinspace U_1\thinspace\sqrt q
$$

where $\sqrt{q}$ stands at both ends as a vector. This is a single number, so it equals its own transpose. Transposing reverses the order of symmetric matrices and changes nothing else, which proves the statement. Both conditions are needed. If errors circulate, the matrices aren’t symmetric. If the population starts with a history of selection, the vectors at the two ends differ.

**8.4 Unfinished copies.** Let copying be started at the rate $k$, let half the copies be finished, and let cells die at the rate $\delta$.

*As births of a dead kind.* Every start is a birth, so $g = k - \delta$. Half the births are errors that lead to a kind with no future, so the error rate is $u = k/2$. The living kind loses these, and $\lambda= k - \delta- k/2$. All ancestors are of the living kind, so $\langle g\rangle_{a} = k - \delta$ and the rent is $\rho= k/2$.

*As births that did not happen.* Only finished copies count, so $g = k/2 - \delta$. There are no errors and no rent, and $\lambda= k/2 - \delta$.

The growth rate is the same. The rent differs by $k/2$, the rate at which unfinished copies occur. Nothing in the counting of cells can decide between the two, because it sees only $\lambda$. The choice is fixed by saying what the free line does, that is, which events are counted as changes of the list. An unfinished copy has no list that could be right or wrong. It is therefore natural to put it with the deaths and the other losses in $g$, and to keep the rent for copies that are finished and say something different. Whichever is chosen must be kept throughout a comparison.

**8.5 Errors that circulate.** First take any slow change. Let $\hat{n}$ be the growing state of the moment, with its shares adding up to one, and $v$ its left eigenvector, with $v\cdot\hat{n} = 1$. When conditions change slowly the population stays close to $N \hat{n}$. Put this in $dn/dt = Ln$ and multiply by $v$ from the left:

$$
\frac{d\thinspace\ln\thinspace N}{dt} = \lambda- v\cdot\frac{d\hat n}{dt}, \qquad\text{so}\qquad X = \int v\cdot d\hat n
$$

If errors obey detailed balance, $v$ is proportional to $\hat{n}/q$, and the integrand is $\tfrac12dI_{2}$. Its integral round a cycle is zero. In general $v\cdot d \hat{n}$ is not the differential of anything, and the integral depends on the path.

Now let kinds 0, 1 and 2 turn into one another in the order $0 \to1 \to2 \to0$ at the rate $k$, and let selection be weak, with a best kind that moves round the ring:

$$
g_s = g_0 + \eta\thinspace\cos\negthinspace\Big(\varphi- \frac{2\pi s}{3}\Big)
$$

When $\varphi$ increases, the best kind moves with the errors. To first order in $\eta$, write $\hat{n} = 1/3 + \eta\delta n$ and $v = 1 + \eta\delta v$. Solving $L \hat{n} = \lambda\hat{n}$ and $vL = \lambda v$ with the wave $e^{i(\varphi- 2\pi s/3)}$ gives

$$
\delta n_s = \mathrm{Re}\thinspace\frac{e^{i(\varphi-2\pi s/3)}}{3k\thinspace(\tfrac32 - i\tfrac{\sqrt3}{2})}, \qquad\delta v_s = \mathrm{Re}\thinspace\frac{e^{i(\varphi-2\pi s/3)}}{k\thinspace(\tfrac32 + i\tfrac{\sqrt3}{2})}
$$

The errors carry the population 30° past the best kind in their own direction. The prospects are greatest 30° on the other side, among the kinds whose errors lead to the best one. The constant part of $v$ contributes nothing, since the shares always add up to one. The rest gives, for one turn,

$$
X = \eta^2\oint\delta v\cdot d(\delta n) = \mp\thinspace\frac{\sqrt3\thinspace\pi}{6}\thinspace\Big(\frac{\eta}{k}\Big)^2
$$

The minus sign holds when the best kind moves with the errors, and the plus sign when it moves against them. The slower the turn, the more exactly this holds, and it doesn’t vanish.

The reason is plain. When the best kind moves with the errors, the stray copies made today are of the kind that will be best tomorrow. The population is ready before the change comes, and grows by more than the steady rates account for. Moving the other way, it is always on the wrong side.

**8.6 The old sequence.** After one turn a working sequence is represented by $S + Cf$ working ones on average. Cells that only hold their number need $S + Cf \ge1$, and cells that double need $S + Cf \ge2$. With $f = \exp(-n_{\ast}\varepsilon)$ the two conditions are

$$
n_\ast\thinspace\varepsilon\ \le\  \ln\thinspace\frac{C}{1-S}, \qquad n_\ast\thinspace\varepsilon\ \le\  \ln\thinspace\frac{C}{2-S}
$$

For $S = 0$ these are (8.22) and (8.21) with $M = C$. For $S = 1$ the first condition always holds: a sequence that never falls apart is never lost, however badly it is copied. But it is then one object that lasts, and not a message that is passed on. As soon as the cells grow it is diluted. The second condition becomes $n_{\ast}\varepsilon\le\ln\thinspace C$, and the limit on length is back.

**8.7 One error allowed.** Let the living consist of perfect sequences in number $n_{0}$ and of sequences with one wrong letter in number $n_{1}$. To first order in $\varepsilon$, a perfect one yields a copy with one error with chance $n\varepsilon$. A copy of one with an error is perfect with chance $\varepsilon/(m - 1)$. It carries a different wrong letter in the same place, which does no harm, with chance $\varepsilon(m - 2)/(m - 1)$. It is ruined with chance $(n - 1)\varepsilon$. In steady growth both numbers are multiplied each turn by the same factor, which is less by $r$ than if no copy were ruined. Write $r = \varepsilon(n - y)$. Then

$$
y\thinspace n_0 = \frac{n_1}{m-1}, \qquad y\thinspace n_1 = n\thinspace n_0 + \frac{m-2}{m-1}\thinspace n_1
$$

and so

$$
y^2 - \frac{m-2}{m-1}\thinspace y - \frac{n}{m-1} = 0, \qquad\frac{n_1}{n_0} = (m-1)\thinspace y
$$

For $n = 100$ and $m = 4$ this gives $y = 6.12$. The rent is $0.94\thinspace n\varepsilon$, and 18.3 of the living carry an error for each that is perfect, or 95% of them. For long sequences $y$ grows only as $\sqrt{n}$, so the share of the rent that is saved falls as $1/\sqrt{n}$.


# Part Two: Macromolecules


# 9. The cycle

Part One had a symmetry to work with. A cell grows, and growth returns it to itself, enlarged. The large molecules inside it don't grow. An enzyme takes hold of something, changes it, lets go, and is then exactly what it was. **A cell comes back to itself doubled. A machine comes back to itself single, and it is the world around it that has moved on.** This chapter shows how much follows from that return alone. The theory is that of T. L. Hill and of Hong Qian, whose treatment is followed here.

The states, events and rates are those of Chapter 2. Free energies are in units of $kT$.

## 9.1 What a machine returns to

A **machine** is a molecule that takes part in events and is not used up by them. It has a number of states, $i = 1$, …, $N$: empty, holding its substrate, holding its product, bent one way or the other. In the simplest case the states form a ring, and the machine goes round it. Once round is a **turn**. Step $i$ leads from state $i$ to the next with rate $k_{i}^{+}$, and back with rate $k_{i}^{-}$.

The bath of a machine is the inside of the cell. In steady growth every concentration there is constant, so the machine has what the cell itself was given in Part One, surroundings that are held.

After a turn the machine is as it was, but one molecule of substrate has gone from the bath and one of product has come. To describe machine and bath together, count the net turns $n$ as well as the state. The free energy of the whole is then

$$
G(i,n) = G_i - n\thinspace A \qquad\qquad\text{(9.1)}
$$

The picture is a staircase that repeats for ever (Figure 9.1), each flight like the last and lower by $A$. The rates depend on $i$ and not on $n$. **The symmetry of a machine is that nothing about it changes when $n$ goes up by one.** A cell has a symmetry under a shift in time combined with a change of scale. A machine has one under a shift by a turn combined with a fall in the free energy of its bath.

![Figure 9.1](figures/staircase.png)

**Figure 9.1.** Left: the ring of states of a machine that turns $S$ into $P$. Right: the free energy of the machine and its bath together over three turns, with the barriers between states drawn in. Each flight is like the last and lower by $A$.

The ratio of each rate to its reverse is fixed by the free energy the step gives up. In the product over a whole turn, everything that belongs to the machine cancels:

$$
A = \ln\thinspace\frac{\Pi_+}{\Pi_-}, \qquad\Pi_\pm= \prod_{i=1}^{N} k_i^{\pm} \qquad\qquad\text{(9.2)}
$$

For a machine that turns $S$ into $P$, the drive is $A = \mu_{S} - \mu_{P}$. It vanishes when the two are at equilibrium with one another.

The depths $G_{i}$ of the states, the energy that holds the molecule in its shape and the strength with which it grips its substrate are all absent from $A$. A machine that binds its substrate more tightly gains on that step and pays the gain back, to the last $kT$, when it lets go. **Nothing a machine is made of can drive it.** The drive belongs to the bath, and the bath is kept by the cell.

## 9.2 A coin and a clock

Watch one machine from the moment it is in some state, until it has made one net turn, forward or backward. How often is the turn forward, and how long does each kind take?

Split the history in two. At first the machine wanders out and comes back to its starting state, any number of times. Then it leaves for the last time and goes round. The wandering is the same whichever way the turn ends. The final passage forward, read backwards in time, is a final passage backward. It visits the same states and waits the same times in them, and each step is replaced by its reverse. By (9.2) the two passages differ in probability by the factor $e^{A}$, and the waiting times don't come into it. Let $f_{+}(t)$ and $f_{-}(t)$ be the probabilities, per unit time, that the turn is completed at time $t$ in one direction or the other. Then for every $t$

$$
\frac{f_+(t)}{f_-(t)} = e^{A} \qquad\qquad\text{(9.3)}
$$

**A turn against the drive takes no longer than a turn with it. It is only rarer.** Both directions have the same distribution of times, down to the last detail. This is the result of Qian and Xie.

A machine is therefore two independent things. One is a **coin**, which decides the direction of each turn and falls forward or backward with probability

$$
p_\pm= \frac{e^{\pm A/2}}{2\thinspace\cosh(A/2)} \qquad\qquad\text{(9.4)}
$$

The other is a **clock**, which decides when the turn is complete and knows nothing of the coin. The bias of the coin depends on the drive alone and is set by the bath. The molecule has a say only in the clock.

![Figure 9.2](figures/clock-and-coin.png)

**Figure 9.2.** Left: three machines with the same mean time per turn and drives of 0, 1 and $4\thinspace kT$. Right: how long the turns take, for a drive of $2\thinspace kT$. Curves are exact and points are 200,000 simulated turns. The two curves differ by the factor $e^{2}$ at every time.

If a chance event of a given kind is made faster in both directions, as every catalyst must do, the clock runs faster and the coin stays as it was. That an enzyme can't choose which way a reaction goes is a statement about the coin.

## 9.3 The symmetry of the count

Let the machine run for a time $t$, counting from a moment when it is in the starting state, and let $n$ be the number of net turns it has completed. For a given number of turns of either kind, the clock contributes the same factor to every sequence of directions. Hence, at all times and without approximation,

$$
\frac{P(n,t)}{P(-n,t)} = e^{\thinspace nA} \qquad\qquad\text{(9.5)}
$$

This is the fluctuation theorem in its most familiar form. In Part One it was not available. A gain and a loss of equal size could not be compared there, because a growing lump is no longer the same after a step (Problem 3.1). A machine is the same after a turn, so for machines the familiar form holds.

The form that growth does obey holds here as well. Weight each history by $e^{-\chi\sigma}$, where $\sigma= nA$ is what it has dissipated in its turns. Let $\Lambda(\chi)$ be the rate at which the weighted total grows. It is an eigenvalue of the rates of the ring, with the step that closes the ring weighted by $e^{\mp\chi A}$. In the determinant that fixes the eigenvalues, $\chi$ can enter only through products that go right round. There are two of these, $\Pi_{+}$ and $\Pi_{-}$, so that

$$
Q(\Lambda) = \Pi_+e^{-\chi A} + \Pi_-e^{\chi A} = 2\sqrt{\Pi_+\Pi_-}\thinspace\cosh\negthinspace\big[A(\chi-\tfrac12)\big] \qquad\qquad\text{(9.6)}
$$

where $Q$ is a polynomial of degree $N$ that doesn't contain $\chi$. The coin is on the right of this equation and the clock is on the left. The right side is unchanged when $\chi$ is replaced by $1 - \chi$. Hence so is $\Lambda$:

$$
\Lambda(\chi) = \Lambda(1-\chi), \qquad\Lambda(0) = 0 \qquad\qquad\text{(9.7)}
$$

The first of these is the law found for dividing cells, letter for letter. The second is the difference between the two. For a cell $\Lambda(0)$ is $\lambda$, the growth rate. A machine doesn't multiply, and its growth rate is zero.

The polynomial also says what the clock does. If a machine may be lost at any moment, at the rate $\gamma$, the chance that it completes a turn first is $Q(0)/Q(\gamma)$. For small $\gamma$ this is $1 - \gamma\tau$, where $\tau$ is the mean time of a turn.

## 9.4 The rate of turning

The slope of $\Lambda$ at $\chi= 0$ gives the mean rate of dissipation, which is $A$ times the number of net turns per unit time, $J$. From (9.6),

$$
J = \frac{\Pi_+ - \Pi_-}{\Sigma} = \frac{\tanh(A/2)}{\tau}, \qquad\Sigma = Q'(0) \qquad\qquad\text{(9.8)}
$$

$\Sigma$ is a sum of $N^{2}$ products of $N - 1$ rates. Each product is a way of leading every state into one of them without closing the ring. The numerator is the coin's. All the detail of the mechanism is in the denominator.

Now let $S$ enter the ring at one step and $P$ at another. The rate of binding is proportional to the concentration $c_{S}$ or $c_{P}$. If the other steps don't involve them, $\Sigma$ is linear in each, and if the binding of one excludes the other it has no term in their product. Then (9.8) can only take the form

$$
J = \frac{k_S\thinspace c_S/K_S \ -\  k_P\thinspace c_P/K_P}{1 + c_S/K_S + c_P/K_P} \qquad\qquad\text{(9.9)}
$$

This is the equation of Michaelis and Menten, with the reverse reaction kept. The number of states in the ring has disappeared. It affects only the four constants, and these aren't independent. $J$ must vanish at equilibrium, where $c_{P}/c_{S}$ is the equilibrium constant $K_{\mathrm{eq}}$, so

$$
\frac{k_S\thinspace K_P}{k_P\thinspace K_S} = K_{\rm eq} \qquad\qquad\text{(9.10)}
$$

This is Haldane's relation. The right side has nothing to do with the enzyme. Evolution may change any three of the constants, and the fourth follows.

With (9.10), the rate separates into three factors:

$$
J = k_S \ \times\  \frac{c_S/K_S}{1 + c_S/K_S + c_P/K_P} \ \times\  \big(1-e^{-A}\big) \qquad\qquad\text{(9.11)}
$$

They are the greatest speed, the extent to which substrate fills the machines, and the excess of forward turns over backward ones. The last is the factor that stood in front of the rate of building in the least cell. It is 63% for a drive of $1\thinspace kT$, 95% for $3\thinspace kT$ and 99.3% for $5\thinspace kT$. **The first few $kT$ buy nearly all the speed that can be bought.** Near equilibrium $J$ is proportional to $A$, and an enzyme passes many molecules both ways for each one it gains.

## 9.5 A good clock must be paid for

Two machines with the same $J$ may differ in how evenly they turn. Let the variance of $n$ grow as $FJt$. For events that come at random $F$ is one, and for a perfect clock with no backward turns it is zero. Let $c^{2}$ be the variance of the time of one turn, divided by the square of its mean. The coin and the clock each contribute:

$$
F = \coth\thinspace\frac A2 - (1-c^2)\thinspace\tanh\thinspace\frac A2 \qquad\qquad\text{(9.12)}
$$

The drive limits the evenness. For a ring of $N$ states,

$$
F \ \ge\  \frac1N\thinspace\coth\thinspace\frac{A}{2N} \ \ge\  \frac2A \qquad\qquad\text{(9.13)}
$$

The first bound is reached when all steps are alike. When the drive is strong it becomes $F \ge1/N$, so that a machine more regular than $1/N$ has more than $N$ states. In this way the unevenness of its turning shows states that can't be seen. When the number of states is large only the drive is left, and $F$ can't be less than $2/A$.

The count $n$ over a long time has the relative error $\varepsilon$, with $\varepsilon^{2} = F/n$. By (9.13), the free energy spent on a count obeys

$$
n\thinspace A \ \ge\  \frac{2}{\varepsilon^2} \qquad\qquad\text{(9.14)}
$$

**Precision has a price, and the price doesn't depend on the mechanism.** An error of one per cent costs at least $20{,}000\thinspace kT$.

The figure looks absurd until one sees what it pays for. It is the sum over the whole count and not the cost of a turn. Events that come at random must be counted 10,000 times to reach one per cent, because the error falls only as $1/\sqrt{n}$. A machine of many steps, driven by ATP at $18\thinspace kT$ a turn, is more even than chance and can do it in about 1,100 turns. To a cell this is cheap. A bacterium spends some $10^{10}$ ATP on each division, about ten million times as much.

Near equilibrium there is no good clock at all. From (9.12) and (9.13), $c^{2}$ is then at least $\tfrac23$, however many states the machine has.

## 9.6 Sharing out the push

What can a molecule do to turn faster? It can't alter $A$. It can alter where along the ring $A$ is spent. Let $x_{i}$ be the free energy dissipated at step $i$, so that the $x_{i}$ add up to $A$, and let $p_{i}$ be the share of its time that the machine spends in state $i$. Each step passes the same net flow, $J = k_{i}^{+}p_{i}(1 - e^{-x_{i}})$. The shares $p_{i}$ add up to one, so

$$
\frac1J = \sum_i \frac{1}{k_i^+\thinspace\big(1-e^{-x_i}\big)}, \qquad\sum_i x_i = A \qquad\qquad\text{(9.15)}
$$

Suppose the forward rates are already as great as they can be, limited for instance by diffusion, and only the depths of the states can still be changed. The depths move push from one step to another. The turning is fastest when

$$
\sinh\thinspace\frac{x_i}{2} \ \propto\  \frac{1}{\sqrt{k_i^+}}, \qquad\text{and for small } A \qquad J = \frac{A}{\big(\sum_i 1/\sqrt{k_i^+}\big)^2} \qquad\qquad\text{(9.16)}
$$

**The slowest step should be given the most push.** A deep state spoils this. It makes the step into it steep and the step out of it shallow, and the machine spends its time in the hole. To grip well and to let go are two demands on one energy, a theme of Chapter 10.

The sum of inverse square roots has been met before. The best rate of building of the least cell was $(1/\sqrt{p} + 1/\sqrt{k})^{-2}$, where matter was shared between membrane and machines. The likeness is exact for a chain of enzymes that hold their substrates. Let enzyme $i$ be present in the amount $E_{i}$ and dissipate $x_{i}$. The flux through the chain is $j = E_{i}k_{i}(1 - e^{-x_{i}})$ for each $i$, and if the total $E$ is fixed, $E/j$ is given by the right side of (9.15). **An enzyme shares its time among its states as a cell shares its protein among its enzymes, and both solve the same equation.**

## 9.7 What else a drive can buy

A machine need not make or move anything to be of use. Let a protein have two forms, 1 and 2. An enzyme present in the amount a takes it from 1 to 2 with rate $ak_{1}$ and back with rate $ak_{1}'$. A second enzyme, in the amount $b$, takes it from 2 to 1 with rate $bk_{2}$ and back with rate $bk_{2}'$. In cells the first commonly puts a phosphate on, taken from ATP, and the second takes it off again. The protein goes round a ring of two states, and what matters is not how often it turns but where it stands. The ratio of the two forms is

$$
R = \frac{a\thinspace k_1 + b\thinspace k_2'}{a\thinspace k_1' + b\thinspace k_2} \qquad\qquad\text{(9.17)}
$$

As $a$ is raised from nothing to a great excess, $R$ goes from $k_{2}'/k_{2}$ to $k_{1}/k_{1}'$. Divide the second by the first:

$$
\frac{R_{\max}}{R_{\min}} = \frac{k_1k_2}{k_1'k_2'} = e^{A}, \qquad\frac{\partial\thinspace\ln\thinspace R}{\partial\thinspace\ln\thinspace a} \ \le\  \tanh\thinspace\frac A4 \qquad\qquad\text{(9.18)}
$$

**The range of the switch is the exponential of the drive.** At equilibrium the range is one. The enzymes may be present in any amounts and the protein won't take notice, because catalysts don't move an equilibrium. With a drive the ratio of the forms reports the amount of an enzyme, and the cell can use it as a signal.

Nothing is accomplished in the ordinary sense. The phosphate goes on and comes off, and free energy is dissipated at the rate $JA$ for as long as the switch is kept ready. A cell that stands still was found in Part One to spend its food in the same way. The purpose of the expense is to hold matter where equilibrium would not have it.

## 9.8 What a turn is worth

So far the return of the machine has served as well as the growth of the cell. Now to where the likeness ends.

A cell has prospects. In the equation $Ln = \lambda n$ the left eigenvector $v$ says how many descendants each state will leave, and it differs from state to state. For a machine, probability is conserved, the columns of $L$ add up to zero, and the left eigenvector with eigenvalue zero is

$$
v = (1, 1, \dots, 1) \qquad\qquad\text{(9.19)}
$$

**To the machine, no state is better than another.** Nor does it matter to the machine whether it turns quickly, slowly or backwards. A cell that grows faster becomes more numerous, whereas an enzyme that turns faster doesn't. There is nothing within the molecule from which a purpose could be read. A theory of machines that looks for one there will not find it.

The worth comes from the cell. Let $V(z)$ be the prospects of a cell with contents $z$, as in Chapter 1, and let $u$ be the worth of one turn: the worth $\partial V/\partial z$ of the products, less that of the substrates. A cell with one more machine gains $J$ turns per unit time, for as long as the machine stays. It leaves by breaking, at the rate $d$, and by dilution, at the rate $\lambda$. Since $\nabla V$ is the left eigenvector of the growing state,

$$
(\lambda+ d)\thinspace\frac{\partial V}{\partial z_E} = J\thinspace u \qquad\qquad\text{(9.20)}
$$

where $E$ stands for the machine, which is assumed to act on its own step only and to take up negligible room. **A machine is worth what its turns are worth, summed over its stay.** The number of these turns is $J/(\lambda+ d)$, and it must repay what the machine cost to make.

Two ledgers are kept for each turn. The bath gives up $A$, which is positive in the direction of turning whatever is made. The cell receives $u$, which may have either sign. A turn that wastes a needed substance costs the bath the same as one that builds. The first ledger is physics and can be drawn up for the molecule by itself. **The second exists only when the molecule is in a cell.**

Multiply (9.20) by the amount of the machine, $z_{E}$. The product $z_{E}\thinspace J u$ is the control of its step over growth, in the sense of Chapter 5. If $C$ is its share of the control,

$$
C = \frac{\lambda+ d}{\lambda}\ z_E\frac{\partial V}{\partial z_E} \qquad\qquad\text{(9.21)}
$$

For machines that last, $d = 0$, and the share of control is equal to the share of the cell's worth that the machine holds.

This suggests how to question a large molecule. How it works has as many answers as it has atoms. What one turn does, what the turn costs the bath and what it is worth to the cell have one answer each.

## 9.9 Where the return is not perfect

The symmetry of (9.1) is as good as the return, and it can fail in several ways.

*More than one cycle.* If the states form a network and not a ring, there are several independent ways of coming back, each with its own count and its own drive. The theorem (9.5) becomes, at long times,

$$
\frac{P(n_1, n_2, \dots)}{P(-n_1, -n_2, \dots)} \ \sim\  e^{\thinspace n_1A_1 + n_2A_2 + \dots} \qquad\qquad\text{(9.22)}
$$

Only the sum in the exponent must be positive on average. One cycle can be made to run backwards by another. Pumps and motors do this, and they are the subject of Chapter 10. Equation (9.3) still holds for each cycle by itself, if a turn is counted whenever the machine closes that cycle, and other loops closed on the way are struck out.

*Memory.* A molecule may change slowly into another form that turns at another speed, or be damaged by its own work. Then it isn't the same after a turn, unless the slow form is counted as part of the state. A state is what must be known to give the rates, here as in Part One.

*Loss.* The machine is made, stays for a time and is lost. The chance that it is lost in the middle of a turn is about $(\lambda+ d)\tau$, which is of order $10^{-5}$ for a typical enzyme. Over one turn the return is almost perfect. Over a generation it isn't a return at all, since the machine has a life of its own, in which it is folded, used and broken.

*The bath.* A machine changes its bath, and only the flows through the cell restore it. The drive $A$ is held because the cell grows. **When a cell dies its drives run down to zero one after another, and its enzymes, all still perfect, turn as often one way as the other.**

## 9.10 Cell and machine

**Table 9.1.** Cell and machine compared.

|  | Cell | Machine |
| --- | --- | --- |
| Returns to itself | Enlarged | Single, with its bath changed |
| Symmetry | A shift in time is a change of scale | A shift by one turn is a fall $A$ in the free energy of the bath |
| Leading eigenvalue | $\lambda$ | 0 |
| Right eigenvector | The population, or the contents | The share of time in each state |
| Left eigenvector | Prospects | 1 for every state |
| Fluctuation theorem | For counts of descendants | For counts of turns, also in the form (9.5) |
| Second law, per return | Food worth at least one new cell | $A \ge0$ in the direction of turning |
| Worth | Its own descendants | What its turns bring the cell |

The questions of Part One can be put to a machine too:

**Table 9.2.** The questions, put to a machine.

| Question | Answer in this chapter |
| --- | --- |
| What grows? | Not the machine. The count of its turns does, at the rate (9.8) |
| What dissipates? | Each turn, by $A$ |
| What decays? | The machine as a whole, at the rate $d$ |
| What crosses the boundary? | Substrate and product, between the bath and the machine's grip |
| What could kill it? | Breaking. Loss of the drive only brings it to rest |
| What is inherited? | Nothing, by the machine itself. Its design is inherited by the cell, as a sequence |

## 9.11 Magnitudes

**Table 9.3.** Magnitudes for the cycle.

| Quantity | Size |
| --- | --- |
| Turns of a typical enzyme at its greatest speed | about 10 per second |
| Turns of carbonic anhydrase | $6 \times10^{5}$ per second |
| Mean stay of a lasting machine in a cell dividing once an hour, $1/\lambda$ | 5,200 s |
| Turns of the typical enzyme in its stay | up to $5 \times10^{4}$ |
| Drive from ATP, *E. coli* growing without oxygen | 46.5 kJ/mol, or $18\thinspace kT$ |
| Chance that a turn driven by it goes backward | $1.5 \times10^{-8}$ |
| Range of a switch driven by it, $e^{A}$ | $7 \times10^{7}$ |
| Time for a ribosome to add as many amino acids as it contains | about 8 minutes |

At ten turns a second, an enzyme driven by ATP would go backward once in some eleven weeks. Most of metabolism isn't driven so hard. In the breakdown of glucose, over the stretch of steps from its first phosphate ester to pyruvate, the total is some $18\thinspace kT$. In several organisms the step catalysed by phosphofructokinase takes between 5 and $10\thinspace kT$ and that by pyruvate kinase between 1.5 and 4. The isomerase of the triose phosphates works closest to equilibrium. Such an enzyme makes many turns backward, and (9.3) could be seen in it.

## Problems

**9.1 Two states.** An enzyme is either empty or occupied. An empty one becomes occupied by binding $S$, at the rate $k_{1}c_{S}$, or by binding $P$, at the rate $k_{2}'c_{P}$. An occupied one becomes empty by releasing $S$, at the rate $k_{1}'$, or $P$, at the rate $k_{2}$. Find the share of its time that it is occupied, and from it the net rate $J$ at which $P$ is made. Read off the four constants of (9.9) and check (9.10).

**9.2 Losing ground.** Treat a machine as the coin of (9.4): each turn is forward with probability $p_{+}$ or backward with probability $p_{-}$, whatever came before. Show that it is ever one turn behind its starting point with probability $e^{-A}$, and ever $m$ turns behind with probability $e^{-mA}$. Find the mean of its greatest retreat, and show that the free energy given back to the bath in that retreat, $A$ for each turn, is on average less than one $kT$.

**9.3 Counting hidden states.** In each turn a machine passes through $N$ steps in a fixed order. No step is ever reversed, and step $i$ takes a random time with mean $1/k_{i}$ and variance $1/k_{i}^{2}$, independently of the others. Then $F = c^{2}$. Show that $F \ge1/N$, with equality when all the rates are equal. An enzyme of this kind is found to have $F = 0.22$. At least how many steps does it have?

**9.4 An hourglass.** A cell measures a time by counting the turns of a machine whose drive is $A = 18$, that of ATP. The count is to have a relative error of 1%. Use (9.14) to find the least number of turns. How many are needed if the machine is a ring of three states, for which (9.13) gives a stronger bound on $F$?

**9.5 A machine that makes itself.** A machine is built of $m$ units. Each of its turns adds one unit to a new machine of the same kind, so a turn is worth $1/m$ of a machine. Units come from food, which has no worth of its own. Show from (9.20) that $\lambda+ d = J/m$. How many copies of itself does a machine make during its mean stay, $1/(\lambda+ d)$? How many does it make before it breaks, if dilution is left out and the stay is $1/d$?

## Notes

The chapter assumes that the bath of the machine is held and dilute, that machines are independent, and, except in Section 9.9, that the states form a single ring.

- The theory of cycles in the steady state is due to T. L. Hill. Its development into a thermodynamics of single molecules and open systems is largely Qian's. His [review of cycle kinetics and motors](https://scilit.com/publications/3bc4864adc3911d88ae21e23f062cfa8) proposes the driven cycle as a paradigm for the physics of living matter.
- Equation (9.3), and (9.5) with its equality for averages, are from [Qian and Xie](https://arxiv.org/abs/cond-mat/0507659). [Ge](https://ar5iv.arxiv.org/html/0904.2255) treats the ring of $n$ steps. "Coin" and "clock" are words of this chapter for their result. The extension of (9.3) to each of several cycles is due to [Jia, Jiang and Qian](https://arxiv.org/pdf/1407.1263).
- That the ratio of forward to backward flux is $e^{A}$ is discussed by Beard and Qian. [Noor and co-workers](https://pmc.ncbi.nlm.nih.gov/articles/PMC3930492/) use it to find where pathways are short of drive.
- The two bounds of (9.13) were conjectured by Barato and Seifert. The second was proved by Gingrich and co-workers, and the first by [Pietzonka, Barato and Seifert](https://arxiv.org/pdf/1605.07542). They are quoted here and not derived. The special case of Problem 9.3 is elementary.
- The separation (9.11), and the sharing of protein along a pathway with this factor in it, are treated by [Noor and co-workers](https://arxiv.org/pdf/1604.00167). For a pathway of saturated enzymes, the best shares, with both limits, are in [a study of unbranched pathways](https://pmc.ncbi.nlm.nih.gov/articles/PMC10853694/). For the steps of a single machine, with other assumptions about which rates can change, the question is treated by [Brown and Sivak](https://arxiv.org/pdf/1703.05283). Control theory has been [applied to one enzyme](https://pubmed.ncbi.nlm.nih.gov/7947961/) as well. That the two problems of sharing are one equation follows at once, but it was not found stated in a short search. No claim of priority is made.
- That the drive limits the sensitivity of the switch of Section 9.7 was shown by [Qian](https://arxiv.org/abs/physics/0207049). The bound $\tanh(A/4)$ is from [Owen, Gingrich and Horowitz](https://arxiv.org/pdf/1905.07449). Here the two enzymes are taken to be unsaturated.
- The result of Problem 9.2 belongs to a general law for the lowest value reached by the entropy production, due to [Neri, Roldán and Jülicher](https://ar5iv.labs.arxiv.org/html/1604.04159).
- Turnover numbers: [median of all enzymes](https://bionumbers.hms.harvard.edu/bionumber.aspx?id=111411), [carbonic anhydrase](https://bionumbers.hms.harvard.edu/bionumber.aspx?id=105086). The [drive from ATP](https://bionumbers.hms.harvard.edu/bionumber.aspx?id=101964) is from Tran and Unden. The free energies in the breakdown of glucose are from [Park and co-workers](https://pmc.ncbi.nlm.nih.gov/articles/PMC4912430). $kT$ is taken at 37 °C. A ribosome of *E. coli* has [7,459 amino acids](https://bionumbers.hms.harvard.edu/bionumber.aspx?id=101175), and the time assumes 15 added per second, as in Chapter 1.
- Equations (9.3), (9.6), (9.8), (9.12) and (9.13) were tested on 2,000 random rings of two to six states, (9.15) on 300 more, (9.16) on one ring of three states at three drives, and (9.18) on 300 random switches. Equations (9.20) and (9.21) were tested on a growing cell with five kinds of content and a reversible enzyme.

## Solutions

**9.1 Two states.** Let $p$ be the share of its time that the enzyme is occupied. In the steady state it is filled as often as it is emptied:

$$
(1-p)\thinspace(k_1c_S + k_2'c_P) = p\thinspace(k_1' + k_2), \qquad p = \frac{k_1c_S + k_2'c_P}{k_1c_S + k_2'c_P + k_1' + k_2}
$$

$P$ is released at the rate $k_{2}p$ and taken up again at the rate $k_{2}'c_{P}(1 - p)$. The difference is $J$. Two of the products cancel, and

$$
J = \frac{k_1k_2\thinspace c_S - k_1'k_2'\thinspace c_P}{k_1c_S + k_2'c_P + k_1' + k_2}
$$

This is (9.8), with $\Pi_{+}$ and $\Pi_{-}$ above and $\Sigma$ below. Divide above and below by $k_{1}' + k_{2}$ and compare with (9.9):

$$
k_S = k_2, \qquad K_S = \frac{k_1'+k_2}{k_1}, \qquad k_P = k_1', \qquad K_P = \frac{k_1'+k_2}{k_2'}
$$

Hence $k_{S}\thinspace K_{P}/(k_{P}\thinspace K_{S}) = k_{1}k_{2}/(k_{1}'k_{2}')$, which is the value of $c_{P}/c_{S}$ at which $J$ vanishes, as (9.10) requires. Neither greatest speed is a property of binding. Each is the rate at which the enzyme lets go.

**9.2 Losing ground.** Only the coin matters. Let $r$ be the probability of ever being one turn behind. Either the first turn is backward, or it is forward and the machine must then lose two turns, one after the other:

$$
r = p_- + p_+\thinspace r^2, \qquad(r-1)(p_+\thinspace r - p_-) = 0
$$

For $A > 0$ the root wanted is $r = p_{-}/p_{+} = e^{-A}$. To fall $m$ behind, the machine must fall one behind $m$ times in succession, with probability $e^{-mA}$. The mean of the greatest retreat $M$ is the sum of these over $m \ge1$:

$$
\langle M\rangle= \frac{1}{e^{A}-1}
$$

It is Planck's formula for the mean number of quanta in an oscillator, since both are the mean of a whole number whose probability falls by the same factor at each step. The free energy returned to the bath at the lowest point is on average $A/(e^{A} - 1)$, which is less than one for every $A > 0$ and approaches one as $A$ goes to zero. **On average no machine ever gives back more than one $kT$, however long it runs.**

The equation for $r$ is the one for the dying out of a line of cells, in Problem 2.1.

**9.3 Counting hidden states.** All turns are forward, so (9.12) gives $F = c^{2}$. The time of a turn is a sum of $N$ independent waiting times, with means $1/k_{i}$ and variances $1/k_{i}^{2}$. Therefore

$$
F = \frac{\sum_i 1/k_i^2}{\big(\sum_i 1/k_i\big)^2} \ \ge\  \frac1N
$$

since the mean of the squares of $N$ numbers is not less than the square of their mean. They are equal only when all the $k_{i}$ are. If $F = 0.22$, then $N \ge1/0.22 = 4.5$, and the enzyme passes through at least five states in a turn. It may have more. By (9.13) it also needs a drive of at least 2/0.22, about $9\thinspace kT$.

**9.4 An hourglass.** By (9.14) with $\varepsilon= 0.01$ the count costs at least $20{,}000\thinspace kT$. At $18\thinspace kT$ per turn this is about 1,100 turns. To come near this the machine needs many states: at $N = 18$ the first bound of (9.13) gives $F = 0.120$, against $2/A = 0.111$. With three states $F$ is at least

$$
\tfrac13\thinspace\coth\thinspace3 = 0.335
$$

and $n = F/\varepsilon^{2}$ is about 3,350 turns, or $60{,}000\thinspace kT$. Either cost is small. A bacterium uses some $10^{10}$ ATP to make a cell. For most purposes, then, precision in timing is limited by the design of the machine and not by its fuel.

**9.5 A machine that makes itself.** Let $w$ be the worth of one machine, $\partial V/\partial z_{E}$. A turn adds one of the $m$ units of a new machine. Food is supplied by the bath and has no worth of its own, and if unfinished machines are completed quickly, each unit added is worth $w/m$. With $u = w/m$, (9.20) gives

$$
(\lambda+ d)\thinspace w = J\thinspace\frac{w}{m}, \qquad\lambda+ d = \frac Jm
$$

The worth itself cancels. During its mean stay $1/(\lambda+ d)$ the machine makes $J/(m(\lambda+ d))$ copies, which is exactly one. This holds at every growth rate, since the stay includes dilution. The number $ℛ$ of Part One counts the copies made before breaking, with dilution left out. It is $J/(md) = 1 + \lambda/d$, in agreement with equation (1.7). For a ribosome, counting only its amino acids, $J/m$ is one per 8.3 minutes. Since $\lambda$ can't exceed it, no cell with such ribosomes can double in less than $8.3\thinspace\ln\thinspace2$, or 5.7 minutes, whatever else it does.


# 10. Machines

A growing cell returns to itself enlarged. A machine returns to itself unchanged, and what it leaves behind is work done. Chapter 9 followed one cycle of one machine. This one asks what a molecule can do with several cycles: join one flow to another, choose, hold and let go. It then asks how firmly such a molecule should be built. **A machine is held together, and holds other things, only as firmly as the times it has to keep allow.** Free energies are in units of $kT$, and $w$ is the free energy given to the load.

## 10.1 What cancels

A machine takes part in a process and is not used up by it. After each turn it is back in the state it started from. Its own free energy has then returned to its first value, and

$$
\ln\thinspace\frac{\text{forward turns}}{\text{backward turns}} = A - w \qquad\qquad\text{(10.1)}
$$

where $A$ is the free energy that the fuel gives up in a turn and $w$ is the free energy that the load gains. Nothing in (10.1) belongs to the machine. Its shape, the strength of its fold and the firmness of its grip have all cancelled.

**A machine can’t pay for anything with itself.** It is no source of free energy, only a path for it. What its own energies do decide is where it spends its time. The whole art of building machines lies in that, and so does the rest of this chapter.

## 10.2 Two flows

The Second Law allows fuel to be burned beside a load without lifting it. For a load to rise, the two must be made to happen together.

Consider a machine that can bind both. Among its states there are three kinds of cycle. In the first, one unit of fuel is burned and one unit of load is raised. In the second, fuel is burned and nothing is raised. In the third, load runs down and nothing is made. Let $C$, $F$ and $S$ be the net rates of these turns, with $S$ counted downhill. The flows of fuel and load are

$$
J_f = C + F, \qquad J_l = C - S \qquad\qquad\text{(10.2)}
$$

and the free energy dissipated is what the fuel gives less what the load gains:

$$
D = J_f\thinspace A - J_l\thinspace w = C\thinspace(A - w) + F\thinspace A + S\thinspace w \ \ge\  0 \qquad\qquad\text{(10.3)}
$$

Only the first cycle is wanted. The other two are downhill for any load between 0 and $A$, so they will run if they can, and no free energy needs to be spent to make them. **Coupling is a matter of what a machine refuses to do.** It consists in steps that are absent, or too slow to count.

The refusal is never complete, since every barrier is finite. Load the machine until $J_{l} = 0$. If $S$ isn’t zero, $C$ must equal it, and the machine goes on burning fuel to hold still. This is stall. It comes at a load below $A$, and it is not equilibrium. In a small example with $A = 10$, a slip whose barrier is $3\thinspace kT$ above the others brings stall down to 7.9. At $6\thinspace kT$ above it is 9.7, and at $9\thinspace kT$ it is 9.98. Each $kT$ of refusal is worth a factor of $e$.

When $F = S = 0$ the coupling is tight. Stall is then an equilibrium, at $w = A$. Loaded beyond it, the machine runs backwards and makes fuel.

## 10.3 Load and speed

How heavy a load should a tight machine carry? If it is too light, the free energy is wasted. If it is too heavy, nothing moves.

Let one step limit the rate, and let it be the step on which the load is moved. Raising the load slows the forward rate and hastens the backward one. How the two share it depends on how far the load has been moved when the barrier is reached. Call this fraction $\theta$:

$$
J = k\thinspace\big[e^{-\theta w} - e^{-A + (1-\theta)w}\big] \qquad\qquad\text{(10.4)}
$$

The ratio of the two terms is $e^{A - w}$ for every $\theta$, as (10.1) requires. Thermodynamics is indifferent to $\theta$, but the power $Jw$ is not. If $\theta= 0$ the load is met only after the barrier has been passed, and the forward rate doesn’t feel it. Power is then greatest where

$$
A - w = \ln(1 + w) \qquad\qquad\text{(10.5)}
$$

**A machine working at its greatest power need waste only a logarithm.** For $A = 20$ the best load is 17.1, and 2.9 is lost.

For larger $\theta$, when $\theta A$ is large, the best load is

$$
w \simeq\frac{1}{\theta} \qquad\qquad\text{(10.6)}
$$

however large $A$ is. A machine that must climb the whole load to reach its barrier delivers most power when it carries $1\thinspace kT$. The other 19 are lost. To carry a heavy load quickly, a machine must move first and take up the load afterwards. Thermal motion does the moving, and the fuel sees to it that the motion isn’t undone.

Near equilibrium none of this matters. The best load is then $A/2$ for every $\theta$.

## 10.4 The change of grip

A pump binds its load on one side of a membrane, where the concentration is $c_{o}$, and releases it on the other, where it is $c_{i}$. Raising one particle costs $w = \ln(c_{i}/c_{o})$. Let the machine have two shapes. In the first its site faces out and binds with dissociation constant $K_{1}$. In the second it faces in and binds with $K_{2}$. The **change of grip** is

$$
\Delta\varepsilon= \ln\thinspace\frac{K_2}{K_1} \qquad\qquad\text{(10.7)}
$$

A turn has two binding steps, one on each side, and two changes of shape, one with the load and one without. Add up what each pair gives:

$$
\text{both binding steps:}\ \  \ln\thinspace\frac{c_o}{K_1} + \ln\thinspace\frac{K_2}{c_i} = \Delta\varepsilon- w, \qquad\text{both changes of shape:}\ \  A - \Delta\varepsilon\qquad\qquad\text{(10.8)}
$$

The sum is $A - w$, as it must be. The grip has cancelled from the total but not from its parts. If neither pair is to run uphill,

$$
w \ <\  \Delta\varepsilon\ <\  A \qquad\qquad\text{(10.9)}
$$

**The change of grip lies between the load and the fuel.** The load is never pushed. It is held tightly where it is scarce and loosely where it is plentiful, and it comes and goes by itself. The fuel is spent on changing the hand. Outside the range (10.9) a pump may still turn, but it has to wait for chance to carry it over the uphill part.

## 10.5 Holding and letting go

Many machines can’t afford a change of grip, and hold with the same strength throughout. Let something arrive and bind at the rate $a$, be worked on at the rate $k$, and be released at the rate $r$. A grip of $\varepsilon$ slows release:

$$
r = r_0\thinspace e^{-\varepsilon} \qquad\qquad\text{(10.10)}
$$

Release is wanted after the work and unwanted before it, but the grip can’t tell which is which. The mean time for a completed turn is

$$
\frac1J = \frac1a + \frac1k + \frac{r}{a k} + \frac1r \qquad\qquad\text{(10.11)}
$$

The third term is time lost to letting go too soon, the fourth to letting go too late. Together they are least when

$$
r = \sqrt{a\thinspace k}, \qquad\frac{1}{J} = \Big(\frac{1}{\sqrt a} + \frac{1}{\sqrt k}\Big)^2 \qquad\qquad\text{(10.12)}
$$

**The best grip lets go at the geometric mean of the rate of arrival and the rate of work.** A machine that held as firmly as it could would stay stuck to its first customer.

![Figure 10.1](figures/grip-and-stability.png)

**Figure 10.1.** Left: turnover against grip. If arrival and work are equally fast, the best grip is well defined, and half the machine’s speed is lost to its compromise. If one of them is the bottleneck, the optimum is a broad plateau. Right: the amount of a machine that a growing cell holds, against the stability of its fold, for a one-hour doubling and folding at $10^{3}$ per second. The curves are labelled with the time an open chain survives.

The optimum is not sharp. Away from it, the last two terms of (10.11) grow as the hyperbolic cosine of the error. When $a$ and $k$ differ by a factor of 100, any grip within a range of $5\thinspace kT$ gives at least half the best turnover. For a factor of $10^{4}$ the range is $9\thinspace kT$ (Figure 10.1, left). There is a window, with little to choose inside it and an exponential loss on either side.

## 10.6 Choosing

Some machines do nothing but choose: one sequence among many, one letter out of four, one of two shapes. Picking one of $M$ equally likely states reduces the entropy of the machine by $\ln\thinspace M$. The surroundings must gain at least as much, so

$$
\sigma\ \ge\  \ln\thinspace M \qquad\qquad\text{(10.13)}
$$

which is $\ln\thinspace2$ for each bit. How near can a real machine come, when thermal motion blurs its states?

Let the machine have $m$ independent moving parts, each with one coordinate and one momentum. Thermal motion gives them the energy $N = m$ in all. In the space of these $2m$ variables, a state is not a point but a ball, whose squared radius is proportional to $N$. If the machine is primed with an energy $P$, which it dissipates in choosing, all its states lie in a ball whose squared radius is proportional to $P + N$. The number of small balls that fit into the large one is at most the ratio of their volumes, and its logarithm is

$$
\ln\thinspace M \ \le\  m\thinspace\ln\Big(1 + \frac PN\Big) \qquad\qquad\text{(10.14)}
$$

This is Schneider’s **machine capacity**. It is Shannon’s formula for a noisy channel, with molecular parts in place of independent signals. In units of the bound (10.13), the efficiency of the choice is at most

$$
\eta= \frac{\ln(1+\rho)}{\rho}, \qquad\rho= \frac PN \qquad\qquad\text{(10.15)}
$$

It approaches one only when $\rho$ is small. But then the balls overlap: the state before the choice and the state after can’t be told apart. For the two to be distinct the energy must exceed the noise, $\rho> 1$. **A machine that can tell its own two states apart chooses with an efficiency of at most $\ln\thinspace2$, or 69%.** Schneider found values near this for proteins that bind DNA and for the pigment of the eye.

Choosing and letting go are opposed. What a machine dissipates on binding must be found again on release, or waited for. A machine that chooses 12 bits can’t hold more loosely than $8.3\thinspace kT$, and by (10.15) it holds with 12.

## 10.7 The life of a machine

A protein is made as an open chain and works only when folded. What the fold does for the work is little: it holds a few parts in the right places. The same function can be carried by many folds, and by an enormous number of sequences in each. What a sequence must specify is the subject of Chapters 11 and 12. Here the question is how strong a fold should be.

By Section 10.1 the fold can’t help to drive the machine. It cancels from every turn. It belongs to a larger cycle, which the chain goes through once: it is made, it folds, it works, and it is taken apart. **The turn is the cycle of the machine’s work, and folding is part of the cycle of its life.**

Let the chain fold at the rate $k_{f}$ and open at the rate $k_{u}$. Its stability is

$$
\Delta G = \ln\thinspace\frac{k_f}{k_u} \qquad\qquad\text{(10.16)}
$$

**Stability is the logarithm of a ratio of two times**, that of staying folded to that of folding. It says nothing about either alone.

Let chains be made at the rate $h$, and let an open chain be destroyed at the rate $d$. A folded chain is safe. Growth dilutes both at the rate $\lambda$. In steady growth the folded amount $z$ is

$$
z = \frac{h\thinspace k_f/Q}{\lambda+ k_u\thinspace(d+\lambda)/Q}, \qquad Q = k_f + d + \lambda\qquad\qquad\text{(10.17)}
$$

When folding is much faster than either loss, and the fold is favoured, this is simply

$$
z = \frac{h}{\lambda+ d\thinspace e^{-\Delta G}} \qquad\qquad\text{(10.18)}
$$

If the cell didn’t grow, $z$ would increase as $e^{\Delta G}$, and a stable enough protein would fill the cell. Growth puts an end to this. **No fold, however stable, lets a cell hold more than $h/\lambda$.** The most that stability can do is to make a chain last until it is diluted, and by then the cell has had to make another in any case.

## 10.8 Three times

What is asked of a fold can now be written down. Every demand sets $k_{u}$ against some rate that matters, and by (10.16) every demand has the same form.

*It must last.* The amount held is half of the most possible when

$$
\Delta G_1 = \ln\thinspace\frac d\lambda\qquad\qquad\text{(10.19)}
$$

Below this the cell makes chains to destroy them. Above it, the fraction lost falls by a factor of $e$ for each further $kT$.

*It need not outlast the cell.* A fold opens less than once in the time $1/\lambda$ if

$$
\Delta G > \Delta G_2 = \ln\thinspace\frac{k_f}\lambda\qquad\qquad\text{(10.20)}
$$

From here on the fate of open chains is of no consequence, because there are none. **Beyond $\Delta G_{2}$ growth is blind to stability.** For a one-hour doubling and folding at rates between 1 and $10^{4}$ per second, $\Delta G_{2}$ lies between 8.6 and $17.8\thinspace kT$, or 5 and 10.5 kcal/mol. The stabilities of most natural proteins are between 5 and 10.

*It may have to open.* Some machines let go of what they hold by coming apart, wholly or in part, and folding again. If this happens at every turn, and $J$ turns are needed per unit time, then

$$
\Delta G < \ln\thinspace\frac{k_f}J \qquad\qquad\text{(10.21)}
$$

Such a machine passes through the open state $J/\lambda$ times in its life, and each time it is destroyed with the chance $d/k_{f}$. It survives its own work only if

$$
k_f \ >\  \frac{J\thinspace d}\lambda\qquad\qquad\text{(10.22)}
$$

**A fold has to be fast, not deep.** Depth is no protection to a machine that must open, but speed is. With one turn a second, and an open chain lasting a minute, a cell that doubles in an hour needs folding at 90 per second or faster.

These are windows, as the grip was. Between $\Delta G_{1}$ and the upper limit little depends on the exact stability, and outside there is an exponential penalty.

## 10.9 Undoing

What is made must sometimes be unmade: a protein that is no longer wanted, a copy that must leave its template, a wrong pair. If the fold is weak this happens by itself, in the time $1/k_{u}$. If it is strong, the cell must help.

Let a machine pull on the fold and supply the free energy $u$ while it opens. The opening and its reverse are now in the ratio $e^{u - \Delta G}$. The reverse is folding against the pull, which is no faster than folding freely. So opening proceeds at the rate $k_{f}\thinspace e^{u - \Delta G}$ at best, and to have it done at the rate $r$ takes

$$
u \ \ge\  \Delta G - \ln\thinspace\frac{k_f}{r} \qquad\qquad\text{(10.23)}
$$

**The price of undoing is the stability in excess of what time would undo for nothing.** For removal within a generation, $r = \lambda$, it is the stability beyond $\Delta G_{2}$. The same $kT$ that no longer protects the machine is the first that has to be paid for.

The free energy gained when the chain folded is of no help here. It went to the bath as heat, long before.

A single event can’t draw on more than one unit of fuel. So a structure that has to be undone in one step must satisfy

$$
\Delta G < A + \ln\thinspace\frac{k_f}{r} \qquad\qquad\text{(10.24)}
$$

With $A = 20$, $k_{f} = 10^{3}$ per second and an hour to wait, this is $35\thinspace kT$, or 21 kcal/mol. Anything deeper has to be taken apart piece by piece, each piece within the reach of one unit of fuel. **What is held by many weak bonds can always be undone, and what is held by one strong bond may not be.** Double helices are opened one pair at a time.

Proteins have been designed with stabilities of 60 kcal/mol, or $100\thinspace kT$. Nothing in the chemistry of proteins forbids it. But to a cell such a protein is no better than one of 10 kcal/mol, by (10.18). It never opens, by (10.16). And no single event can remove it, by (10.24). **Marginal stability is not a defect of natural proteins. It is what a living state asks of its parts.** A part must be easy to replace, because everything in a growing cell is replaced.

How sequences come to have such stabilities, by selection against too much, by the drift of mutations towards too little, or by both, is taken up in Chapter 12.

## 10.10 What machines answer

**Table 10.1.** The questions, put to machines at work.

| Question | Answer in this chapter |
| --- | --- |
| What grows? | Nothing in the machine. It returns to itself each turn, and the cell makes more of it |
| What dissipates? | Each turn, $A - w$. Every slip, the whole of $A$ or of $w$, (10.3) |
| What decays? | The fold, at the rate $k_{u}$, and with it the chain |
| What crosses? | The load, held tightly on one side and loosely on the other, (10.9) |
| What could kill it? | Opening more often than it can fold again in time, (10.22) |
| What is inherited? | The machines present at division, and the list from which the rest are made |

## 10.11 Magnitudes

ATP in a cell gives up about $20\thinspace kT$.

**Table 10.2.** What machines lift, out of the 20 $kT$ of ATP.

| Machine | Load per turn | Remark |
| --- | --- | --- |
| Kinesin, a motor that walks | $13.6\thinspace kT$ at a stall force of 7 pN | One step of 8 nm for each ATP |
| Calcium pump of muscle | $13.8\thinspace kT$ | Two ions for each ATP, raised about a thousandfold. By (10.9) its grip on each must weaken at least a thousandfold and at most about $e^{10}$, or 22,000 |
| EcoRI, which finds one site of 6 letters | A choice of 12 bits, or $8.3\thinspace kT$ | It dissipates $12\thinspace kT$, an efficiency of 69% |

A chain of 300 units costs some 1,200 ATP to make, or $24{,}000\thinspace kT$. Its fold is worth 10 or 15. In the budget of the cell, the fold is nothing. It matters because it has to be paid in one place, at one time.

How far real machines are from the bound (10.23) can be seen from ClpXP, a machine that pulls proteins apart. For a stable domain of titin it burns 500 to 600 ATP on the unfolding alone. Most of its pulls fail. Each is an attempt with one unit of fuel, and it succeeds when a thermal fluctuation meets it halfway.

## Problems

**10.1 The myosin motor.** Myosin walks along an actin filament in steps of length $L$. Each step forward burns one ATP, and each step backward makes one. A force $F$ pulls against the walk. It slows the forward steps and hastens the backward ones, so that their rates are $\alpha= \alpha_{0}e^{-F\delta/kT}$ and $\gamma= \gamma_{0}e^{F(L-\delta)/kT}$, where $\delta$ is the distance the motor has moved when it reaches the barrier. (a) Find the force $F_{m}$ at which the motor stands still, and show that it doesn’t depend on $\delta$. (b) Find the velocity as a function of $F/F_{m}$ for $\delta= L$ and for $\delta= 0$. Which motor keeps its speed better under load?

**10.2 Loose coupling.** A machine that slips a little has, near equilibrium, the flows $J_{f} = ℒ(A - qw)$ of fuel and $J_{l} = ℒ(qA - w)$ of load, where $q$ lies between 0 and 1 and measures how tightly the two are coupled. At what load does the lifting stop? Write the efficiency $J_{l}\thinspace w/(J_{f}\thinspace A)$ in terms of $x = w/A$, and show that at its greatest it equals $x^{2}$. What is it for $q = 0.9$?

**10.3 How many at once.** A pump that never slips raises $n$ ions in each turn, from the concentration $c_{o}$ to $c_{i}$. What is the greatest ratio $c_{i}/c_{o}$ it can hold, and by how much must its grip on each ion change? With $A = 20$, how many ions can be raised a thousandfold in one turn?

**10.4 A sticky product.** In Section 10.5 the machine held what arrives and what leaves with the same grip. Let it now lose its substrate at the rate $r$ and release its product at the faster rate $re^{\eta}$, with arrival at the rate $a$ and work at the rate $k$ as before. Write $1/J$ as in (10.11), and find the best $r$. What limits $\eta$?

**10.5 Slow lives.** By how much do the limits $\Delta G_{1}$ and $\Delta G_{2}$ of Section 10.8 change if a cell divides once a day and not once an hour? A spore doesn’t divide at all. What stability do its proteins need, if they fold at $10^{3}$ per second and are to open less than once a year?

**10.6 Blunt choice.** A machine with $m$ moving parts chooses one letter out of four, and spends on it the least energy $P$ that (10.14) allows. How many parts has it if $P$ is just equal to the thermal energy of the parts, so that $\rho= 1$? Show that with more parts $P$ falls towards $\ln\thinspace4$, and say what is lost.

## Notes

The machine is a single molecule in a held bath, with every step reversible. Rates of work in Section 10.5 are taken as one-way for simplicity, which supposes a strong drive. In Section 10.7 an open chain either folds or is destroyed. Clumping and helpers of folding are left out, and so is damage to folded chains.

- The theory of coupled cycles is T. L. Hill’s. The treatment of a motor as a biased step with a load shared between forward and backward rates follows [Qian (1997)](https://pubmed.ncbi.nlm.nih.gov/17029900), [its continuation (2000)](https://pubmed.ncbi.nlm.nih.gov/10631478/) and [his paper on muscle (2008)](https://cdn.techscience.press/files/mcb/2008/v5n2/mcb.2008.005.107.pdf), on which Problem 10.1 is based. The rates, the force $F_{m}$ and the case $\delta= L$ agree with the 2008 paper, which also treats $\delta= L/2$. The case $\delta= 0$ is added here.
- That an early barrier favours both power and efficiency was shown by [Schmiedl and Seifert](https://arxiv.org/abs/0801.3743). Equations (10.5) and (10.6) are simple limits of the same model.
- That a pump works by changing its affinity is an old idea, developed for the calcium pump by Jencks and others. Its cycle is reviewed by [Inesi and Tadini-Buoninsegni](https://pmc.ncbi.nlm.nih.gov/articles/PMC3972395). The thousandfold gradient is from [Tran and co-workers](https://pmc.ncbi.nlm.nih.gov/articles/PMC2717298).
- An optimum between binding too weakly and too strongly is known in catalysis as Sabatier’s principle.
- Section 10.6 follows Schneider’s theory of molecular machines, [parts I](https://doi.org/10.1016/s0022-5193(05)80466-7) [and II](https://doi.org/10.1016/s0022-5193(05)80467-9), and [his account of the 70% efficiency](https://pmc.ncbi.nlm.nih.gov/articles/PMC2952855), where the numbers for EcoRI and for rhodopsin (66%) are given. The derivation of (10.14) counts volumes only. That the bound can be approached is Shannon’s theorem.
- Sections 10.7 to 10.9 build on [Brisendine and Koder (2016)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4856154), “Fast, cheap and out of control”. That paper argued from the great stability of designed proteins that natural ones are held to marginal stability by selection as well as by drift. It gave three reasons, the amounts held, the time to open and the cost of removal. Equation (10.18) without growth is its relation for the amount of protein, and the figures of 5 to 10 and 60 kcal/mol are quoted there.
- Balances of making, folding and destroying proteins have been used by [Bershtein and co-workers](https://pmc.ncbi.nlm.nih.gov/articles/PMC3545112) to explain the growth of mutant bacteria, and by [Kepp and Dasmeh](https://pmc.ncbi.nlm.nih.gov/articles/PMC3938754) to derive a selection for stability from the cost of turnover. The limits (10.20) to (10.24), with growth as the clock, were not found in this form in a short search. No claim of priority is made.
- Too much stability has been seen to do harm. In the enzyme adenylate kinase it [strengthens inhibition by the substrate and lowers fitness](https://pmc.ncbi.nlm.nih.gov/articles/PMC6561296).
- The stall force of kinesin, 7 to 8 pN, is from [Shen and Zhang](https://pmc.ncbi.nlm.nih.gov/articles/PMC9117889). The cost of unfolding titin is from [work on ClpXP](https://pmc.ncbi.nlm.nih.gov/articles/PMC547888). [Single-molecule experiments](https://pmc.ncbi.nlm.nih.gov/articles/PMC3108460) suggest that most attempts fail. The energy of ATP, four ATP for each unit of chain, and the range of folding rates are the usual round figures.
- Equations (10.1), (10.3) and (10.8) were tested on random machines, (10.11) and (10.17) on random rates, and (10.17) also by following 40,000 single chains. Figure 10.1 is computed.

## Solutions

**10.1 The myosin motor.** (a) The motor stands still when $\alpha= \gamma$, that is, when $F_{m}L = kT\thinspace\ln(\alpha_{0}/\gamma_{0})$. Without load the ratio of forward to backward steps is fixed by the fuel, so

$$
F_m L = kT\thinspace\ln\thinspace\frac{\alpha_0}{\gamma_0} = \Delta\mu_0 + kT\thinspace\ln\thinspace\frac{[\text{ATP}]}{[\text{ADP}][\text{P}_ i]}
$$

with $\Delta\mu_{0}$ the value at unit concentrations. The barrier has dropped out. The force at rest is a matter of thermodynamics alone, and rises with the logarithm of the ATP. At chemical equilibrium it is zero.

(b) The velocity is $v = L(\alpha- \gamma)$. Write $f = F/F_{m}$ and $c = \gamma_{0}/\alpha_{0} = e^{-F_{m}L/kT}$, which is small when the fuel is strong. In units of the velocity without load,

$$
\frac{v}{v_0} = \frac{c^{f} - c}{1-c} \ \  (\delta= L), \qquad\frac{v}{v_0} = \frac{1 - c^{\thinspace1-f}}{1-c} \ \  (\delta= 0)
$$

The first falls off exponentially, and most of the speed is gone long before the motor stands still. The second stays near one until the load is close to $F_{m}$, and then drops sharply. The two motors have the same fuel, the same step and the same force at rest. They differ only in where the barrier lies. The one that meets its load after the barrier keeps its speed better. This is the model of Section 10.3 with $\theta= \delta/L$. For $F_{m}L = 10\thinspace kT$ the greatest power comes at a load of $7.8\thinspace kT$ for $\delta= 0$, and of $1.0\thinspace kT$ for $\delta= L$.

A muscle that holds a weight without moving it still burns ATP. The motor of this problem would not, since it burns only when it steps. A real one must also have the second kind of cycle of Section 10.2, in which fuel is burned and nothing is raised.

**10.2 Loose coupling.** Let $x = w/A$. The efficiency is

$$
\eta= \frac{J_l\thinspace w}{J_f\thinspace A} = \frac{x\thinspace(q - x)}{1 - qx}
$$

The lifting stops at $w = qA$, that is, at $x = q$, and there the efficiency is zero, as it is at $x = 0$. Setting the derivative to zero gives $qx^{2} - 2x + q = 0$, so $x = (1 - \sqrt{1 - q^{2}})/q$. The same condition can be written $q - x = x(1 - qx)$, and the efficiency is then $x^{2}$ itself. For $q = 0.9$ the best $x$ is 0.63 and the efficiency is 39%. A coupling that is nine tenths perfect loses more than half of the work.

**10.3 How many at once.** Raising $n$ ions costs $n\thinspace\ln(c_{i}/c_{o})$, which can’t exceed $A$. The greatest ratio is $e^{A/n}$. By (10.9), applied to all $n$ together, the grip on each ion must change by at least $\ln(c_{i}/c_{o})$ and by at most $A/n$. A thousandfold is $6.9\thinspace kT$ for each ion, so that $A = 20$ suffices for two and falls just short of three, which need 20.7. A pump may be built for many ions or for a steep gradient, but not for both.

**10.4 A sticky product.** Let $r$ be the rate of losing substrate and $re^{\eta}$ that of releasing product. Then

$$
\frac1J = \frac1a + \frac1k + \frac{r}{ak} + \frac{e^{-\eta}}{r}
$$

The last two terms are least when $r = \sqrt{ak e^{-\eta}}$, and then

$$
\frac1J = \frac1a + \frac1k + \frac{2\thinspace e^{-\eta/2}}{\sqrt{ak}}
$$

The time lost to the compromise falls as $e^{-\eta/2}$, and for large $\eta$ only arrival and work remain. The looser grip has to be paid for in the step that does the work. Bound substrate turns into bound product, and if the product is held more weakly by $\eta$, this step gives up less free energy by $\eta$. The step must still run forward, so $\eta$ can’t exceed the free energy that the bound reaction would have given with equal grips. A machine that spends its drive on loosening its grip is doing within one turn what the pump of Section 10.4 does with its two shapes.

**10.5 Slow lives.** Both limits contain $-\ln\thinspace\lambda$. If $\lambda$ is 24 times smaller, both rise by $\ln\thinspace24 = 3.2\thinspace kT$, or 1.9 kcal/mol. The window moves up and keeps its width, $\ln(k_{f}/d)$. In a spore nothing is diluted and nothing is made. A protein that folds at $10^{3}$ per second opens less than once a year if

$$
\Delta G > \ln\big(10^3 \times3.2\times10^7\big) = 24
$$

in units of $kT$, or about 14 kcal/mol. The longer a cell means to stand still, the more firmly its parts must be built. By (10.23) they will also cost more to clear away when it wakes, unless there is time to wait.

**10.6 Blunt choice.** One letter out of four is $\ln\thinspace4$. With $\rho= 1$, (10.14) gives $m\thinspace\ln\thinspace2 \ge\ln\thinspace4$, so $m = 2$. The machine then dissipates $P = N = m = 2\thinspace kT$, against the bound $\ln\thinspace4 = 1.39$. With $m$ parts, $\ln\thinspace4 = m\thinspace\ln(1 + \rho)$, and the energy is

$$
P = m\thinspace\rho= m\thinspace\big(4^{1/m} - 1\big)
$$

which falls towards $\ln\thinspace4$ as $m$ grows. For $m = 10$ it is 1.49. But $\rho$ is then 0.15, and the energy put into the choice is lost in the noise of ten moving parts. The states before and after the choice overlap, and the machine can’t be relied on to stay chosen. Cheapness is bought with blurring.


# 11. Sequences

A machine is a folded chain, and what makes it this machine and not another is the order of its letters. This chapter asks how much of that order a function needs, and what it costs to keep. The amount depends on what the sequence is compared with. What the sequence can do depends only on what its surroundings can tell apart. **And what is hard to find is dear to keep.**

Information is in nats unless bits are named, and free energy in units of $kT$. The rent on information is that of Chapter 8.

## 11.1 The share of sequences that will do

Let $s$ be a sequence of $n$ letters from an alphabet of $m$. There are $m^{n}$ of them. The chain is joined in the same way whatever it says, so the chemistry of the chain prefers none of them, and a question about sequences is a question about counting.

To count, we need to say how common each sequence is before anything has been selected. Call this the reference, $q(s)$. If letters are joined at random from a bath in which letter $a$ has the share $q_{a}$, then

$$
q(s) = \prod_{i=1}^{n} q_{s_i} \qquad\qquad\text{(11.1)}
$$

Equal shares, $q_{a} = 1/m$, are a special case.

Now name a function: to bind a given molecule at least so tightly, or to speed a given reaction at least so much. Let $W$ be the set of sequences that can do it. The information the function needs is

$$
I = -\ln\thinspace q(W), \qquad q(W) = \sum_{s\in W} q(s) \qquad\qquad\text{(11.2)}
$$

The share $q(W)$ is the designability of the function. It counts sequences by what they do, not by how they fold. The same reaction can be carried on many folds, and all of them belong to $W$.

Two things follow at once. Information belongs to a function and not to a sequence, for a sequence that does two things has two values of $I$. And letters that may be anything cost nothing. Lengthen the chain by letters that don’t matter, and the number of working sequences grows by the same factor as the number of all sequences.

## 11.2 The reference is a choice

Equation (11.2) contains $q$, and $q$ was chosen by whoever asked. Take a function that needs glycine at five given places. If all twenty amino acids are taken as equally common, it needs $5\thinspace\ln\thinspace20 = 15$ nats. If glycine makes up half of the bath, it needs $5\thinspace\ln\thinspace2 = 3.5$. The sequence is the same in both cases.

**What you take as the reference decides how much information you see.** For a cloud of sequences with shares $p(s)$, the information relative to $q$ is $I_{q} = \Sigma p\thinspace\ln(p/q)$, and between two references it differs by

$$
I_{q}[p] - I_{q'}[p] = \sum_s p(s)\thinspace\ln\thinspace\frac{q'(s)}{q(s)} \qquad\qquad\text{(11.3)}
$$

This has the form of a mean energy in an outside field. Changing the reference is like changing the zero of a potential. One may weight the letters equally, or by their abundance, or by their free energy of formation. Each answers a different question, and none is wrong.

It may seem then that information is in the eye of the observer. It would be, if observers were all there was.

## 11.3 What the environment can tell apart

Put the cloud in an environment, and let sequence $s$ leave $w(s)$ copies. Afterwards the shares are

$$
p'(s) = p(s)\thinspace\frac{w(s)}{\bar w}, \qquad\bar w = \sum_s p(s)\thinspace w(s) \qquad\qquad\text{(11.4)}
$$

No reference appears. An observer’s zero has no effect on what happens, here as elsewhere in physics.

The environment does not read letters. It meets a molecule that folds so well, binds so tightly and works so fast. Call the list of all such properties $\xi(s)$. Two sequences with the same $\xi$ leave the same number of copies, however different their letters. So $w$ depends on $s$ only through $\xi$, and the change that selection makes is

$$
\sum_s p'(s)\thinspace\ln\thinspace\frac{p'(s)}{p(s)} \ =\  \sum_\xi P'(\xi)\thinspace\ln\thinspace\frac{P'(\xi)}{P(\xi)} \qquad\qquad\text{(11.5)}
$$

where $P(\xi)$ is the share of the cloud with properties $\xi$. The left side is the information written into the sequences. The right side knows nothing of sequences. **An environment can write into a sequence only what it can tell apart.**

The same holds when the environment is noisy. Let it respond to $s$ with $y$, perhaps with errors, and let the sequence survive or not according to $y$. If a share $f$ of all sequences survives, then

$$
f\thinspace\sum_s p'\ln\thinspace\frac{p'}{p} \ \le\  I(s;\text{fate}) \ \le\  I(s;y) \qquad\qquad\text{(11.6)}
$$

The first step drops what is learned from the dead. The second says that no processing of $y$ can add to what $y$ holds about $s$. What is gained for each sequence tried is at most the mutual information between the sequence and the response of its environment. Since a fate is one of two, it is also at most one bit.

This is the information that does something. It is defined by two things in the world, the sequence and its surroundings, and no one’s choice enters it. A sequence that is rich in information against some reference, in surroundings that respond to none of it, is noise.

It also says what a landscape is. We shall picture function as a height above the space of sequences. The height is not a property of the sequences alone. **The landscape is a statement about what the environment can and can’t tell apart.** Wherever it is flat, the environment is blind.

## 11.4 The first distinction

Suppose an environment can make a single distinction among the letters: this group, or the rest. Which one tells it most? If the group makes up the share $x$ of the letters, the answer to one such question is worth

$$
H(x) = -x\thinspace\ln\thinspace x - (1-x)\thinspace\ln(1-x) \qquad\qquad\text{(11.7)}
$$

This is greatest when the split is even.

Take the amino acids that form without life. Those that take the least free energy to form are the most common, and by this rule glycine makes up about half: 51% of the ten that are found, with alanine next at 25%. There are 511 ways to split ten kinds in two. The one that tells most is glycine against all the others, at 0.9996 bits out of a possible 1 (Figure 11.1). The best splits after it all have glycine nearly alone on one side.

![Figure 11.1](figures/glycine.png)

**Figure 11.1.** What is told by one question, “is it this amino acid or not?”, when the ten are weighted by abundance and when they are taken as equally common.

If letters are weighted in this way, a model of early cells is led almost inescapably to a first code of one bit, $G$ or $X$: glycine, or anything else. With all letters taken as equal, nothing singles out glycine. But this is no triumph of one reference over another. In a world that is nearly half one thing, whether or not something is that thing is the most there is to be learned from one question. The reference that matters is the one the surroundings supply.

## 11.5 The landscape as a density of states

A working sequence was so far one above some threshold. The threshold is ours. What the world supplies is the whole distribution: the share $\Omega(\xi)$ of the reference with each value of $\xi$. It is a density of states, with sequences as the states.

Let $\xi$ be a single number, the larger the better, such as a binding energy in $kT$. The information needed to reach $\xi$ or better is

$$
I(\xi) = -\ln\thinspace\int_\xi^\infty\Omega(\xi')\thinspace d\xi', \qquad\beta(\xi) = \frac{dI}{d\xi} \qquad\qquad\text{(11.8)}
$$

The slope $\beta$ is the price of improvement, in nats for each $kT$. It stands to information as the inverse temperature stands to entropy.

*Refinements add.* To do $A$ and then, among the sequences that do $A$, to do $B$ as well, takes

$$
I(A\text{ and }B) = I(A) + I(B\thinspace|\thinspace A) \qquad\qquad\text{(11.9)}
$$

A refinement is a share within a share. Any function, however elaborate, can be laid out as a tree of such conditions, and the information it needs is the sum along one path.

*Improvement grows dear.* If $\xi$ is a sum of many small contributions from the letters, with total variance $V$ over the reference, $\Omega$ is close to a Gaussian about its mean. Measured from there, and for functions neither common nor extreme,

$$
I \approx\frac{\xi^2}{2V}, \qquad\beta\approx\frac{\xi}{V}, \qquad\xi\approx\sqrt{2VI} \qquad\qquad\text{(11.10)}
$$

Function grows only as the square root of information. The first improvements are cheap and the later ones are not. It ends where the best letter stands at every place.

*Most of what works, barely works.* Above any threshold $\Omega$ falls off nearly as $e^{-\beta\xi}$. A working sequence taken at random therefore exceeds the threshold by about

$$
\langle\xi\rangle- \xi_0 \approx\frac1\beta\qquad\qquad\text{(11.11)}
$$

This can be measured. RNA molecules that bind GTP need about 10 more bits for each tenfold in affinity. That is 6.9 nats for $2.3\thinspace kT$, so $\beta= 3$. Of all RNAs that bind as well as some standard, the typical one is better by a third of a $kT$.

## 11.6 Measuring it

No one can count $W$. But it can be caught between two bounds, and both come from sequences in hand.

*From above, by design.* Draw sequences by some rule $P$, and let the share $x$ of them work. The working ones follow $P$ restricted to $W$. No distribution confined to $W$ has less information than $-\ln\thinspace q(W)$, so

$$
I \ \le\  \ln\thinspace\frac1x + \Big\langle\ln\thinspace\frac{P(s)}{q(s)}\Big\rangle_{\text{working}} \qquad\qquad\text{(11.12)}
$$

The last term is the information in the rule itself. A sound rule for design is therefore a measurement. Bundles of four helices that bind heme can be made in this way. Five places in each helix of 26 are fixed, and the others need only be oily or not in the right pattern. This leaves some $10^{60}$ sequences of 104 letters out of $10^{135}$, or 250 bits, against the 450 it would take to fix them all. If only one design in a hundred worked, it would add 7 bits. The heme binders of every other fold can only lower the figure.

*From below, by comparison.* Take a fair sample of working sequences and ask of each place separately how far its letters depart from the reference. If the letters of the reference are independent, then

$$
\sum_{i=1}^n \sum_a p_i(a)\thinspace\ln\thinspace\frac{p_i(a)}{q_a} \ \le\  I \qquad\qquad\text{(11.13)}
$$

What is missed is whatever the letters do in concert. The sample must be fair. Sequences taken from living things share ancestors as well as functions, and may seem to need more than they do.

*From what is asked.* The information needed is sometimes known beforehand. Let a protein have to find $\gamma$ places in a genome of $G$. By chance alone, a pattern of information $I$ occurs at $Ge^{-I}$ places. The true ones can be told from the false only if these are no more than $\gamma$:

$$
I \ \approx\  \ln\thinspace\frac{G}{\gamma} \qquad\qquad\text{(11.14)}
$$

The left side is measured from the letters of the sites, by (11.13). The right side is measured by counting, and it contains no letters at all. Schneider found that the two agree for many proteins. The sites that mark the end of an intron in human genes carry 9.4 bits, and 9.7 are needed to find them. Here the surroundings are the genome, and it is they who set how much must be told apart. In a genome twice as long, the same protein would need sites with one bit more.

## 11.7 Finding

Let $N$ sequences be drawn from the reference, afresh each time. The chance that at least one of them works is

$$
1-(1-e^{-I})^N \ \approx\  1-\exp(-N e^{-I}) \qquad\qquad\text{(11.15)}
$$

It is near one if $\ln\thinspace N$ exceeds $I$ and near zero if it falls short. The size of the space, $m^{n}$, has dropped out. **That the space of sequences is too large to be searched is true and beside the point.** What matters is the share of it that will do. The vastness is even a help: it leaves room for a large share to be a tiny one, so that many functions can each have many sequences.

Here $q$ is the reference the supply provides. In one experiment $6 \times10^{12}$ proteins were made with 80 letters in random order, and four kinds that bind ATP came out. The estimate is one in $10^{11}$, or 25 nats. The library held 29. The space had $10^{104}$ sequences, and no one had to look at them.

*In steps.* If a function can be reached through parts that are each worth having, and each is kept once found, the tries add up as $\Sigma\thinspace\exp(I_{k})$ where at a single stroke they would be $\exp(\Sigma I_{k})$. The information is the same, but the number of sequences needed is not. This is what keeping does for finding, and keeping has its price.

## 11.8 Tolerance

How often does a single change do no harm? Take letters equally common, and let $\nu$ be the share of all single changes that leave a working sequence working, averaged over $W$. Then

$$
\nu\ \le\  1 - \frac{I}{n\thinspace\ln\thinspace m} \qquad\qquad\text{(11.16)}
$$

The proof is short. Draw $s$ at random from $W$. Its entropy, $n\thinspace\ln\thinspace m - I$, is at least the sum over places of the entropy of one letter when all others are given. If $k_{i}$ letters are allowed at place $i$, given the others, that entropy is the mean of $\ln\thinspace k_{i}$. And since the logarithm is concave, $\ln\thinspace k$ is at least $(k - 1)\thinspace\ln\thinspace m/(m - 1)$ for $k$ between 1 and $m$. The sum of the $k_{i} - 1$ is the number of harmless changes, and (11.16) follows.

At one end stands a function that only one sequence can do. It has the greatest information and no tolerance. At the other end is one that every sequence can do. In between, **what is specified cannot also be free.** A sequence that must hold much information for its length is brittle, however cleverly the working sequences are arranged.

## 11.9 Keeping

A sequence that is copied is miscopied. Let each letter, at each copying, be redrawn from the bath with the small chance $\kappa$. It may come out the same, so that with equal letters the chance of a wrong one is $\varepsilon= \kappa(1 - 1/m)$. Left to itself, copying turns every cloud into the reference $q$. **Physics has a reference of its own: the one that errors lead to.**

Selection holds the cloud against this, and pays the rent $\rho$. Time is counted here in turns, so $\rho$ is the rent per turn, written $r$ in Part One. By equation (8.6), if $a(s)$ is the share of ancestors that had sequence $s$, and $f = \sqrt{a/q}$,

$$
\rho= \tfrac12\sum_{s,t} q_s\thinspace k_{ts}\thinspace\big(f_s - f_t\big)^2 \qquad\qquad\text{(11.17)}
$$

where $k_{ts}$ is the chance per turn that $s$ is miscopied as $t$. This is a kinetic energy. It is small if $f$ changes little from each sequence to its neighbours. But a cloud with much information is confined to a small part of the space, and there $f$ must fall to zero over a short way. The two demands conflict, as they do for a particle in a box, and there is a theorem that says by how much. It is the logarithmic Sobolev inequality, and for sequences it reads

$$
\rho\ \ge\  \kappa\thinspace\alpha\thinspace  \sum_s a_s\thinspace\ln\thinspace\frac{a_s}{q_s}, \qquad\alpha= \frac{1-2q_{\min}}{\ln(1/q_{\min}-1)} \qquad\qquad\text{(11.18)}
$$

Here $q_{\mathrm{min}}$ is the share of the rarest letter, and $\alpha= \tfrac12$ for two equal letters. The length doesn’t appear. If only working sequences leave lasting lines, the sum is at least $I$. So

$$
\rho\ \ge\  \kappa\thinspace\alpha\thinspace I \qquad\qquad\text{(11.19)}
$$

**Every nat a function needs costs at least $\kappa\alpha$ per turn, whatever the function and however its sequences are arranged.** For four equal letters the rent is at least $0.61\thinspace\varepsilon I$, and for twenty $0.32\thinspace\varepsilon I$. If every letter is essential, it is $\varepsilon I/\ln\thinspace m$, which is $0.72\thinspace\varepsilon I$ and $0.33\thinspace\varepsilon I$. Tolerance, neutral paths, and crowding into the safest corner can save a little of that, and no more (Figure 11.2).

![Figure 11.2](figures/rent-floor.png)

**Figure 11.2.** The rent of functions of six letters from an alphabet of four, computed exactly for rare errors, against the information they need. Each point is one set of working sequences. The line is (11.19).

So finding and keeping are not two unrelated prices. The first is paid once and goes as $e^{I}$ in sequences tried. The second is paid at every turn and is at least proportional to $I$. Whatever is rare enough to be hard to find has so many ways out that it is dear to keep.

The rent per turn can’t exceed $\ln\thinspace M - \lambda\langle\tau\rangle$, where each working sequence leaves $M$ copies. Hence

$$
I \ \le\  \frac{\ln\thinspace M-\lambda\langle\tau\rangle}{\kappa\thinspace\alpha} \qquad\qquad\text{(11.20)}
$$

Eigen’s limit was a limit on the length of a message, or on the number of its essential letters. Here it is a limit on function. **With a given accuracy there are things that no sequence can be kept doing, long or short.**

## 11.10 What sequences answer

**Table 11.1.** The questions, put to sequences.

| Question | Answer in this chapter |
| --- | --- |
| What grows? | The number of copies, by the factor $M$ each turn |
| What dissipates? | Copying, which costs the same whatever the sequence says |
| What decays? | Information, towards the reference that errors lead to |
| What crosses? | Mutual information, from the environment into the sequence, (11.6) |
| What could kill it? | Needing more information than the accuracy of copying can hold, (11.20) |
| What is inherited? | The sequence, whole. What it is worth is not in it, but in the surroundings |

## 11.11 Magnitudes

**Table 11.2.** What some functions need, and the least they cost to keep.

| Function | Information in bits | Lowest rent, in units of $\varepsilon$ |
| --- | --- | --- |
| Finding an acceptor site in human genes | 9.4 | 4.0 |
| Binding GTP at 0.9 µM, by RNA | 32.5 | 13.7 |
| Binding ATP, by a protein of 80 letters | 37 | 8.1 |
| Binding GTP at 9 nM, by RNA | 65 | 27 |
| Binding heme in a bundle of 104 letters | at most about 250 | 56 |

With two copies a turn and no growth to spare, the rent can be at most $\ln\thinspace2$. The heme binder, if it needs its 250 bits, can then be kept only if fewer than one letter in 80 is miscopied. The tightest RNA in the table needs fewer than one in 40.

The RNA that copies RNA, of Chapter 8, gets one letter in 17 wrong. With two copies a turn, no function that needs more than 27 bits could be kept by it. (Errors this common call for the floor given in the Notes, which is a little above $\kappa\alpha$.) The weakest binder of GTP listed here is already beyond it. With a thousand copies a turn the limit is 267 bits. For *E. coli*, which errs twice in $10^{10}$ letters, it is some 7 billion, about 800 times what its genome can hold.

## Problems

**11.1 Two references.** A function needs glycine at five given places, and anything elsewhere. Find $I$ for twenty equally common amino acids, and for a bath with 51% glycine and 25% alanine. Now let the environment be unable to tell glycine from alanine, so that either will do. What is $I$ in each case?

**11.2 A pattern.** At each of $n$ places, $k$ of the $m$ equally common letters will do, independently of the other places. Find $I$, the share $\nu$ of harmless changes, and the rent when errors are rare. For which $k$ is (11.16) an equality? Which $k$ gives the least rent for each nat?

**11.3 Sites in a genome.** A protein must find 50 places in a genome of 4.6 million base pairs, and may bind in either direction at each. How many bits does it need? How many places must be fully fixed, if the four letters are equally common? What if there were only one such place?

**11.4 One stroke or two.** A function needs 20 nats. A pool makes a million new sequences each day. How many days does it take to find the function in one stroke? How many if it can be found in two steps of 10 nats, the first of which is worth keeping by itself?

**11.5 A blurred eye.** One sequence in a million works. An environment always keeps a working sequence, but also keeps each of the others with the chance 1/10. By how much does one round raise the share of working sequences? How many rounds does it take until half of them work? How much information is gained in a round, and what limits it?

**11.6 The limit of a function.** A function needs 100 bits. For four equally common letters, use (11.20) to find the greatest error for which it can be kept, with two copies a turn and with a hundred, when the cells just hold their number. Would a longer or a more tolerant sequence help?

## Notes

Sequences have a fixed length. Copying errors replace single letters, independently at each place, and insertions and losses of letters are left out. The rent assumes large numbers, as in Part One. What small numbers change is the subject of Chapter 12.

- **Designability.** Equation (11.2) for a fold, the count of $10^{60}$ sequences for the heme binder and the 250 bits are from [Brisendine and Koder (2016)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4856154), “Fast, cheap and out of control”. So are the arguments that function and not fold is what should be counted, that the size of the space is no obstacle to finding, and that a structure with a single sequence has no tolerance. Szostak and Hazen call the same quantity functional information. That (11.12) is an upper bound, once the share of failures is counted, is added here.
- **The environment.** That information in a sequence is information about its environment has been argued by Adami and others. Equation (11.5) is the chain rule for relative entropy, and (11.6) the data processing inequality.
- **Glycine.** The shares are computed from Table 1 of [Higgs and Pudritz](https://arxiv.org/pdf/0904.0402), who showed that the amounts found in meteorites and in experiments follow the free energy of formation. The code of one bit, $G$ or $X$, appeared in unpublished simulations of early cells that used such abundances. All 511 splits were compared for Section 11.4.
- **Density of states.** The use of a temperature for sequences goes back to Berg and von Hippel for binding sites and to Shakhnovich and Gutin for the design of proteins. The 10 bits for each tenfold in affinity are from [Carothers and others](https://pmc.ncbi.nlm.nih.gov/articles/PMC5042360), who give an uncertainty of 5. The information and affinities in Section 11.11 are from the same paper. The laying out of a function as a tree of conditions, and the reading of the landscape as a density of states relative to an abundance, are due to J. Brisendine.
- **Binding sites.** Equation (11.14) is Schneider’s, as are the numbers for acceptor sites: see [Evolution of biological information](https://pmc.ncbi.nlm.nih.gov/articles/PMC102656). His $R_{\mathrm{sequence}}$ is the left side of (11.13) with a correction for small samples, and his $R_{\mathrm{frequency}}$ is (11.14).
- **Random proteins.** The library is that of [Keefe and Szostak](https://pmc.ncbi.nlm.nih.gov/articles/PMC4476321).
- **Tolerance.** The bound (11.16) is known. [Mohanty and others](https://www.biorxiv.org/content/10.1101/2023.03.11.532236v1.full) give a sharper form. For unequal letters the argument gives a mean number of harmful places, when each is redrawn once, of at least $I(1 - q_{\mathrm{min}})/\ln(1/q_{\mathrm{min}})$. Sequences that are being copied gather where tolerance is higher than the average, and may exceed (11.16). They can’t escape (11.19).
- **The floor under the rent.** For the inequality (11.18) and its constant see [Diaconis and Saloff-Coste](https://projecteuclid.org/euclid.aoap/1034968224), and [these notes](https://faculty.uml.edu/rmontenegro/8843/notes/lecture14.pdf) for its extension to products. For errors that are not rare the rent per turn is at least $I\thinspace\tanh(\alpha\thinspace\ln\thinspace1/(1 - \kappa))$. [Reeves and others](https://arxiv.org/html/1504.03065) treat the largest eigenvalue of such sets directly. The use of the inequality to bound the cost of keeping a function was not found in a short search. No claim of priority is made.
- **Tests.** Inequality (11.19), in the form for any error rate, and (11.16) were tested on 165 sets of working sequences with 2, 4 and 20 equal letters, each at three error rates. They were tested again on some hundreds of sets with unequal letters. The approximations (11.10) and (11.11) were compared with exact counts for 40 letters. There (11.10) gives the trend, but falls short of $I$ by 2 to 4 nats, and (11.11) holds within 10% beyond $I = 7$.

## Solutions

**11.1 Two references.** With twenty equal letters, $I = 5\thinspace\ln\thinspace20 = 15.0$. In the given bath, $I = 5\thinspace\ln(1/0.51) = 3.4$. If glycine and alanine will both do, the share allowed at each place is 2/20 in the first case and 0.76 in the second, so that $I = 5\thinspace\ln\thinspace10 = 11.5$ and $I = 5\thinspace\ln(1/0.76) = 1.4$. An environment that can tell less apart asks for less. In this bath there was little to ask for in the first place.

**11.2 A pattern.** The share of sequences that work is $(k/m)^{n}$, so $I = n\thinspace\ln(m/k)$. At each place there are $m - 1$ possible changes, of which $k - 1$ are harmless, and $\nu= (k - 1)/(m - 1)$. An error is harmful with the chance $(m - k)/(m - 1)$, so the rent is

$$
r \approx n\thinspace\varepsilon\thinspace\frac{m-k}{m-1}
$$

Every working sequence has the same tolerance, so there is no safer corner in which to gather. The bound (11.16) is $1 - \ln(m/k)/\ln\thinspace m = \ln\thinspace k/\ln\thinspace m$, which equals $\nu$ for $k = 1$ and for $k = m$. The rent for each nat, in units of $\varepsilon$, is $(m - k)/[(m - 1)\thinspace\ln(m/k)]$. For $m = 4$ it is 0.72, 0.96 and 1.16 for $k = 1$, 2 and 3. Letters that are wholly fixed are the cheapest way to hold information, and all three lie above the floor of 0.61.

**11.3 Sites in a genome.** There are 9.2 million ways to bind, counting both directions. With $\gamma= 50$ the protein needs $\log_{2}(9.2 \times10^{6}/50) = 17.5$ bits. A fixed letter gives 2 bits, so nine places are enough. For a single site it needs 23.1 bits, or twelve places.

**11.4 One stroke or two.** In one stroke the expected number of tries is $e^{20} = 4.9 \times10^{8}$, which takes 485 days. In two steps each takes $e^{10} = 22{,}000$ tries, and is done within the first hour of its day. It makes all the difference that the first step is worth keeping by itself. If it is not, the pool forgets it, and the two steps are one stroke.

**11.5 A blurred eye.** After one round the working sequences are $f/(f + (1 - f)/10)$ of the total. While $f$ is small this is $10f$, a tenfold gain. After six rounds the share is a half. Among sequences that survive, those that work have become ten times as common, so for them $\ln(p'/p)$ is $\ln\thinspace10$. Averaged over all survivors, however, the information written is tiny in the first rounds, about $f(10\thinspace\ln\thinspace10 - 9) = 1.4 \times10^{-5}$ nats, because nearly all survivors are still sequences that don’t work. It is large only when working sequences have become common. What limits the gain in a round is the eye. No round can raise the share of anything by more than a factor of $1/\varphi$, where $\varphi$ is the chance that the environment keeps what doesn’t work. Hence never more than $\ln\thinspace10$ nats are written in a round, however many sequences are tried.

**11.6 The limit of a function.** Here $I = 100\thinspace\ln\thinspace2 = 69$ nats, and $\kappa\alpha= 0.61\thinspace\varepsilon$ for small $\varepsilon$. With $\lambda= 0$, (11.20) gives $\varepsilon\le\ln\thinspace M/(0.61 \times69) = 0.024\thinspace\ln\thinspace M$. For two copies this is 1.6%, and for a hundred it is 11%, where errors are no longer rare and the figure is rough. A longer sequence doesn’t help, since (11.20) doesn’t contain the length. A more tolerant one doesn’t help either. If it is tolerant because more sequences will do, then the function needs less than 100 bits, and it is another function. If the number that will do is the same, (11.20) already allows for the best arrangement of them. Only better copying, more copies, or a more modest function will help.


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
\frac{d\langle z\rangle}{dt} = \mathrm{Cov}(g,z) + \langle\dot z\rangle_{\text{errors}} \qquad\qquad\text{(12.5)}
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

![Figure 12.1](figures/edge-and-numbers.png)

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


# 13. Open questions

Part One described a cell by the state it returns to, doubled. Part Two described a machine by the cycle it returns to, unchanged, and a sequence by the errors made in copying it. Each description took the other as given. The cell was handed its list of parts, and the machine was handed its cell. **What is not understood about life lies almost wholly in the joining of the two.**

This chapter lists the questions that the book cannot answer. Each is put as sharply as the earlier chapters allow, with what is established on either side of it. Two of them, in Sections 13.4 and 13.5, mark the places where present theory gives no purchase at all. The chapter has no problems, because every section is one. A reader who wishes to judge how far the subject is from completion, or from making a cell out of things that are not alive, may count them.

## 13.1 Two descriptions

For a list of parts in a held bath, Part One gave

$$
L\thinspace n = \lambda\thinspace n, \qquad v\thinspace L = \lambda\thinspace v \qquad\qquad\text{(13.1)}
$$

and with it the growth rate $\lambda$, the composition, and the prospects $v$ of every state. For a machine, Part Two gave the ratio of forward to backward turns, which is fixed by the bath alone. It also showed that a machine has no worth of its own, since every state of a cycle has the same prospects. Its worth is lent by the cell. For a sequence that is copied once in every generation it gave the rent,

$$
\rho= n_e\thinspace\varepsilon\ \le\  \ln\thinspace M - \lambda T \qquad\qquad\text{(13.2)}
$$

where $n_{e}$ is the number of letters that matter, $\varepsilon$ the error made on each, $M$ the number of copies left by each working sequence, and $T$ the generation time.

In each of these results the other description appears as a constant. The operator $L$ contains the rates of every machine. The worth of a turn contains the cell. The number $n_{e}$ contains a judgement of which letters matter, and only the cell can make it.

To join them, one function is needed. Let $\xi$ stand for everything about a sequence that its surroundings can feel: the weight of its fold, the firmness of its grip, its rate of turning. Let $\beta(\xi,\thinspace z)$ be the number of copies made in unit time of a sequence with parameters $\xi$, in a cell with contents $z$. Then the numbers $n(\xi)$ of sequences in each cell of a growing line obey

$$
\frac{dn(\xi')}{dt} = \sum_{\xi} n(\xi)\thinspace\beta(\xi, z)\thinspace Q(\xi\to\xi') \ -\  \lambda\thinspace n(\xi') \qquad\qquad\text{(13.3)}
$$

where $Q$ is the chance that a copy made from $\xi$ arrives at $\xi'$. This is equation (12.1) with one change. **The machines that make up $z$ are the sequences counted by $n$.** The things copied set the rates of copying (Figure 13.1).

![Figure 13.1](figures/two-descriptions.png)

**Figure 13.1.** The two descriptions, and what each takes from the other.

Equation (13.3) is a way of putting the problem, and no more. Every question below is about what is needed to write it down, or to solve it, or to start it.

## 13.2 Which sequences are machines

The first need is the map from a sequence to its parameters $\xi$. Chapter 10 found what values a machine should have. Its grip should release near the geometric mean of two rates, and its fold should lie in a window set by the generation time. Chapters 11 and 12 found the cost of finding such values. If a share $\Omega$ of all sequences has them, the cost is

$$
I = -\ln\thinspace\Omega \qquad\qquad\text{(13.4)}
$$

and the same $\Omega$ fixes how easily they are lost, since the share of sequences at $\xi$ times the chance of stepping to $\xi'$ equals the share at $\xi'$ times the chance of stepping back.

**Nothing in the book says what $\Omega$ is.** It has been measured in a few cases. Among $6 \times10^{12}$ random chains of 80 amino acids, four families were found that bind ATP. This is about one in $10^{11}$, or 25 nats. For a chain of 104 that holds a haem in a bundle of helices, the count from the rules of design gives an upper bound of 250 bits, or 173 nats. The two tasks differ, and so do the two ways of counting. No theory says how many nats a stated task should need.

The fold of a natural sequence can now be predicted from the sequence, by programs trained on known structures. Enzymes have been designed that have no ancestor. In a set published in 2025, the best of the designed hydrolases reached a catalytic efficiency of $2.2 \times10^{5}$ per molar per second. Natural ones reach $10^{8}$ on their own substrates. In the first round 2 designs of 129 were active, and in the third 20 of 132. These are feats of search. They yield sequences, and they do not yield $\Omega$.

The questions are these.

1. Let a job be stated in physical terms, as a free energy of binding and a rate of turning. What share of sequences of length $n$ does it, to within a few nats?
2. How does the share fall as the job is made harder? If it falls exponentially in some parameter, the mutation landscape has a temperature in that parameter. Is there a density of states for function, as there is for the energy levels of a solid?
3. A sequence is counted against a reference, and the reference is the bath. How much of the answer to the first two questions changes when the bath does?

## 13.3 When the two can be solved apart

Suppose that the copying rate were a product,

$$
\beta(\xi, z) = a(z)\thinspace h(\xi) \qquad\qquad\text{(13.5)}
$$

The steady solution of (13.3) would then be the same in every cell. The sequences could be found with no cell in the problem, and the cell would need only the mean of $h$. This book was written as though (13.5) were true. Part One held the list fixed, and Part Two held the cell fixed.

Where (13.5) holds, a sequence carries no information about the cell it is in. Over any set of cell states for which the solution of (13.3) is the same, the mutual information between sequence and state is zero,

$$
I(\sigma; z) = \Big\langle\sum_{\xi} p_z(\xi)\thinspace\ln\thinspace\frac{p_z(\xi)}{\bar p(\xi)} \Big\rangle_z = 0 \qquad\qquad\text{(13.6)}
$$

where $p_{z}$ is the distribution of sequences in state $z$ and $\bar{p}$ its mean over the states. **The directions in which the problem separates are those in which a sequence says nothing about its cell.** Whatever a sequence knows of its cell lies in the remainder, and there the two descriptions must be solved together.

With $\beta$ fixed, equation (13.3) is linear. Its growth rate is the greatest value of a known expression, the mean rate of copying less a loss to errors, taken over the ancestors of the living. When the copier is among the copied, (13.3) is no longer linear in the composition. It is still of degree one, since twice the contents make twice the copies. It is therefore an equation of the kind $F(z) = \lambda z$ of Chapter 1, with a list as long as the number of sequences.

4. Does a maximum principle survive when $\beta$ depends on what is copied?
5. How many growing solutions does (13.3) have in a given bath? Each is a kind of cell. Part One observed that the bath allows a living state without deciding it. Nothing in the book bounds the number of states allowed.
6. A sequence that is copied quickly and does nothing is favoured inside one cell and is fatal to a line of cells. Division sorts the two. The rent of Part One was found for lines of cells. What rent does a cell pay, in growth, to hold its sequences against others that are copied faster within it? Models of this exist. A statement as general as (13.2) does not.

## 13.4 Basins

A sequence in a cell is somewhere. It may be dissolved, or lie in the membrane, or be clumped with others like it, or be bound along another polymer. Its parameters differ from place to place. A chain that does nothing in water may be a channel in a membrane. So the space of sequences is divided into basins, according to the place that draws each sequence most, and $\xi$ has to be given basin by basin.

Something is known about where a single chain goes. For a stretch of protein, the free energy of entering a membrane is nearly a sum over its letters. It has been measured letter by letter. Whether a chain clumps, or joins a droplet, can be guessed from its composition with fair success.

What is not known is the rest, and it is the first place where present theory stops.

7. **The basins are made by the sequences that fall into them.** A droplet exists because of the chains that condense in it. A membrane changes with the chains that enter it. The equilibrium of a mixture of many components is partly understood. Such a mixture can hold more phases than it has components, and the number is related to the unstable modes of its matrix of interactions. For a mixture that is driven, a recent review calls the matter largely unexplored, and growth makes it harder. Given the contents $z$ of a growing cell, how many places are there in it, and what is in each?
8. Growth dilutes everything at the rate $\lambda$. A droplet in a growing cell must therefore be fed at that rate to persist, and its tendency to coarsen competes with the division of the cell. Models of droplets that are fed and that divide have been made. Is there a law for the places in a growing cell like the one for its membrane, where growth acts as an outflow?
9. The place of a molecule is information that the cell holds. It is at most the logarithm of the number of places, for each molecule, and it is written in the sequence, where it pays rent. Does the number of places that a cell can keep apart bound the number of jobs its list can describe?

Part One set these questions aside in two steps. Positions were left out wherever mixing is fast. Crowding was absorbed into the rate constants, because a growing state keeps its proportions. The second step absorbs how much of each thing there is. It cannot absorb where the things are. In this book a cell is a point with a skin, and no one knows how to write $\beta$ for a cell that is more.

## 13.5 The membrane in motion

Chapter 6 took the membrane as a surface with a given area for each unit of volume, $s$, and given permeabilities. It found what such a surface must do. Food must cross it more easily than the contents do, by a stated ratio, and growth itself then acts as a pump. Division was an event that shares out the contents. How the membrane moves was left alone, and this is the second place where present theory stops.

**Division has been produced, observed and prescribed. It has not been derived.** The shape of a closed membrane of given area, volume and preferred curvature is an old problem of equilibrium, and it is solved. In vesicles as large as cells, a neck closes and then breaks when a single kind of bound protein raises the preferred curvature far enough. Bacteria that have lost their walls divide with no division machine, provided that they make membrane faster than volume. Vesicles of fatty acid that are fed grow into threads and break when the liquid is gently stirred.

Against these stands the smallest cell that has been built. With 473 genes it divided into pieces of every size. Seven more genes made its division regular. Two of them belong to the known division machine, and the function of the other five is unknown. The most complete computed model of that cell prescribes the dividing shape as two overlapping spheres. A calculation of the shape from bending energy was tried there, and it gave shapes longer than the ones seen.

10. Given the area, the volume and the composition of a growing membrane, what is the chance in unit time that it divides, and into what sizes? The preferred curvature has to follow from the contents, and the breaking of the neck needs a rate.
11. What makes the cycle repeat? The growing state of Chapter 1 keeps its proportions at any size. To keep its size and shape as well, division must return the cell to its starting size, generation after generation. One case is solved. A vesicle of fixed preferred curvature that stays near its shape of least energy becomes two equal spheres at doubling only if one number, made of the doubling time, the permeability to water, the stiffness and the curvature, has a certain value. What is not known is why a cell whose contents set all four should meet such a condition and go on meeting it.

A membrane is also a mixture in two dimensions, and it can separate as a liquid in three dimensions can. Cells appear to hold their membranes close to the point of separation. In yeast grown at 20, 25 and 30 degrees, the membrane of the vacuole separates at 32, 40 and 47 degrees. A margin of 12 to 17 degrees is kept. Near such a point a small cause has a large effect, and it is hard to believe that the margin serves no purpose.

12. Why should a cell hold its membrane near a transition, and what does it pay to do so? A theory of how a cell senses its surroundings would presumably begin here. A part of this book on the phases of membranes and on signalling can be written when that is understood. It isn't yet.
13. The fluctuations of a membrane at rest are tied to its response to a push. The membranes of red blood cells flicker more than this relation allows. For a membrane that is growing, what replaces the relation?
14. A membrane with no machines in it must leak in order to feed the cell. A membrane that holds what the cell makes must be tight. Lipids with two chains tighten a membrane of single chains, and vesicles that contain some of them grow at the cost of those that do not. Each step from a leaky membrane to a tight one with machines to carry food across must itself be a growing state. Is there such a sequence of steps?
15. A machine enters a membrane that already exists, and it faces the way the membrane directs. This is inheritance that is not in the list. Chapter 7 counted the information passed on through lists. How much is passed on through the state?

## 13.6 Gaining a part

Part One found when a part is kept. Its gain in growth must exceed its rent. It also found what a line of cells has to spend on finding a new part, the search potential, which is the logarithm of the number of cells added to the growth left over after rent. It did not find whether the next part is ever within reach.

A step from a list $A$ to a list with one part more changes the distribution of sequences from $p_{A}$ to $p_{B}$. Its cost is

$$
I(A \to B) = \sum_{\xi} p_B(\xi)\thinspace\ln\thinspace\frac{p_B(\xi)}{p_A(\xi)} \qquad\qquad\text{(13.7)}
$$

16. Is there a staircase? That is, a sequence of lists, each of them a growing state, in which every step costs less than the search potential of the state before it, running from a few parts to a cell.
17. Growth sets no least number of kinds of part. It limits how simple the food can be. A staircase would therefore begin on food that is nearly finished, and it would descend toward simple food as parts are added. Is each step toward simpler food one that pays?
18. Can one whole step be shown? What is wanted is a setting in which list $A$ is not kept and list $A$ with $B$ is, with both simple enough for $\lambda$ to be computed from the physics on each side. None was found in preparing this book.

Whether the steps are small enough is a property of $\Omega$ and of $\beta$. These questions wait on those of Sections 13.2 and 13.3.

## 13.7 A list and its reader

Every known cell keeps its list in one polymer and does its work with another. A machine reads the first and makes the second, and that machine is itself on the list. The book has treated lists, and it has treated machines. It has not said why there should be two polymers, or how the letters of one came to stand for those of the other.

The rent sharpens an old difficulty. A list is held only if $n_{e}\thinspace\varepsilon$ is less than $\ln\thinspace M$. A reader that makes few errors is long, and a long reader is a long list. Let the reader need $n_{r}(\varepsilon)$ letters to reach the error $\varepsilon$. Then

$$
\big[\thinspace n_r(\varepsilon) + n_0\thinspace\big]\thinspace\varepsilon\ \le\  \ln\thinspace M \qquad\qquad\text{(13.8)}
$$

where $n_{0}$ counts the letters for everything else. Whether (13.8) can be met at all depends on how fast $n_{r}$ rises as $\varepsilon$ falls, and this is a fact about machines that is not known.

The smallest copier found so far shows where matters stand. It is an RNA of 45 letters, which makes its own complement and itself from pieces three letters long, and in one place six, with an error near 0.06 on each letter. If every letter mattered, its rent would be $45 \times0.06$, or 2.7 nats in each copy. Each working molecule would have to leave fifteen copies to stand still. In 72 days it made 0.002 of one.

19. How long must a reader be to copy with a given error? This is $n_{r}(\varepsilon)$, and with (13.8) it decides the shortest list that can hold its own reader.
20. When does it pay to keep the list and the machines in different polymers? A template must open to be copied. A machine must stay folded long enough to work. The window of stabilities in Chapter 10 suggests that one chain does both jobs poorly. That argument has not been turned into an inequality.
21. How does a correspondence between two alphabets begin? In a bath of the amino acids that form most easily, about half are glycine, so the distinction that pays most is glycine against everything else. Chapter 11 showed this. It did not show how any distinction comes to be made by a machine that the distinction itself describes.

## 13.8 Starting

A dead mixture stays dead. A state with a part missing is also a solution of the equations of Chapter 1, and food builds nothing that needs a machine which is not there. To start a cell is to prepare a state whose prospects $v$ are greater than zero.

The laboratory has done the following.

**Table 13.1.** What has been done in the laboratory.

| What was done | What it shows | What was inherited |
| --- | --- | --- |
| A genome was made chemically and placed in a living cell of a related kind, 2010 | A list can be written from the outside | The whole state: membrane, machines, arrangement |
| The list was cut down to 473 genes, 2016 | A cell needs few kinds of part | The state. The function of 149 of the genes was unknown |
| A mixture of 36 purified proteins and ribosomes makes protein from DNA. Fed continuously, it has renewed up to 7 of its own proteins | Part of the cycle runs outside a cell | Every part, purified from cells. The first mixture had at most a tenth of the capacity to renew all 36. Improved ones are estimated to have enough, which has not been shown, and the ribosomes are still supplied |
| Both halves of the ribosome were made and assembled in one mixture, 2025 | The largest machine can be built outside a cell | The mixture that built it |
| An RNA of 45 letters copies itself and its complement, 2026 | A copier can be short | Nothing, but the replacement number is far below one |

**No cell has been started from parts that were not themselves taken from cells.** In each row either the state was inherited, or the number of replacements made by a part in its lifetime is less than one.

22. How small is the smallest seed, and how exactly must it be composed? For a known $L$, equation (13.1) gives $v$ for every composition. The seeds are the compositions for which $v$ is appreciable. For no real list is $L$ known.
23. A seed is an arrangement as well as a composition. Machines must face the right way in a membrane that is already closed. This returns to Sections 13.4 and 13.5. Can the order of assembly be chosen so that each stage is stable enough to wait for the next?
24. Without a chemist, a seed must form by chance. If food builds nothing until a seed is there, its rate of forming is at most of the order of a rate of decay times $e^{-G}$, where $G$ is the free energy of the smallest seed above the bath. Whether life starts readily or almost never is then the size of this one number, and it waits on Sections 13.2 and 13.6. Where food can react without a seed the bound fails, and that chemistry has to be counted too. Physics cannot say what happened. It should be able to say what could.

## 13.9 What was assumed throughout

Three assumptions were made in every chapter, and each of them conceals a subject.

The bath was held. Cells that change their bath change one another’s rates, and $L$ then depends on $n$. Equation (13.1) is no longer linear, and $\lambda$ is no longer what selection raises.

The cells were independent and their lines never joined. Cells that exchange parts of their lists do not have lines in the sense used here, and the rent was computed for lines.

The numbers were large wherever a mean was taken. At the edge of growth, where a newborn cell holds a few copies of some part, chance decides, and the edge is where the questions of Sections 13.6 and 13.8 are asked.

Ecology and population genetics have theories of the first two. How they join to the description of a growing state has not been treated here.

## 13.10 How close

**Table 13.2.** What is established, and what is missing.

| Question | Established | Missing |
| --- | --- | --- |
| Which sequences are machines | What a machine should be. The cost of finding it, given $\Omega$ | $\Omega$ itself, for any stated job |
| Solving cell and sequences together | Each alone. The condition (13.5) under which they separate | Existence, number and stability of joint solutions |
| The arrangement of the contents | Where a single chain goes. Mixtures at equilibrium | The places in a growing cell, made by its own contents |
| The membrane in motion | What a fixed membrane must do. Shapes at equilibrium | A rate of division. A reason for the nearness to separation |
| Gaining a part | When a part is kept. What a line can spend on search | Whether any step is affordable. One step shown whole |
| A list and its reader | The rent on a list | The length of a reader. Why two polymers. The code |
| Starting | That a dead state stays dead. Prospects, for a known $L$ | $L$ for any real list. A seed. A cell made from parts |

Everything in the middle column concerns a cell whose list is given, or a machine whose cell is given. Everything in the last column concerns the two at once.

None of these questions is known to need physics beyond what the book has used. Several need measurements that have not been made, and several need mathematics that does not exist. Whether that amounts to being close is left to the reader.

## Notes

This chapter reports no new results. Equations (13.3), (13.5), (13.6) and (13.7) restate the problem in the notation of the book, and (13.8) is the rent of Part One applied to a reader. The numbered questions are open to the best of a search made in December 2026, which was not exhaustive. Corrections are welcome.

- Equation (13.3) with fixed $\beta$ is Eigen’s. The maximum principle for it is due to [Hermisson, Redner, Wagner and Baake](https://doi.org/10.1006/tpbi.2002.1582). The mutation landscape, the basins, and the reading of sequence information as mutual information with the state of the cell are ideas of J. M. Brisendine, developed in unpublished work on which Sections 13.1 to 13.4 and 6 draw. That work is unfinished, and nothing from it is quoted as a result.
- The ATP-binding proteins are those of [Keefe and Szostak](https://doi.org/10.1038/35070613). The estimate of 250 bits is from [Brisendine and Koder](https://pmc.ncbi.nlm.nih.gov/articles/PMC4856154). The designed hydrolases are those of [Lauko and co-workers](https://doi.org/10.1126/science.adu2454).
- The free energy of entering a membrane, letter by letter, was measured by [Hessa and co-workers](https://doi.org/10.1038/nature03216). The state of the theory of mixtures with many components, and its open problems, are taken from the review by [Jacobs](https://arxiv.org/abs/2305.03150). Droplets that are fed and divide were treated in theory by [Zwicker, Seyboldt, Weber, Hyman and Jülicher](https://arxiv.org/abs/1603.01571).
- Equilibrium shapes of vesicles are the work of Helfrich, and of Seifert and Lipowsky. Division of vesicles by one bound protein is from [Steinkühler and co-workers](https://doi.org/10.1038/s41467-020-14696-0). Division of bacteria without walls is from [Mercier, Kawai and Errington](https://pmc.ncbi.nlm.nih.gov/articles/PMC4244569), who leave the mechanism of the break outside their study. The condition for two equal vesicles at doubling is due to Božič and Svetina. It is stated in [this study of vesicles that reproduce](https://pmc.ncbi.nlm.nih.gov/articles/PMC4833773). Threads of fatty acid are from [Zhu and Szostak](https://doi.org/10.1021/ja900919c). The seven genes are from [Pelletier and co-workers](https://doi.org/10.1016/j.cell.2021.03.008), who state that their study could not identify what the gene products do. The computed cell is that of [Thornburg and co-workers](https://doi.org/10.1016/j.cell.2026.02.009), read here in its [preprint](https://www.biorxiv.org/content/10.1101/2025.06.10.658899).
- The temperatures for the yeast vacuole are from [Leveille, Cornell, Merz and Keller](https://pmc.ncbi.nlm.nih.gov/articles/PMC8795566), who give reasons to think the transition matters and say that its use is still to be tested. That red blood cells flicker beyond what equilibrium allows was shown by [Turlier and co-workers](https://doi.org/10.1038/nphys3621), who compared the fluctuations of the membrane with its response to a force. The effect of two-chain lipids is from [Budin and Szostak](https://doi.org/10.1073/pnas.1100498108).
- That life began on nearly finished food and moved toward simple food was proposed by [Horowitz](https://doi.org/10.1073/pnas.31.6.153).
- The difficulty in Section 13.7 is Eigen’s. That real molecules tolerate many errors, which eases it, was shown by [Kun, Santos and Szathmáry](https://doi.org/10.1038/ng1621). The conflict between folding and serving as a template is discussed by [Ivica and co-workers](https://doi.org/10.1007/s00239-013-9584-x). The RNA of 45 letters is that of [Gianni and co-workers](https://pmc.ncbi.nlm.nih.gov/articles/PMC7618777). Its fidelity was 94.1% on each letter for the complement. The two syntheses were run separately, with yields of 0.24% and 0.17% in 72 days, and the authors estimate that a fidelity near 97.4% would be needed to hold a sizeable population. The origin of the code is reviewed by [Koonin and Novozhilov](https://pmc.ncbi.nlm.nih.gov/articles/PMC3293468). A recent proposal is that of [Carter and co-workers](https://academic.oup.com/gbe/article/17/6/evaf095/8157605). The share of glycine is from [Higgs and Pudritz](https://arxiv.org/abs/0904.0402).
- In Section 13.8 the rows are from [Gibson and co-workers](https://doi.org/10.1126/science.1190719), [Hutchison and co-workers](https://doi.org/10.1126/science.aad6253), [Lavickova, Laohakunakorn and Maerkl](https://pmc.ncbi.nlm.nih.gov/articles/PMC7733450) with [Ganesh and Maerkl](https://doi.org/10.1101/2024.04.03.587879), [Kosaka and co-workers](https://doi.org/10.1038/s41467-025-55853-7), and Gianni and co-workers. The cell of 493 genes that followed [still has many genes of unclear function](https://pmc.ncbi.nlm.nih.gov/articles/PMC6609329).
