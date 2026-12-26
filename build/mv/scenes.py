"""계산기 쪽 공식 설명 영상 8개 (Manim Community 0.22, LaTeX 없이 Inter 글꼴 Text 만 사용).

나라 말 글자를 넣지 않는다(숫자·기호·공식만) — 한 영상을 모든 언어 쪽에서 같이 쓴다.
설명 글은 build/patch_mv.py 가 쪽 언어로 붙인다.

다시 만드는 법:
  pip install --break-system-packages manim      # 글꼴: Inter (Light)
  python3 build/mv/render.py                     # 8개 모두 최종본(mp4+webp) → overlay/assets/mv/
  python3 build/mv/render.py normal matrix       # 몇 개만
  python3 build/mv/render.py --preview normal    # 낮은 화질 + 장면 모음 그림 /tmp/mv/<이름>.png
길이가 바뀌면 build/mv/meta.json 이 새로 써지고 patch_mv.py 가 그 값을 쓴다.
"""
from functools import lru_cache
from math import comb, erf, exp, log, pi, sqrt, sin, cos, radians
import re
import numpy as np
from manim import *

# 바탕색은 영상마다 다르게 (파란 바탕만 쓰지 않기, 2026-12-26) — render.py 가 MV_NAME 을 넘김
import os
BGS = {'compound': '#3a2036', 'loan': '#26262a', 'quadratic': '#103438', 'pythagoras': '#431f2a', 'unitcircle': '#1b1b1e', 'normal': '#3f2230', 'derivative': '#133a36', 'matrix': '#33203f', 'monty': '#2b3620'}
BG, TXT = BGS.get(os.environ.get('MV_NAME'), '#26262a'), '#f4f2f0'
ICE, BLUE_, VIO, PINK_ = '#c3cbff', '#8fb4ff', '#b9a5f5', '#f4bcd3'
GRID, AXIS = '#66606a', '#aaa3a8'
config.background_color = BG


# ---------- 글자 ----------
def _mk(m, color):
    return MarkupText('<span font_features="tnum=1,calt=0">0' + m + '0</span>', font='Inter Display', weight='LIGHT',
                      font_size=96, color=color).submobjects


@lru_cache(None)
def _adv():
    z = _mk('', TXT)
    return z[1].get_left()[0] - z[0].get_left()[0], z[0].height


@lru_cache(None)
def _proto(s, color):
    """앞뒤에 0 을 붙여 만들고 떼어 내서 기준선·글자 폭(빈칸 포함)을 안다. 위 첨자는 직접 줄여 올린다."""
    adv, h0 = _adv()
    g, x = VGroup(), 0.
    for j, m in enumerate(re.split(r'\^\{(.*?)\}', s)):
        if not m: continue
        q = _mk(m, color)
        o = np.array([q[0].get_left()[0] + adv, q[0].get_bottom()[1], 0])
        w = q[-1].get_left()[0] - o[0]
        k = (.66 if j % 2 else 1) / h0
        part = VGroup(*q[1:-1]).shift(-o).scale(k, about_point=ORIGIN).shift([x + (.06 if j % 2 else 0), .56 if j % 2 else 0, 0])
        g.add(*part.submobjects)
        x += w * k + (.1 if j % 2 else 0)
    return g.shift(LEFT * g.get_left()[0])


def T(s, x, y, h=0.5, color=TXT, al='l'):
    """기준선 y, 숫자 높이 h. ^{..} 는 위 첨자. al: l/c/r"""
    g = _proto(s, color).copy().scale(h, about_point=ORIGIN)
    dx = {'l': 0, 'c': -g.width / 2, 'r': -g.width}[al]
    return g.shift(RIGHT * (x + dx) + UP * y)


def num(v, d=2):
    s = f'{v:.{d}f}'
    if float(s) == 0: s = s.replace('-', '')
    return s.replace('-', '−')


def seg(x1, y1, x2, y2, c=AXIS, w=3):
    return Line([x1, y1, 0], [x2, y2, 0], color=c, stroke_width=w)


def poly(pts, c, w=6):
    p = VMobject(color=c, stroke_width=w)
    p.set_points_as_corners([np.array([a, b, 0.]) for a, b in pts])
    return p


def area(pts, c, op):
    return Polygon(*[np.array([a, b, 0.]) for a, b in pts], stroke_width=0, fill_color=c, fill_opacity=op)


def box(x1, y1, x2, y2, c, op=1.0):
    return area([(x1, y1), (x2, y1), (x2, y2), (x1, y2)], c, op)


def frac(top, bot, x, y, h=0.5, color=TXT):
    """가운데 x, 가로줄 높이 y"""
    a, b = T(top, x, y + .22, h, color, 'c'), T(bot, x, y - .24 - h, h, color, 'c')
    w = max(a.width, b.width) / 2 + .12
    return VGroup(a, b, seg(x - w, y, x + w, y, color, 3))


def redraw(f):
    """매 장면 새로 그림. (always_redraw 는 become 이 개수가 바뀔 때 도형을 겹쳐 복사해 쓰지 않음)"""
    def up(m): m.submobjects = [q for q in f() if q is not None]
    g = VGroup(); up(g)
    return g.add_updater(up)


def fade(g, o):
    """이미 만든 그룹을 o(0~1) 만큼만 보이게"""
    for m in g.family_members_with_points():
        m.set_stroke(opacity=m.get_stroke_opacity() * o).set_fill(opacity=m.get_fill_opacity() * o)
    return g


class Base(Scene):
    def get_moving_and_static_mobjects(self, animations):
        # redraw 묶음은 속 도형이 장면마다 새것이라, 멈춘 그림으로 미리 굽지 않고 모두 매번 그린다
        return list(self.mobjects), []


# ---------- 1 복리 ----------
class compound(Base):
    def construct(self):
        X0, W, Y0, K = -6.5, .345, -2.95, 5.2 / 1006.27
        t, o = ValueTracker(0), ValueTracker(1)
        ax = VGroup(seg(X0 - .1, Y0, X0 + 31 * W + .1, Y0))
        for n in (0, 10, 20, 30):
            ax.add(T(str(n), X0 + (n + .5) * W, Y0 - .62, .4, ICE, 'c'))
        self.add(ax)

        def bars():
            v, out = t.get_value(), []
            for n in range(31):
                g = 1 if n == 0 else min(max(v - n + 1, 0), 1)
                if g <= 0: break
                x = X0 + n * W
                pc, ps = 100 * 1.08 ** max(n - 1, 0), 100 + 8 * max(n - 1, 0)
                c = pc + (100 * 1.08 ** n - pc) * g if g < 1 else 100 * 1.08 ** n
                s = ps + (100 + 8 * n - ps) * g if g < 1 else 100 + 8 * n
                if n and g < 1: c, s = c * g, s * g
                out.append(box(x + .03, Y0, x + W - .03, Y0 + c * K, BLUE_, .95))
                out.append(box(x + .03, Y0, x + W - .03, Y0 + s * K, VIO, 1))
            return out

        def labels():
            n = int(t.get_value() + 1e-6)
            c, s = 100 * 1.08 ** n, 100 + 8 * n
            x = X0 + 31 * W + .3
            ys = Y0 + s * K - .25
            yc = max(Y0 + c * K - .25, ys + .85)
            return [T(num(c, 0), x, yc, .62, BLUE_), T(num(s, 0), x, ys, .62, VIO)]

        def head():
            n = int(t.get_value() + 1e-6)
            return [T(f'<i>n</i> = {n}', -6.4, 3.1, .58, TXT)]

        self.add(redraw(bars), redraw(labels), redraw(head))
        f1 = T('<i>A</i> = <i>P</i> (1 + <i>r</i>)^{<i>n</i>}', -6.4, 1.95, .62, BLUE_)
        f2 = T('<i>A</i> = <i>P</i> (1 + <i>r n</i>)', -6.4, .95, .62, VIO)
        self.add(f1, f2)
        self.wait(1)
        self.play(t.animate.set_value(30), run_time=13, rate_func=linear)
        self.wait(.6)
        g1 = T('100 × 1.08^{30} = 1006', -6.4, 1.95, .62, BLUE_)
        g2 = T('100 × (1 + 2.4) = 340', -6.4, .95, .62, VIO)
        self.play(FadeOut(f1), FadeOut(f2), run_time=.4)
        self.play(FadeIn(g1), FadeIn(g2), run_time=.5)
        self.wait(3.4)
        self.play(FadeOut(g1), FadeOut(g2), t.animate.set_value(0), run_time=1.3)
        self.play(FadeIn(f1), FadeIn(f2), run_time=.5)
        self.wait(.3)


# ---------- 2 대출 ----------
class loan(Base):
    def construct(self):
        i, N = .005, 360
        M = 100 * i / (1 - (1 + i) ** -N)
        bal = lambda k: 100 * (1 + i) ** k - M * ((1 + i) ** k - 1) / i
        X0, XW, Y0, YH = -.45, 6.2, -2.75, 4.2        # 잔액 그래프
        px = lambda k: X0 + XW * k / N
        py = lambda b: Y0 + YH * b / 100
        BX, BW, BH = -6.55, 1.7, 5.0                   # 상환액 막대
        t = ValueTracker(0)
        ax = VGroup(seg(X0, Y0, X0 + XW, Y0), seg(X0, Y0, X0, Y0 + YH + .15),
                    T('100', X0 - .15, py(100) - .2, .4, ICE, 'r'), T('0', X0 - .15, Y0 - .1, .4, ICE, 'r'))
        for y in (10, 20, 30):
            ax.add(T(str(y), px(12 * y), Y0 - .62, .4, ICE, 'c'))
            ax.add(seg(px(12 * y), Y0, px(12 * y), Y0 + YH, GRID, 2))
        self.add(ax)
        # M = P i / (1 − (1+i)^−n)
        self.add(T('<i>M</i> =', 1.0, 2.87, .5), frac('<i>P</i> <i>i</i>', '1 − (1 + <i>i</i>)^{−<i>n</i>}', 4.25, 3.08, .5))
        self.add(T(num(M), BX + BW / 2, Y0 + BH + .25, .5, TXT, 'c'))

        def draw():
            k = t.get_value()                          # 지난 달 수, 다음 달 상환액을 나눈다
            k1 = min(k, N - 1)
            inte = bal(k1) * i
            pr = M - inte
            yb = Y0 + BH * pr / M
            out = [box(BX, Y0, BX + BW, yb, BLUE_), box(BX, yb, BX + BW, Y0 + BH, PINK_)]
            # 옆 글자(서로 겹치지 않게 막대 부분의 가운데)
            yi, yp = (yb + Y0 + BH) / 2 - .25, (Y0 + yb) / 2 - .25
            yi, yp = min(yi, Y0 + BH - .5), max(yp, Y0)
            out += [T(num(inte), BX + BW + .25, yi, .52, PINK_), T(num(round(M, 2) - round(inte, 2)), BX + BW + .25, yp, .52, BLUE_)]
            ks = np.linspace(0, k, max(2, int(k / 3) + 2))
            pts = [(px(q), py(bal(q))) for q in ks]
            if k > .5:
                out.append(area([(X0, Y0)] + pts + [(px(k), Y0)], VIO, .28))
                out.append(poly(pts, VIO, 7))
            out.append(Dot([px(k), py(bal(k)), 0], radius=.13, color=TXT))
            lb = T(num(max(bal(k), 0), 0), px(k) + .2, py(bal(k)) + .22, .52, VIO)
            out += [box(lb.get_left()[0] - .06, py(bal(k)) + .16, lb.get_right()[0] + .06, py(bal(k)) + .8, BG), lb]
            return out
        self.add(redraw(draw))
        self.wait(1.4)
        half = 1 + log(M / 2 / (M - .5)) / log(1 + i) - 1   # 원금 부분 = 이자 부분
        self.play(t.animate.set_value(half), run_time=8, rate_func=linear)
        d = DashedLine([BX - .15, Y0 + BH / 2, 0], [BX + BW + .15, Y0 + BH / 2, 0], color=TXT, stroke_width=4)
        self.play(Create(d), run_time=.4)
        self.wait(1.4)
        self.play(FadeOut(d), run_time=.3)
        self.play(t.animate.set_value(360), run_time=6, rate_func=linear)
        self.wait(1.8)
        self.play(t.animate.set_value(0), run_time=1.3)
        self.wait(.3)


# ---------- 3 이차방정식 ----------
class quadratic(Base):
    def construct(self):
        CX, CY, U, V = -4.25, -.55, .86, .68
        P = lambda x, y: (CX + U * x, CY + V * y)
        c = ValueTracker(-3)
        g = VGroup()
        for x in range(-3, 6): g.add(seg(*P(x, -4.6), *P(x, 6.2), GRID, 1.5))
        for y in range(-4, 7): g.add(seg(*P(-3.2, y), *P(5.2, y), GRID, 1.5))
        g.add(seg(*P(-3.2, 0), *P(5.2, 0)), seg(*P(0, -4.6), *P(0, 6.2)))
        self.add(g)
        R = .85
        self.add(T('<i>y</i> = <i>ax</i>^{2} + <i>bx</i> + <i>c</i>', R, 2.75, .58, BLUE_))
        self.add(T('<i>a</i> = 1    <i>b</i> = −2', R, 1.6, .5, ICE))

        def draw():
            v = c.get_value()
            D = 4 - 4 * v
            if abs(D) < .05: D = 0
            r = sqrt(6.2 - v + 1)
            xs = np.linspace(max(1 - r, -3.2), min(1 + r, 5.2), 90)
            out = [poly([P(x, x * x - 2 * x + v) for x in xs], BLUE_, 7)]
            out.append(Dot([*P(0, v), 0], radius=.1, color=VIO))
            out.append(T('<i>c</i> = ' + num(v, 1), R, .6, .6, VIO))
            out.append(T('<i>b</i>^{2} − 4<i>ac</i> = ' + num(D, 1), R, -.75, .58, PINK_))
            if D > 0:
                a, b = 1 - sqrt(D) / 2, 1 + sqrt(D) / 2
                out += [Dot([*P(q, 0), 0], radius=.15, color=PINK_) for q in (a, b)]
                out.append(T('&gt; 0', R, -1.75, .6, PINK_))
                out.append(T(f'<i>x</i> = {num(a, 1)},  {num(b, 1)}', R, -2.95, .6))
            elif D == 0:
                out.append(Dot([*P(1, 0), 0], radius=.17, color=PINK_))
                out.append(T('= 0', R, -1.75, .6, PINK_))
                out.append(T('<i>x</i> = 1.0', R, -2.95, .6))
            else:
                out.append(T('&lt; 0', R, -1.75, .6, PINK_))
                out.append(T('<i>x</i> ∉ ℝ', R, -2.95, .6))
            return out
        self.add(redraw(draw))
        self.wait(2.2)
        self.play(c.animate.set_value(0), run_time=3)
        self.wait(1)
        self.play(c.animate.set_value(1), run_time=2.2)
        self.wait(2.2)
        self.play(c.animate.set_value(3), run_time=2.8)
        self.wait(2.2)
        self.play(c.animate.set_value(-3), run_time=2.6)
        self.wait(.4)


# ---------- 4 피타고라스 ----------
class pythagoras(Base):
    def construct(self):
        u = .645
        O = np.array([1.95, -.95, 0])
        P = lambda x, y: O + np.array([x * u, y * u, 0])
        tri = Polygon(P(0, 0), P(4, 0), P(0, 3), color=TXT, stroke_width=5, fill_color=ICE, fill_opacity=.16)
        ang = VGroup(seg(*P(.32, 0)[:2], *P(.32, .32)[:2], TXT, 3), seg(*P(0, .32)[:2], *P(.32, .32)[:2], TXT, 3))
        labs = VGroup(T('3', *P(.62, 1.1)[:2], .36, VIO, 'c'), T('4', *P(2.55, .15)[:2], .36, BLUE_, 'c'),
                      T('5', *P(1.55, .95)[:2], .36, PINK_, 'c'))
        ol = lambda pts, col: Polygon(*[P(*p) for p in pts], color=col, stroke_width=4)
        s3 = ol([(0, 0), (0, 3), (-3, 3), (-3, 0)], VIO)
        s4 = ol([(0, 0), (4, 0), (4, -4), (0, -4)], BLUE_)
        s5 = ol([(4, 0), (0, 3), (3, 7), (7, 4)], PINK_)
        L = -6.5
        self.add(tri, ang, labs, s3, s4, s5, T('<i>a</i>^{2} + <i>b</i>^{2} = <i>c</i>^{2}', L, 2.5, .72))

        def cell(x, y, col):
            return Square(u * .9, stroke_width=0, fill_color=col, fill_opacity=.95).move_to(P(x, y))
        c3 = [cell(-2.5 + a, 2.5 - b, VIO) for b in range(3) for a in range(3)]
        c4 = [cell(.5 + a, -.5 - b, BLUE_) for b in range(4) for a in range(4)]
        # 빗변 정사각형 안의 자리: (4,0) 에서 빗변 방향 e1, 바깥 방향 e2
        e1, e2 = np.array([-.8, .6]), np.array([.6, .8])
        slot = lambda a, b: np.array([4, 0]) + e1 * (a + .5) + e2 * (b + .5)
        s16 = [slot(a, b) for b in range(4) for a in range(4)]
        s9 = [slot(4, b) for b in range(5)] + [slot(a, 4) for a in range(3, -1, -1)]
        th = np.arctan2(.6, -.8) - pi                 # 칸을 빗변에 맞춰 돌리는 각(−36.87°)
        n1 = T('3^{2} = 9', L, 1.0, .66, VIO)
        n2 = T('4^{2} = 16', L, -.1, .66, BLUE_)
        self.wait(1)
        self.play(LaggedStart(*[FadeIn(q, scale=.5) for q in c3], lag_ratio=.12), FadeIn(n1), run_time=1.8)
        self.play(LaggedStart(*[FadeIn(q, scale=.5) for q in c4], lag_ratio=.1), FadeIn(n2), run_time=2.2)
        self.wait(.8)
        ghost = VGroup(*[q.copy().set_fill(opacity=.2) for q in c3 + c4])
        self.add(ghost); self.bring_to_front(*c3, *c4, labs)
        cnt = ValueTracker(0)

        def total():
            k = int(round(cnt.get_value()))
            return [T(f'{k}', L, -1.75, .8, PINK_)] if k else []
        tot = redraw(total); self.add(tot)

        def go(q, p):
            q.generate_target(); q.target.rotate(th).move_to(P(*p)); return MoveToTarget(q, path_arc=-.5)
        self.play(LaggedStart(*[go(q, p) for q, p in zip(c4, s16)], lag_ratio=.14),
                  cnt.animate(rate_func=lambda x: min(max((x - .25) / .75, 0), 1)).set_value(16), run_time=5)
        self.wait(.4)
        self.play(LaggedStart(*[go(q, p) for q, p in zip(c3, s9)], lag_ratio=.16),
                  cnt.animate(rate_func=lambda x: min(max((x - .3) / .7, 0), 1)).set_value(25), run_time=3.6)
        self.remove(tot)
        a, b = T('25', L, -1.75, .8, PINK_), T('9 + 16 = 25 = 5^{2}', L, -1.75, .54, PINK_)
        self.add(a)
        self.play(FadeOut(a), run_time=.25)
        self.play(FadeIn(b), run_time=.4)
        self.wait(3.2)
        self.play(FadeOut(VGroup(*c3, *c4, ghost, n1, n2, b)), run_time=.9)
        self.wait(.3)


# ---------- 5 단위원 ----------
class unitcircle(Base):
    def construct(self):
        CX, CY, R = -4.45, .05, 2.15
        X0, XW = -1.35, 7.7
        gx = lambda d: X0 + XW * d / 360
        t = ValueTracker(0)
        st = VGroup(Circle(R, color=ICE, stroke_width=4).move_to([CX, CY, 0]),
                    seg(CX - R - .3, CY, CX + R + .3, CY, AXIS, 2.5), seg(CX, CY - R - .3, CX, CY + R + .3, AXIS, 2.5),
                    seg(X0, CY, X0 + XW + .1, CY), seg(X0, CY - R, X0, CY + R))
        ylab = [box(X0 - .75, CY + R - .4, X0 - .08, CY + R + .16, BG), T('1', X0 - .15, CY + R - .3, .38, ICE, 'r'),
                box(X0 - .75, CY - R - .13, X0 - .08, CY - R + .42, BG), T('−1', X0 - .15, CY - R - .05, .38, ICE, 'r')]
        for d in (90, 180, 270, 360):
            st.add(seg(gx(d), CY - R, gx(d), CY + R, GRID, 2), T(f'{d}°', min(gx(d), 6.3), CY - R - .62, .38, ICE, 'c'))
        self.add(st)

        def draw():
            d = t.get_value(); a = radians(d)
            x, y = CX + R * cos(a), CY + R * sin(a)
            out = [seg(CX, CY, x, CY, PINK_, 9), seg(x, CY, x, y, BLUE_, 9), seg(CX, CY, x, y, TXT, 4)]
            if d > 1:
                out.append(Arc(.55, 0, a, arc_center=[CX, CY, 0], color=VIO, stroke_width=5))
                q = np.linspace(0, d, int(d / 2) + 2)
                out.append(poly([(gx(e), CY + R * cos(radians(e))) for e in q], PINK_, 6))
                out.append(poly([(gx(e), CY + R * sin(radians(e))) for e in q], BLUE_, 6))
            out.append(DashedLine([x, y, 0], [gx(d), y, 0], color=BLUE_, stroke_width=2.5, dash_length=.12)
                       if gx(d) - x > .3 else None)
            out += [m.copy() for m in ylab]            # 점선이 글자를 가로지르지 않게 위에 덮음
            out += [Dot([x, y, 0], radius=.13, color=TXT), Dot([gx(d), y, 0], radius=.13, color=BLUE_),
                    Dot([gx(d), CY + R * cos(a), 0], radius=.13, color=PINK_)]
            a = radians(round(d))                      # 화면에 적은 각도와 값이 맞게
            out += [T(f'<i>θ</i> = {d:.0f}°', -6.75, 3.05, .49, VIO),
                    T(f'sin <i>θ</i> = {num(sin(a), 3)}', -2.9, 3.05, .49, BLUE_),
                    T(f'cos <i>θ</i> = {num(cos(a), 3)}', 1.95, 3.05, .49, PINK_)]
            return out
        self.add(redraw(draw))
        self.wait(.7)
        for d, s, c, rt in ((30, '1/2', '√3/2', 1.5), (45, '√2/2', '√2/2', .9), (60, '√3/2', '1/2', .9), (90, '1', '0', 1.3)):
            self.play(t.animate.set_value(d), run_time=rt)
            e = VGroup(T(f'sin {d}° = {s}', -2.9, -3.65, .49, BLUE_), T(f'cos {d}° = {c}', 1.95, -3.65, .49, PINK_))
            self.play(FadeIn(e), run_time=.3); self.wait(1.3); self.play(FadeOut(e), run_time=.25)
        self.play(t.animate.set_value(360), run_time=6.5, rate_func=linear)
        self.wait(1.3)
        self.play(t.animate.set_value(0), run_time=1.2)
        self.wait(.2)


# ---------- 6 정규분포 ----------
class normal(Base):
    def construct(self):
        Y0, U, K = -2.75, 1.36, 7.5
        mu, sg, w, op = ValueTracker(0), ValueTracker(1), ValueTracker(0), ValueTracker(0)
        ax = VGroup(seg(-6.8, Y0, 6.8, Y0))
        for x in range(-4, 5):
            ax.add(seg(x * U, Y0, x * U, Y0 - .12), T(num(x, 0), x * U - (.13 if x < 0 else 0), Y0 - .65, .42, ICE, 'c'))
        self.add(ax)

        def draw():
            m, s, k = mu.get_value(), sg.get_value(), w.get_value()
            f = lambda x: K * exp(-((x - m) / s) ** 2 / 2) / (s * sqrt(2 * pi))
            out = []
            cols = [(3, PINK_, .75), (2, VIO, .8), (1, BLUE_, .9)]
            for n, col, a in cols:                    # 넓은 구간부터 깔고 좁은 구간을 덧그린다
                z = min(k, n)
                if z <= 0 or (n > 1 and k <= n - 1): continue
                xs = np.linspace(m - z * s, m + z * s, 80)
                out.append(area([(xs[0] * U, Y0)] + [(x * U, Y0 + f(x)) for x in xs] + [(xs[-1] * U, Y0)], BG, 1))
                out.append(area([(xs[0] * U, Y0)] + [(x * U, Y0 + f(x)) for x in xs] + [(xs[-1] * U, Y0)], col, a))
            xs = np.linspace(-5, 5, 220)
            out.append(poly([(x * U, Y0 + f(x)) for x in xs], TXT, 6))
            out.append(DashedLine([m * U, Y0, 0], [m * U, Y0 + f(m), 0], color=TXT, stroke_width=4))
            out += [T(f'<i>μ</i> = {num(m, 1)}', 3.55, 3.0, .56, TXT), T(f'<i>σ</i> = {num(s, 1)}', 3.55, 2.0, .56, ICE)]
            return out
        self.add(redraw(draw))
        self.wait(.8)
        prev = None
        for n in (1, 2, 3):
            p = 100 * erf(n / sqrt(2))
            lab = VGroup(T(f'±{n}<i>σ</i>', -6.5, 3.0, .62, TXT), T(f'{p:.2f}%', -6.5, 1.85, .85, (BLUE_, VIO, PINK_)[n - 1]))
            anims = [w.animate.set_value(n)]
            if prev: self.play(FadeOut(prev), run_time=.2)
            self.play(*anims, FadeIn(lab), run_time=1.1)
            self.wait(1.7); prev = lab
        lab = VGroup(T('±1<i>σ</i>', -6.5, 3.0, .62, TXT), T('68.27%', -6.5, 1.85, .85, BLUE_))
        self.play(FadeOut(prev), run_time=.2)
        self.play(w.animate.set_value(1), FadeIn(lab), run_time=.9)
        self.wait(.3)
        self.play(mu.animate.set_value(1.5), run_time=1.6); self.wait(.6)
        self.play(mu.animate.set_value(0), run_time=1.4); self.wait(.3)
        self.play(sg.animate.set_value(.6), run_time=1.6); self.wait(.9)
        self.play(sg.animate.set_value(1.6), run_time=2.2); self.wait(.9)
        self.play(sg.animate.set_value(1), run_time=1.2)
        self.play(w.animate.set_value(0), FadeOut(lab), run_time=.8)
        self.wait(.2)


# ---------- 7 미분 ----------
class derivative(Base):
    def construct(self):
        f, df = lambda x: x ** 3 - 3 * x, lambda x: 3 * x * x - 3
        A = lambda x, y: (-3.55 + 1.42 * x, .0 + .98 * y)
        B = lambda x, y: (3.75 + 1.25 * x, -2.42 + .3 * y)
        g = VGroup()
        for x in range(-2, 3): g.add(seg(*A(x, -3.6), *A(x, 3.6), GRID, 1.5))
        for y in range(-3, 4): g.add(seg(*A(-2.35, y), *A(2.35, y), GRID, 1.5))
        g.add(seg(*A(-2.35, 0), *A(2.35, 0)), seg(*A(0, -3.6), *A(0, 3.6)))
        g.add(poly([A(x, f(x)) for x in np.linspace(-2.2, 2.2, 120) if abs(f(x)) <= 3.6], BLUE_, 7))
        R = .75
        g.add(T('<i>f</i> (<i>x</i>) = <i>x</i>^{3} − 3<i>x</i>', R, 2.95, .56, BLUE_))
        self.add(g)

        def line(x0, m, col):
            """기울기 m 직선을 그림 안에서만"""
            y0 = f(x0)
            xs = [x for x in np.linspace(-2.35, 2.35, 400) if abs(y0 + m * (x - x0)) <= 3.6]
            return seg(*A(xs[0], y0 + m * (xs[0] - x0)), *A(xs[-1], y0 + m * (xs[-1] - x0)), col, 6)
        h = ValueTracker(2)

        def sec():
            q = h.get_value()
            m = q * q - 3                             # (f(0+h) − f(0)) / h
            out = [line(0, m, PINK_), Dot([*A(0, 0), 0], radius=.14, color=TXT)]
            if q > .004: out.append(Dot([*A(q, f(q)), 0], radius=.14, color=PINK_))
            out += [frac('<i>f</i> (<i>x</i> + <i>h</i>) − <i>f</i> (<i>x</i>)', '<i>h</i>', R + 2.3, .25, .5),
                    T('<i>h</i> → 0' if q < .005 else f'<i>h</i> = {num(q)}', R, 1.75, .58, VIO),
                    T(('→ ' if q < .005 else '= ') + num(m), R, -1.75, .7, PINK_)]
            return out
        s = redraw(sec)
        self.add(s)
        self.wait(1.8)
        self.play(h.animate.set_value(0), run_time=5)
        self.wait(1.5)
        # 접선이 곡선을 따라 움직이며 f' 를 그린다
        x = ValueTracker(0)
        ax2 = VGroup(seg(*B(-2.1, 0), *B(2.1, 0)), seg(*B(0, -3.6), *B(0, 9.2)))
        d1 = T('<i>f</i> ′(<i>x</i>) = 3<i>x</i>^{2} − 3', R, 1.95, .56, PINK_)
        lo, hi = [0.], [0.]

        def tan():
            v = x.get_value(); m = df(v)
            lo[0], hi[0] = min(lo[0], v), max(hi[0], v)
            out = [line(v, m, PINK_), Dot([*A(v, f(v)), 0], radius=.14, color=TXT)]
            if hi[0] - lo[0] > .01:
                out.append(poly([B(q, df(q)) for q in np.linspace(lo[0], hi[0], 80)], PINK_, 6))
            out.append(Dot([*B(v, m), 0], radius=.13, color=TXT))
            out.append(T(f'<i>f</i> ′({num(v, 1)}) = {num(m, 1)}', R, .95, .56, TXT))
            return out
        self.play(FadeOut(s), run_time=.3)
        tn = redraw(tan)
        self.add(line(0, -3, PINK_)); keep = self.mobjects[-1]
        self.play(FadeIn(d1), FadeIn(ax2), run_time=.5)
        self.remove(keep); self.add(tn)
        self.wait(.5)
        self.play(x.animate.set_value(-1), run_time=1.6); self.wait(.8)
        self.play(x.animate.set_value(-2), run_time=1.6); self.wait(.3)
        self.play(x.animate.set_value(1), run_time=3.6); self.wait(.8)
        self.play(x.animate.set_value(2), run_time=1.6); self.wait(1.2)
        self.play(FadeOut(tn), FadeOut(d1), FadeOut(ax2), run_time=.5)
        h.set_value(2)
        s2 = VGroup(*[m.copy() for m in sec()])
        self.play(FadeIn(s2), run_time=.5)
        self.wait(.3)


# ---------- 8 행렬 ----------
class matrix(Base):
    def construct(self):
        CX, CY, U = -4.4, -.55, 1.22
        cur = [np.eye(2)]
        a, tr = ValueTracker(0), [np.eye(2), np.eye(2)]
        PX, EDGE = 1.6, .95                                       # 글자 칸 왼쪽 끝

        def now():
            q = a.get_value(); return tr[0] * (1 - q) + tr[1] * q

        def P(M, x, y):
            v = M @ np.array([x, y]); return CX + U * v[0], CY + U * v[1]
        base = VGroup(*[seg(CX + U * k, -4, CX + U * k, 4, GRID, 1.5) for k in range(-2, 5)],
                      *[seg(-7.2, CY + U * k, 3, CY + U * k, GRID, 1.5) for k in range(-3, 5)])
        cover = VGroup(box(EDGE, -4.1, 7.3, 4.1, BG), seg(EDGE, -4.1, EDGE, 4.1, GRID, 3))

        def draw():
            M = now(); out = []
            for k in range(-9, 10):
                c, sw = (AXIS, 3.5) if k == 0 else ('#7f8fd0', 2.5)
                out += [seg(*P(M, k, -9), *P(M, k, 9), c, sw), seg(*P(M, -9, k), *P(M, 9, k), c, sw)]
            out.append(area([P(M, 0, 0), P(M, 1, 0), P(M, 1, 1), P(M, 0, 1)], VIO, .38))
            o = [*P(M, 0, 0), 0]
            for v, col in (((1, 0), BLUE_), ((0, 1), PINK_)):
                out.append(Arrow(o, [*P(M, *v), 0], buff=0, color=col, stroke_width=9, tip_length=.3,
                                 max_tip_length_to_length_ratio=.3, max_stroke_width_to_length_ratio=20))
            return out
        self.add(base, redraw(draw), cover)

        def mat(M, x, y, h=.52, op=1.0):
            """왼쪽 끝 x, 가운데 y. 첫 열 파랑(기저 1), 둘째 열 분홍(기저 2)"""
            g, cw, rh = VGroup(), .72, .82
            for r in range(2):
                for c in range(2):
                    g.add(T(num(M[r][c], 0), x + .5 + c * cw, y + (.5 - r) * rh - h / 2, h, (BLUE_, PINK_)[c], 'c'))
            H = rh * .5 + h / 2 + .16; W = 1.0 + cw
            for x1, d in ((x, .16), (x + W, -.16)):
                g.add(poly([(x1 + d, y + H), (x1, y + H), (x1, y - H), (x1 + d, y - H)], TXT, 4))
            return fade(g, op)
        A, B = np.array([[1, 1], [0, 1]]), np.array([[2, 0], [0, 1]])
        I = np.eye(2)

        def run(M):
            tr[0] = now(); tr[1] = M @ tr[0]; a.set_value(0)
            self.play(a.animate.set_value(1), run_time=2)

        def back():
            tr[0] = now(); tr[1] = I; a.set_value(0)
            return a.animate.set_value(1)
        self.wait(.8)
        for (nl, L_, cl), (nr, R_, cr) in (((('B'), B, ICE), ('A', A, VIO)), (('A', A, VIO), ('B', B, ICE))):
            # 곱 L·R: 오른쪽 R 을 먼저, 왼쪽 L 을 나중에
            nR = T(f'<i>{nr}</i>', PX + 3.15, 3.0, .6, cr, 'c'); mR = mat(R_, PX + 2.3, 1.9)
            self.play(FadeIn(nR), FadeIn(mR), run_time=.4)
            run(R_); self.wait(.6)
            nL = T(f'<i>{nl}</i>', PX + 1.1, 3.0, .6, cl, 'c'); mL = mat(L_, PX + .25, 1.9)
            self.play(FadeIn(nL), FadeIn(mL), run_time=.4)
            run(L_); self.wait(.3)
            eq = VGroup(T(f'<i>{nl}</i> <i>{nr}</i> =', PX + .1, -1.05, .56), mat(L_ @ R_, PX + 2.3, -.8, .56))
            self.play(FadeIn(eq), run_time=.4); self.wait(2.2)
            self.play(FadeOut(VGroup(nR, mR, nL, mL, eq)), back(), run_time=.9)
        self.wait(.3)


# ---------- 9 몬티 홀 ----------
class monty(Base):
    def construct(self):
        import random
        X, Y, W, H = (-5.6, -3.7, -1.8), -1.2, 1.35, 2.7

        def door(x, c=ICE):
            return VGroup(RoundedRectangle(corner_radius=.1, width=W, height=H, stroke_width=3, stroke_color=c, fill_color=c, fill_opacity=.2).move_to([x, Y + H / 2, 0]),
                          Dot([x + W * .33, Y + H * .47, 0], radius=.06, color=c))

        def cross(x):
            return VGroup(seg(x - .28, Y + 1.1, x + .28, Y + 1.66, PINK_, 7), seg(x - .28, Y + 1.66, x + .28, Y + 1.1, PINK_, 7))
        ds = [door(x) for x in X]
        p = [frac('1', '3', x, Y + H + .95, .38, TXT) for x in X]
        self.play(*[FadeIn(d) for d in ds], run_time=.7)
        self.play(*[FadeIn(q) for q in p], run_time=.7)
        self.wait(.6)
        pick = RoundedRectangle(corner_radius=.16, width=W + .3, height=H + .3, stroke_width=6, color=PINK_).move_to([X[0], Y + H / 2, 0])
        self.play(Create(pick), p[0].animate.set_color(PINK_), run_time=.8)
        self.wait(.4)
        ln = VGroup(seg(X[1] - .67, Y - .3, X[2] + .67, Y - .3, BLUE_, 4), seg(X[1] - .67, Y - .3, X[1] - .67, Y - .12, BLUE_, 4), seg(X[2] + .67, Y - .3, X[2] + .67, Y - .12, BLUE_, 4))
        two = frac('2', '3', (X[1] + X[2]) / 2, Y - 1.2, .46, BLUE_)
        self.play(FadeOut(p[1]), FadeOut(p[2]), Create(ln), FadeIn(two), run_time=1)
        self.wait(1)
        x3 = cross(X[2])
        self.play(ds[2].animate.set_opacity(.12), FadeIn(x3), run_time=.9)
        self.wait(.7)
        big = frac('2', '3', X[1], Y + H + 1.02, .5, BLUE_)
        self.play(FadeOut(ln), Transform(two, big), run_time=1.1)
        self.wait(.6)
        arc = CurvedArrow([X[0], Y - .3, 0], [X[1], Y - .3, 0], angle=1.1, color=BLUE_, stroke_width=6, tip_length=.24)
        sw = RoundedRectangle(corner_radius=.16, width=W + .3, height=H + .3, stroke_width=6, color=BLUE_).move_to([X[1], Y + H / 2, 0])
        self.play(Create(arc), FadeIn(sw), run_time=1)
        self.wait(.5)
        # 300판을 해 보면 1/3, 2/3 로 모인다
        rng, st, a, N = random.Random(7), [], 0, 300
        for i in range(1, N + 1):
            a += rng.randrange(3) == rng.randrange(3); st.append(a / i)
        x0, x1, y0, k = .75, 5.55, -2.5, 4.9
        ax = VGroup(seg(x0, y0, x1, y0), seg(x0, y0, x0, y0 + k))
        gl = VGroup(*[DashedLine([x0, y0 + k * v, 0], [x1, y0 + k * v, 0], color=GRID, stroke_width=3) for v in (1 / 3, 2 / 3)])
        lb = VGroup(frac('1', '3', x1 + .55, y0 + k / 3, .36, PINK_), frac('2', '3', x1 + .55, y0 + k * 2 / 3, .36, BLUE_))
        self.play(FadeIn(ax), FadeIn(gl), FadeIn(lb), run_time=.8)
        n = ValueTracker(1)

        def lines():
            m = max(2, int(n.get_value()))
            xs = [x0 + (x1 - x0) * i / N for i in range(1, m + 1)]
            return [poly([(x, y0 + k * v) for x, v in zip(xs, st)], PINK_, 5), poly([(x, y0 + k * (1 - v)) for x, v in zip(xs, st)], BLUE_, 5),
                    T(f'<i>n</i> = {m}', x1, y0 - .72, .42, ICE, 'r')]
        self.add(redraw(lines))
        self.play(n.animate.set_value(N), run_time=6.5, rate_func=linear)
        self.wait(2.4)
