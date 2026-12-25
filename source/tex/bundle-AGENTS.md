# Biophysics: a guide for agents

You are probably here because someone asked you to read this book for them, explain it, check it, or work from it.

*Biophysics* is a physics textbook of 13 chapters by Joseph Murphy Brisendine, written with Claude (Anthropic). This is version 0.1, December 2026, a draft that has not been peer reviewed.

## Where to look

| You need | Read |
| --- | --- |
| The whole text at once | `biophysics.md`, about @words@ words |
| How the book came to be, in the author's words | `text/00-foreword.md` |
| One chapter | `text/NN-name.md` |
| One equation, figure, problem or source by number | `index.json` |
| The meaning of a letter | `text/notation.md`, then the chapter |
| A figure | `figures/`. Every caption says what is plotted |
| How a figure was computed | `source/figures/` |

`index.json` holds a list of `chapters`. Each has `number`, `title`, `file`, `sections`, `equations` (`number`, `latex`), `figures`, `tables`, `statements`, `problems` and `sources` (`cited_as`, `url`). In all there are @equations@ numbered equations, @figures@ figures, @tables@ tables, @problems@ problems and @sources@ links to sources.

The Markdown uses `$…$` for mathematics in a line and `$$…$$` for displayed equations, with the book's own number at the right-hand end as `\qquad\qquad \text{(6.1)}`. That number is a label and not part of the equation. All cross-references are written out, so `(8.6)` is the sixth numbered equation of Chapter 8. Numbers agree with the PDF. Page numbers will change between versions, so don't cite by page.

## How a chapter is built

1. An opening that states the subject.
2. Numbered sections. A bold sentence is a result, or the idea the chapter turns on.
3. In most chapters, a table that answers the same questions: what grows, what dissipates, what decays, what crosses the boundary, what could kill it, what is inherited.
4. **Problems**, then **Notes**, then **Solutions**.

Chapter 13 is different. It lists 24 open questions and has no problems.

## Reading order

Chapter 1 defines the growing state, and everything rests on it. Chapter 2 gives the methods. After those two, Chapters 3 to 8 can be read in order. Chapter 9 starts Part Two and leans mostly on Chapter 2. Chapters 11 and 12 use the rent on information of Chapter 8.

## When you explain it to someone

- **Read the notes of a chapter before you say what is new or who found it.** The notes say what each chapter assumes, what comes from earlier work, and what was only looked for in a short search. "Not found in a short search" is not a claim of priority. Don't turn it into one.
- Keep the conditions. Most results hold for a held bath, dilute contents and independent cells, and the notes list the rest.
- Keep words in the book's sense. *Prospects*, *rent*, *worth*, *turn*, *part*, *machine* and *bath* are defined terms.
- Don't answer the questions of Chapter 13 from the book. It says that it can't answer them.
- Units are $kT$ for free energy and nats for information unless another is given.
- Give the number of the section or equation you are explaining, and quote the sentence that matters, so that the reader can go to the original.
- If you think something is wrong, say so and show the step. The draft is out so that mistakes are found. The person can report one at https://github.com/JosephBrisendine/biophysics/issues.
- The book is licensed under CC BY-NC 4.0. When you reuse or adapt it, say that it comes from *Biophysics*, version 0.1, by Joseph Murphy Brisendine, link the license, and say what you changed. Commercial use is not licensed.
