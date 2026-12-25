"""One style for every figure and picture in the book."""
import glob
import os
import subprocess

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

SPRUCE, DEEP, CREAM, PAPER = "#12372A", "#0B241B", "#F4ECD8", "#FFFFFF"
RED, BLUE, OCHRE = "#D0432B", "#1F6FA8", "#C07F0A"   # series, in this order
INK, MUTE, HAIR, WASH = "#1C1F1D", "#5F6662", "#B9BDB6", "#EDF1EC"
WIDTH = 5.2                                           # text width of the book, inches


def _fonts():
    root = subprocess.run(["kpsewhich", "LibertinusSerif-Regular.otf"], capture_output=True, text=True).stdout.strip()
    for f in glob.glob(os.path.join(os.path.dirname(root), "Libertinus*.otf")):
        font_manager.fontManager.addfont(f)


_fonts()
plt.rcParams.update({
    "font.family": "Libertinus Sans", "font.size": 8.5, "axes.labelsize": 8.5,
    "xtick.labelsize": 8, "ytick.labelsize": 8,
    "mathtext.fontset": "custom", "mathtext.rm": "Libertinus Serif", "mathtext.it": "Libertinus Serif:italic",
    "mathtext.bf": "Libertinus Serif:bold", "mathtext.sf": "Libertinus Sans", "mathtext.cal": "Libertinus Serif:italic",
    "mathtext.tt": "Libertinus Mono", "text.color": INK, "axes.labelcolor": INK, "xtick.color": MUTE, "ytick.color": MUTE,
    "axes.edgecolor": MUTE, "axes.linewidth": .6, "xtick.major.width": .6, "ytick.major.width": .6,
    "xtick.minor.width": .4, "ytick.minor.width": .4, "xtick.major.size": 3, "ytick.major.size": 3,
    "axes.spines.top": False, "axes.spines.right": False, "lines.linewidth": 1.5, "lines.markersize": 5,
    "lines.markeredgewidth": .8, "axes.unicode_minus": True, "pdf.fonttype": 3, "savefig.dpi": 300,
})
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pdf")
os.makedirs(OUT, exist_ok=True)


def panels(n=1, height=2.25, width=WIDTH, **kw):
    return plt.subplots(1, n, figsize=(width, height), **kw)


def save(fig, name, pad=2.0, tight=True):
    if tight:
        fig.tight_layout(w_pad=pad, pad=.3)
    fig.savefig(os.path.join(OUT, name + ".pdf"))
    plt.close(fig)


def dot(ax, x, y, col, ms=6, **kw):
    ax.plot(x, y, "o", color=col, ms=ms, mec=PAPER, clip_on=False, zorder=6, **kw)


def note(ax, text, xy, dx=0, dy=0, col=INK, **kw):
    kw.setdefault("fontsize", 8)
    return ax.annotate(text, xy, xytext=(dx, dy), textcoords="offset points", color=col, **kw)
