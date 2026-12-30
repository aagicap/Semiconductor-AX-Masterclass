"""
ch07_style.py
7장 그림 4장의 디자인(카드, 남색 제목 표시줄, 광택)을 모은 모듈
집계값과 축 범위는 바꾸지 않고 모양만 덧입힌다.
"""

import numpy as np
from matplotlib.collections import (
    LineCollection,
    PathCollection,
    PolyCollection,
)
from matplotlib.colors import LinearSegmentedColormap, to_rgb
from matplotlib.lines import Line2D
from matplotlib.patches import (
    Ellipse,
    FancyBboxPatch,
    PathPatch,
    Polygon,
    Rectangle,
)
from matplotlib.ticker import MaxNLocator
from matplotlib.transforms import Bbox, ScaledTranslation

from ax_plot import EQUIPMENT_COLORS

BG = "#F6F9FF"
INK = "#14205C"
SUB = "#4C5A85"
GRID = "#E8EBF3"
EDGE = "#9CC7FF"
BADGE = "#6A35E8"
NAVY = ["#1B2A6B", "#3550B5"]
GLASS = ["#EAF3FF", "#FFFFFF"]
# 콕핏 패널의 카드 안쪽 여백(인치): 왼쪽, 아래, 오른쪽, 위
INSETS = {
    1: (0.49, 0.30, 0.19, 0.46),
    2: (0.41, 0.30, 0.13, 0.48),
    3: (0.76, 0.30, 0.72, 0.60),
    4: (0.41, 0.45, 0.64, 0.56),
    5: (0.62, 0.45, 0.17, 0.46),
}
CIRCLED = "①②③④⑤"
# 슬랙 히트맵의 색. 낮은 쪽은 주황색, 가운데는 흰색, 높은 쪽은 파랑이다.
SLACK_CMAP = LinearSegmentedColormap.from_list(
    "slack",
    [
        (0.0, "#C75000"),
        (0.25, "#FF8A1F"),
        (0.40, "#FFC385"),
        (0.5, "#FFFFFF"),
        (0.70, "#9ECAE9"),
        (0.85, "#3D83C0"),
        (1.0, "#0B3A6E"),
    ],
)


def _background(fig):
    """그림 전체를 덮는 바탕 Axes. 카드와 제목 표시줄을 여기에 그린다."""
    fig.patch.set_facecolor(BG)
    back = fig.add_axes([0, 0, 1, 1], zorder=-5, label="_back")
    back.set_xlim(0, 1)
    back.set_ylim(0, 1)
    back.axis("off")
    return back


def _box(back, x, y, w, h, size=0.016, grow=0.0, **kwargs):
    """모서리가 둥근 사각형. 좌표는 그림 전체를 0~1로 본 값이다."""
    width, height = back.figure.get_size_inches()
    patch = FancyBboxPatch(
        (x - grow, y - grow),
        w + 2 * grow,
        h + 2 * grow,
        boxstyle=f"round,pad=0,rounding_size={size}",
        mutation_aspect=width / height,
        transform=back.transData,
        **kwargs,
    )
    return back.add_patch(patch)


def _gradient(back, clip, x, y, w, h, colors, zorder):
    """clip 모양 안을 아래에서 위로 바뀌는 색으로 채운다."""
    image = back.imshow(
        np.linspace(0, 1, 256)[:, None],
        extent=(x, x + w, y, y + h),
        origin="lower",
        cmap=LinearSegmentedColormap.from_list("g", colors),
        aspect="auto",
        interpolation="bicubic",
        zorder=zorder,
    )
    image.set_clip_path(clip)
    back.set_xlim(0, 1)
    back.set_ylim(0, 1)


def _card(back, x, y, w, h):
    """그림자와 하늘색 테두리를 두른 흰 카드"""
    lift = 0.039 / back.figure.get_size_inches()[1]
    for i in range(7, 0, -1):
        _box(
            back, x + 0.001, y - lift, w, h, grow=i * 0.0009,
            fc="#5B7FD6", ec="none", alpha=0.022,
        )
    clip = _box(back, x, y, w, h, fc="none", ec="none")
    _gradient(back, clip, x, y, w, h, GLASS, 1.1)
    _box(back, x, y, w, h, fc="none", ec=EDGE, lw=1.6, zorder=1.2)
    _box(
        back, x, y, w, h, grow=-0.0035,
        fc="none", ec="white", lw=1.0, zorder=1.3,
    )


def _navy_bar(back, x, y, w, h, text, note=""):
    """남색 표시줄과 흰 제목. note는 오른쪽 끝에 작게 적는다."""
    fig = back.figure
    inch = 1 / fig.get_size_inches()[1]
    clip = _box(back, x, y, w, h, 0.012, fc="none", ec="none")
    _gradient(back, clip, x, y, w, h, NAVY, 1.4)
    _box(
        back, x + 0.003, y + 0.03 * inch, w - 0.006, h - 0.06 * inch,
        0.012, fc="none", ec="white", lw=0.9, alpha=0.3, zorder=1.6,
    )
    fig.add_artist(
        Line2D(
            [x + 0.022, x + 0.022],
            [y + 0.11 * inch, y + h - 0.11 * inch],
            color="#5EE6D0",
            lw=4,
            solid_capstyle="round",
            transform=fig.transFigure,
            zorder=3,
        )
    )
    fig.text(
        x + 0.042, y + h / 2, text, va="center",
        fontsize=11.5, fontweight="bold", color="white", zorder=5,
    )
    if note:
        fig.text(
            x + w - 0.022, y + h / 2, note, va="center", ha="right",
            fontsize=9, color="#C3CBE6", zorder=5,
        )


def _title_card(back, y, h, title):
    """카드 한 장과 그 위쪽의 남색 제목 표시줄(7-2~7-4)"""
    height = back.figure.get_size_inches()[1]
    _card(back, 0.02, y, 0.96, h)
    bar = 0.42 / height
    _navy_bar(back, 0.03, y + h - bar - 0.07 / height, 0.94, bar, title)


def _text_colors(ax):
    """축 글자색을 맞추고 테두리를 지운다."""
    ax.patch.set_alpha(0)
    ax.tick_params(colors=SUB, length=0)
    ax.xaxis.label.set_color(SUB)
    ax.yaxis.label.set_color(SUB)
    for spine in ax.spines.values():
        spine.set_visible(False)
    legend = ax.get_legend()
    if legend:
        legend.set_zorder(8)
        legend.get_frame().set_alpha(0)
        for text in legend.get_texts():
            text.set_color(INK)


def _grid(ax):
    """가로 눈금선만 옅게 남긴다."""
    ax.grid(False)
    ax.grid(axis="y", color=GRID, lw=0.8, alpha=1)
    ax.set_axisbelow(True)


def _shine(ax, x, y):
    """점의 왼쪽 위에 흰 광택을 얹는다."""
    shift = ScaledTranslation(-1 / 72, 1 / 72, ax.figure.dpi_scale_trans)
    ax.plot(
        x, y, ls="none", marker="o", ms=1.8, color="white",
        alpha=0.9, zorder=6, transform=ax.transData + shift,
    )


def _glow_lines(ax):
    """일 평균선에 빛 번짐, 흰 테두리 점, 점 아래 기둥선을 더한다."""
    limits = ax.get_xlim(), ax.get_ylim()
    base = limits[1][0]
    lines = [
        line for line in ax.get_lines()
        if str(line.get_label()).startswith("ETCHER")
    ]
    for line in lines:
        x = np.asarray(line.get_xdata())
        y = np.asarray(line.get_ydata(), float)
        color = line.get_color()
        seen = ~np.isnan(y)
        for width, alpha in ((9, 0.08), (6, 0.13), (3.8, 0.2)):
            ax.plot(
                x, y, color=color, lw=width, alpha=alpha,
                zorder=2.5, solid_capstyle="round",
            )
        ax.vlines(
            x[seen], base, y[seen], color=color,
            lw=2.4, alpha=0.14, zorder=1,
        )
        line.set_markersize(6.5)
        line.set_markeredgecolor("white")
        line.set_markeredgewidth(1.2)
        line.set_zorder(4)
        _shine(ax, x, y)
    ax.set_xlim(limits[0])
    ax.set_ylim(limits[1])


def _point(ax, x, y, dx=0.0, dy=0.0):
    """데이터 좌표에서 (dx, dy)포인트 옮긴 곳을 그림 좌표로 바꾼다."""
    fig = ax.figure
    pixel = ax.transData.transform((x, y))
    pixel = pixel + np.array([dx, dy]) * fig.dpi / 72
    return fig.transFigure.inverted().transform(pixel)


def _glass_bars(ax, depth=3.4):
    """막대 앞면에 광택을, 옆면과 윗면에 두께를 그린다."""
    limits = ax.get_xlim(), ax.get_ylim()
    bars = [p for p in ax.patches if isinstance(p, Rectangle)]
    light = np.array([0.05, 0.55, 0.25, 0.0, 0.0, 0.12])
    fade = np.linspace(0.0, 0.28, 64)[:, None, None]
    for bar in bars:
        x, y = bar.get_xy()
        w, h = bar.get_width(), bar.get_height()
        if not h > 0:
            continue  # 높이가 0이거나 NaN인 조합
        rgb = np.array(bar.get_facecolor()[:3])
        row = rgb + (1 - rgb) * light[:, None]
        ax.imshow(
            row[None] * (1 - fade) + fade,
            extent=(x, x + w, y, y + h),
            origin="lower",
            aspect="auto",
            interpolation="bilinear",
            zorder=2,
        )
        bar.set_facecolor("none")
        bar.set_edgecolor(tuple(rgb))
        bar.set_linewidth(0.6)
        bar.set_zorder(2.2)
        ax.set_xlim(limits[0])
        ax.set_ylim(limits[1])
        rise = depth * 0.7
        side = [
            _point(ax, x + w, y),
            _point(ax, x + w, y, depth, rise),
            _point(ax, x + w, y + h, depth, rise),
            _point(ax, x + w, y + h),
        ]
        top = [
            _point(ax, x, y + h),
            _point(ax, x, y + h, depth, rise),
            _point(ax, x + w, y + h, depth, rise),
            _point(ax, x + w, y + h),
        ]
        faces = ((side, rgb * 0.68), (top, rgb + (1 - rgb) * 0.55))
        for points, color in faces:
            ax.figure.add_artist(
                Polygon(
                    points, closed=True, fc=tuple(color), ec="white",
                    lw=0.3, transform=ax.figure.transFigure, zorder=6,
                )
            )


def _glass_tiles(ax, lines=1.6):
    """히트맵 칸마다 밝은 위·왼쪽, 어두운 아래·오른쪽 선을 그린다."""
    limits = ax.get_xlim(), ax.get_ylim()
    (left, right), (low, high) = sorted(limits[0]), sorted(limits[1])
    gap = 0.05 if right - left <= 5 else 0.09
    for i in np.arange(left, right - 0.5):
        for j in np.arange(low, high - 0.5):
            x0, x1 = i + gap, i + 1 - gap
            top, bottom = j + gap * 1.4, j + 1 - gap * 1.4
            if not ax.yaxis_inverted():
                top, bottom = bottom, top
            style = dict(lw=lines, solid_capstyle="round", zorder=2)
            ax.plot(
                [x0, x0, x1], [bottom, top, top],
                color="white", alpha=0.85, **style,
            )
            ax.plot(
                [x0, x1, x1], [bottom, bottom, top],
                color="#0B1440", alpha=0.28, **style,
            )
            gloss = top + (bottom - top) * 0.14
            ax.plot(
                [x0 + 0.07, x0 + 0.3], [gloss, gloss],
                color="white", lw=lines * 1.4, alpha=0.5,
                solid_capstyle="round", zorder=2,
            )
    for v in np.arange(left, right + 0.5):
        ax.axvline(v, color="white", lw=lines * 1.2, zorder=1.9)
    for v in np.arange(low, high + 0.5):
        ax.axhline(v, color="white", lw=lines * 1.2, zorder=1.9)
    ax.set_xlim(limits[0])
    ax.set_ylim(limits[1])


def _cylinders(ax):
    """히스토그램 막대를 원기둥 모양으로 바꾼다. 뚜껑 가운데가 값이다."""
    limits = ax.get_xlim(), ax.get_ylim()
    bars = [
        p for p in ax.patches
        if isinstance(p, Rectangle) and p.get_height() > 0
    ]
    shade = np.interp(
        np.linspace(0, 1, 64),
        [0, 0.12, 0.32, 0.55, 0.82, 1],
        [0.55, 0.95, 1.75, 1.05, 0.68, 0.5],  # 1보다 크면 밝게
    )[:, None]
    cap = (limits[1][1] - limits[1][0]) * 0.022
    front = to_rgb(EQUIPMENT_COLORS["ETCHER_A"])
    for bar in bars:
        x, y = bar.get_xy()
        w, h = bar.get_width(), bar.get_height()
        rgb = np.array(bar.get_facecolor()[:3])
        row = np.where(
            shade <= 1, rgb * shade, rgb + (1 - rgb) * (shade - 1)
        )
        # 앞에 그리는 ETCHER_A는 반투명하게 해 뒤의 막대가 보이게 한다.
        is_a = np.allclose(rgb, front)
        alpha, z = (0.58, 3) if is_a else (0.9, 2.5)
        ax.imshow(
            row[None], extent=(x, x + w, y, y + h), aspect="auto",
            interpolation="bilinear", alpha=alpha, zorder=z,
        )
        ax.add_patch(
            Ellipse(
                (x + w / 2, y + h), w, cap,
                fc=tuple(rgb + (1 - rgb) * 0.55),
                ec=tuple(rgb * 0.75), lw=0.45, zorder=z + 0.1,
            )
        )
        ax.add_patch(
            Ellipse(
                (x + w / 2, y), w, cap, fc=tuple(rgb * 0.6),
                ec="none", alpha=alpha, zorder=z - 0.2,
            )
        )
        bar.set_visible(False)
    ax.set_xlim(limits[0])
    ax.set_ylim(limits[1])
    for line in ax.get_lines():
        line.set_zorder(5)  # 슬랙 0 기준선을 맨 앞에


def style_trend(fig):
    """그림 7-2: Axes마다 카드 한 장. 세로축 이름을 제목 표시줄로 옮긴다."""
    top, bottom = fig.axes
    back = _background(fig)
    _title_card(back, 0.515, 0.47, top.get_ylabel())
    _title_card(back, 0.015, 0.485, bottom.get_ylabel())
    top.set_position([0.1, 0.545, 0.86, 0.33])
    bottom.set_position([0.1, 0.11, 0.86, 0.28])
    for ax in (top, bottom):
        _text_colors(ax)
        _grid(ax)
        ax.set_ylabel("")
        ax.yaxis.set_major_locator(MaxNLocator(5, steps=[1, 2, 5, 10]))
        _glow_lines(ax)
    return fig


def style_violin(fig):
    """그림 7-3: 바이올린에 유리 질감, 웨이퍼 점에 광택을 더한다."""
    ax = fig.axes[0]
    back = _background(fig)
    _title_card(back, 0.02, 0.96, f"장비별 {ax.get_ylabel()}")
    ax.set_position([0.09, 0.15, 0.87, 0.70])
    _text_colors(ax)
    _grid(ax)
    ax.set_ylabel("")
    limits = ax.get_xlim(), ax.get_ylim()
    items = list(ax.collections)
    violins = [c for c in items if isinstance(c, PolyCollection)
               and not isinstance(c, LineCollection)]
    for violin, color in zip(violins, EQUIPMENT_COLORS.values()):
        path = violin.get_paths()[0]
        x = path.vertices[:, 0]
        y = path.vertices[:, 1]
        rgb = np.array(to_rgb(color))
        light = np.interp(
            np.linspace(0, 1, 128),
            [0, 0.1, 0.3, 0.55, 0.85, 1],
            [0.05, 0.35, 0.82, 0.55, 0.25, 0.0],
        )
        image = ax.imshow(
            (rgb + (1 - rgb) * light[:, None])[None],
            extent=(x.min(), x.max(), y.min(), y.max()),
            aspect="auto", interpolation="bilinear",
            alpha=0.55, zorder=1.5,
        )
        image.set_clip_path(PathPatch(path, transform=ax.transData))
        edges = ((color, 8, 0.07, 1.6), (color, 4.5, 0.14, 1.6),
                 (color, 1.3, 1.0, 1.7), ("white", 0.5, 0.8, 1.75))
        for edge, width, alpha, z in edges:
            ax.add_patch(
                PathPatch(path, fc="none", ec=edge, lw=width,
                          alpha=alpha, zorder=z)
            )
        violin.set_visible(False)
    for item in items:
        if isinstance(item, LineCollection):  # 중앙값 선
            item.set_zorder(3)
            item.set_color(INK)
        elif isinstance(item, PathCollection) and len(item.get_offsets()):
            if isinstance(item, PolyCollection):
                continue
            item.set_sizes([42])
            item.set_edgecolor("white")
            item.set_linewidth(1.1)
            item.set_zorder(4)
            points = item.get_offsets()
            _shine(ax, points[:, 0], points[:, 1])
    ax.set_xlim(limits[0])
    ax.set_ylim(limits[1])
    return fig


def style_heatmap(fig):
    """그림 7-4: 칸을 볼록한 타일로 그리고 색 막대 이름을 제목에 넣는다."""
    ax, bar = fig.axes[:2]
    back = _background(fig)
    title = f"공급 전압 × 챔버 온도 구간별 {bar.get_ylabel()}"
    _title_card(back, 0.02, 0.96, title)
    ax.set_position([0.155, 0.12, 0.705, 0.74])
    bar.set_position([0.89, 0.12, 0.022, 0.74])
    bar.set_ylabel("")
    _text_colors(ax)
    _text_colors(bar)
    _glass_tiles(ax, lines=1.8)
    return fig


def _badge(fig, x, y, number):
    """팔각형 번호 배지"""
    drop = 0.02 / fig.get_size_inches()[1]
    layers = (
        (0.0015, -drop, 19, "#3A1C9E", 0.35),
        (0.0, 0.0, 19, "#B89BFF", 1.0),
        (0.0, 0.0, 16, BADGE, 1.0),
    )
    for dx, dy, size, color, alpha in layers:
        fig.add_artist(
            Line2D(
                [x + dx], [y + dy], marker=(8, 0, 22.5), ms=size,
                mfc=color, mec="none", ls="none", alpha=alpha,
                transform=fig.transFigure, zorder=3,
            )
        )
    fig.text(
        x, y, str(number), ha="center", va="center", fontsize=9.5,
        fontweight="bold", color="white", zorder=5,
    )


def _title_plate(back, x, y, text):
    """번호 배지와 패널 제목을 담는 유리판"""
    fig = back.figure
    inch = 1 / fig.get_size_inches()[1]
    probe = fig.text(
        x, y, text, fontsize=10.5, fontweight="bold", alpha=0
    )
    width = probe.get_window_extent().width / fig.bbox.width
    probe.remove()
    w, h = width + 0.052, 0.285 * inch
    _box(back, x - 0.042, y - h * 0.57, w, h, 0.008,
         fc="#5B7FD6", ec="none", alpha=0.16, zorder=1.4)
    _box(back, x - 0.044, y - h * 0.5, w, h, 0.008,
         fc="#F4F9FF", ec="#8FC0FF", lw=1.3, zorder=1.5)
    _box(back, x - 0.041, y - h * 0.41, w - 0.006, h * 0.82, 0.008,
         fc="none", ec="white", lw=1.2, zorder=1.6)
    fig.text(
        x, y, text, va="center", fontsize=10.5,
        fontweight="bold", color=INK, zorder=5,
    )


def _kpi_cards(back, cell, items, total_note):
    """'이름 값% (설명)' 꼴의 요약 문장을 카드로 나눠 그린다."""
    fig = back.figure
    gap = 0.02
    w = (cell.width - gap * (len(items) - 1)) / len(items)
    colors = [BADGE, *EQUIPMENT_COLORS.values()]
    for i, (item, color) in enumerate(zip(items, colors)):
        text, _, note = item.partition(" (")
        name, value = text.rsplit(" ", 1)
        if i:
            name, note = f"{name} 불량률", note.rstrip(")")
        else:
            note = total_note
        x, y, h = cell.x0 + i * (w + gap), cell.y0, cell.height
        _card(back, x, y, w, h)
        fig.add_artist(
            Rectangle(
                (x + 0.014, y + h * 0.16), 0.008, h * 0.68,
                color=color, transform=fig.transFigure,
            )
        )
        rows = ((0.80, name, 9, "normal", SUB),
                (0.49, value, 19, "bold", color if i else INK),
                (0.18, note, 8.5, "normal", SUB))
        for at, word, size, weight, ink in rows:
            fig.text(
                x + 0.04, y + h * at, word, va="center",
                fontsize=size, fontweight=weight, color=ink,
            )


def style_cockpit(fig, ax_kpi, items, df):
    """그림 7-6: 제목 표시줄, 요약 카드, 패널 카드를 GridSpec 칸에 맞춰 그린다."""
    width, height = fig.get_size_inches()
    panels = [ax for ax in fig.axes if ax.get_title()]
    back = _background(fig)
    first = df["Timestamp"].min()
    last = df["Timestamp"].max()
    period = f"{first:%Y-%m-%d} ~ {last:%m-%d}"
    _navy_bar(
        back, 0.02, 0.952, 0.96, 0.042,
        "설계·공정 통합 엔지니어링 콕핏", period,
    )
    cell = ax_kpi.get_subplotspec().get_position(fig)
    _kpi_cards(back, cell, items, f"다이 {len(df):,}개")
    for ax in panels:
        title = ax.get_title()  # "① 제목" 꼴
        number, text = CIRCLED.index(title[0]) + 1, title[2:]
        # 색 막대를 만들면 칸이 나뉘므로 처음 GridSpec 칸을 다시 찾는다.
        spec = ax.get_subplotspec().get_topmost_subplotspec()
        cell = spec.get_position(fig)
        _card(back, cell.x0, cell.y0, cell.width, cell.height)
        ax.set_title("")
        left, bottom, right, top = INSETS[number]
        inner = Bbox.from_extents(
            cell.x0 + left / width, cell.y0 + bottom / height,
            cell.x1 - right / width, cell.y1 - top / height,
        )
        colorbar = next(
            (c.colorbar for c in ax.collections
             if getattr(c, "colorbar", None)), None,
        )
        ax.set_position(inner)
        ax.apply_aspect()
        _text_colors(ax)
        if colorbar:
            used = ax.get_position()
            colorbar.ax.set_position(
                [used.x1 + 0.12 / width, used.y0,
                 0.11 / width, used.height]
            )
            _text_colors(colorbar.ax)
            colorbar.outline.set_visible(False)
            # 색 막대의 단위는 막대 위에 적어 카드 폭을 넘지 않게 한다.
            unit = colorbar.ax.get_ylabel()
            colorbar.ax.set_ylabel("")
            colorbar.ax.set_title(unit, fontsize=10, color=SUB)
        y = cell.y1 - 0.21 / height
        _badge(fig, cell.x0 + 0.028, y, number)
        _title_plate(back, cell.x0 + 0.056, y, text)
        if number == 1:
            _grid(ax)
            _glow_lines(ax)
        elif number == 2:
            _grid(ax)
            _glass_bars(ax)
        elif number == 5:
            _grid(ax)
            _cylinders(ax)
        else:
            _glass_tiles(ax, lines=1.6 if number == 3 else 1.0)
    return fig
