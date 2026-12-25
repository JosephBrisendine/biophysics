# Biophysics: the book

The canonical text of the book is in `chapters/`, one Markdown file for each chapter. Everything else is made from it.

- `chapters/`: the text, in Pandoc Markdown. Equations are LaTeX. References use labels, such as `\eqref{eq:gs:5}`, so numbers never need to be typed. `00-foreword.md` is placed before the contents if it exists.
- `figures/`: `plots.py` draws the computed figures from the models in `model/`, `schematics.py` the drawn ones, and `art.py` the cover, the part pages and the picture at the head of each chapter. `style.py` holds the one style they share.
- `tex/`: the design of the pages, the front and back matter, the entries of the index, and the README and agent guide of the bundle.
- `filter.lua`, `build.py`: from Markdown to `build/Biophysics.pdf`.
- `bundle.py`: makes the folder that is given away, with the PDF, the text for people and agents, and the source.

To build:

    pip install -r requirements.txt
    python3 build.py --figures      # leave out --figures if no figure has changed
    python3 bundle.py

This needs Pandoc 3, Poppler, and a TeX Live with LuaLaTeX, latexmk and the Libertinus fonts.
