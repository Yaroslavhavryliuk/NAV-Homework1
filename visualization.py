from math import hypot

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.collections import LineCollection
from matplotlib.lines import Line2D

MAX_GAP = 2.0      # с: більший інтервал => розрив лінії
MAX_SPEED = 3.0    # м/с: більша швидкість => підозрілий інтервал
COLOR_OK = "tab:blue"
COLOR_BAD = "red"


def analyze(times, norths, easts):
    """Класифікує кожен інтервал між сусідніми точками.

    Повертає список (i, j, kind, speed), де kind:
      "ok"         - нормальний інтервал
      "gap"        - пауза більша за MAX_GAP (лінію розривати)
      "suspicious" - швидкість більша за MAX_SPEED
      "time_error" - різниця часу <= 0
    """
    intervals = []
    for i in range(1, len(times)):
        dt = times[i] - times[i - 1]
        speed = None
        if dt <= 0:
            kind = "time_error"
        elif dt > MAX_GAP:
            kind = "gap"
        else:
            dist = hypot(easts[i] - easts[i - 1], norths[i] - norths[i - 1])
            speed = dist / dt
            kind = "suspicious" if speed > MAX_SPEED else "ok"
        intervals.append((i - 1, i, kind, speed))
    return intervals


def enable_scroll_zoom(fig, ax, base_scale=1.3):
    """Зум коліщатком миші навколо курсора. Shift + колесо - лише по осі X."""

    def on_scroll(event):
        if event.inaxes is not ax or event.xdata is None:
            return
        k = 1 / base_scale if event.button == "up" else base_scale
        x0, x1 = ax.get_xlim()
        y0, y1 = ax.get_ylim()
        xd, yd = event.xdata, event.ydata
        ax.set_xlim(xd - (xd - x0) * k, xd + (x1 - xd) * k)
        if event.key != "shift":
            ax.set_ylim(yd - (yd - y0) * k, yd + (y1 - yd) * k)
        fig.canvas.draw_idle()

    fig.canvas.mpl_connect("scroll_event", on_scroll)


def build_plot(plot_data, show=True):
    times = plot_data["time"]
    norths = plot_data["north"]
    easts = plot_data["east"]

    intervals = analyze(times, norths, easts)
    pts = np.column_stack([easts, norths])

    ok_segs, bad_segs = [], []
    sus_pairs = set()
    for i, j, kind, _ in intervals:
        if kind == "ok":
            ok_segs.append([pts[i], pts[j]])
        elif kind == "suspicious":
            bad_segs.append([pts[i], pts[j]])
            sus_pairs.add((i, j))
        # "gap" і "time_error": лінію не малюємо - це і є розрив

    bad_idx = set()
    for i, j in sus_pairs:
        if (j, j + 1) in sus_pairs or (i - 1, i) not in sus_pairs:
            bad_idx.add(j)

    fig, ax = plt.subplots(figsize=(11, 5))

    ax.add_collection(LineCollection(ok_segs, colors=COLOR_OK, linewidths=1.5))
    ax.add_collection(LineCollection(bad_segs, colors=COLOR_BAD,
                                     linewidths=2, linestyles="--"))
    ax.scatter(pts[:, 0], pts[:, 1], s=30, color=COLOR_OK, zorder=3)
    if bad_idx:
        b = sorted(bad_idx)
        ax.scatter(pts[b, 0], pts[b, 1], s=110, facecolors="none",
                   edgecolors=COLOR_BAD, linewidths=2, zorder=4)

    # Підписи: 4 рівні зсуву по вертикалі + тонка лінія-виноска.
    # Зсув задано в пунктах, тому при наближенні підписи "розсуваються" самі.
    offsets = [(0, 12), (0, -20), (0, 28), (0, -36)]
    for k, (t, e, n) in enumerate(zip(times, easts, norths)):
        ax.annotate(
            str(t), (e, n),
            xytext=offsets[k % len(offsets)], textcoords="offset points",
            ha="center", fontsize=9,
            color=COLOR_BAD if k in bad_idx else "black",
            arrowprops=dict(arrowstyle="-", color="0.65", lw=0.6),
        )

    ax.set_xlabel("East, м")
    ax.set_ylabel("North, м")
    ax.set_title("Траєкторія руху робота")
    ax.grid(True)
    ax.margins(0.05)
    if np.ptp(norths) < 1:          # майже пряма лінія - даємо запас по Y
        ax.set_ylim(-5, 5)

    ax.legend(handles=[
        Line2D([], [], color=COLOR_OK, marker="o", label="Придатні точки / нормальний інтервал"),
        Line2D([], [], color=COLOR_BAD, ls="--", marker="o", mfc="none",
               ms=9, label=f"Підозрілий інтервал (> {MAX_SPEED:g} м/с)"),
        Line2D([], [], color="none", label=f"Немає лінії = пауза > {MAX_GAP:g} с"),
    ], loc="upper right", fontsize=8)

    enable_scroll_zoom(fig, ax)

    if show:
        plt.show()

    fig.savefig("plot.png")

    return {
        "suspicious_points": sorted(bad_idx),
        "suspicious_intervals": [(i, j, s) for i, j, k, s in intervals if k == "suspicious"],
        "gaps": [(i, j) for i, j, k, _ in intervals if k == "gap"],
    }