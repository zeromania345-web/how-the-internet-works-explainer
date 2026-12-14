from manim import *

BG_COLOR = "#05070B"
WHITE_TEXT = "#F8FAFC"
MUTED_SLATE = "#1E293B"
DIM_LINE = "#334155"
BLUE_ACCENT = "#38BDF8"
BLUE_CORE = "#E0F2FE"

config.background_color = BG_COLOR


def add_glow(mobject: VMobject, color: str = BLUE_ACCENT, base_width: float = 2.5) -> VGroup:
    """Create a soft multi-layered vector glow behind a stroked VMobject."""
    layers = VGroup()
    for extra_w, alpha in [(14, 0.06), (8, 0.14), (3.5, 0.30)]:
        glow = mobject.copy()
        glow.set_fill(opacity=0)
        glow.set_stroke(color=color, width=base_width + extra_w, opacity=alpha)
        layers.add(glow)
    core = mobject.copy()
    core.set_stroke(color=color, width=base_width, opacity=1.0)
    layers.add(core)
    return layers


def build_laptop(pos: np.ndarray) -> tuple[VGroup, RoundedRectangle]:
    """Build a minimalist flat-vector laptop icon."""
    screen_outer = RoundedRectangle(
        corner_radius=0.1, width=1.6, height=1.05,
        stroke_color=WHITE_TEXT, stroke_width=2.5, fill_color="#0B1120", fill_opacity=1.0
    )
    screen_inner = RoundedRectangle(
        corner_radius=0.05, width=1.4, height=0.85,
        stroke_color=DIM_LINE, stroke_width=1.2, fill_color="#0F172A", fill_opacity=1.0
    )
    base = RoundedRectangle(
        corner_radius=0.05, width=1.95, height=0.14,
        stroke_color=WHITE_TEXT, stroke_width=2.2, fill_color="#0B1120", fill_opacity=1.0
    )
    base.next_to(screen_outer, DOWN, buff=0.06)
    group = VGroup(screen_outer, screen_inner, base).move_to(pos)
    return group, screen_inner


def build_dns_node(pos: np.ndarray) -> tuple[VGroup, RegularPolygon]:
    """Build a minimalist hexagonal DNS / Router node."""
    hex_outer = RegularPolygon(
        n=6, radius=0.62,
        stroke_color=WHITE_TEXT, stroke_width=2.5, fill_color="#0B1120", fill_opacity=1.0
    ).rotate(PI / 6)
    dot_center = Dot(radius=0.09, color=BLUE_ACCENT)
    ring_inner = Circle(radius=0.28, stroke_color=DIM_LINE, stroke_width=1.5)
    group = VGroup(hex_outer, ring_inner, dot_center).move_to(pos)
    return group, hex_outer


def build_server(pos: np.ndarray) -> tuple[VGroup, list[RoundedRectangle]]:
    """Build a minimalist 3-tier server stack icon."""
    tiers = []
    for i in range(3):
        box = RoundedRectangle(
            corner_radius=0.08, width=1.55, height=0.38,
            stroke_color=WHITE_TEXT, stroke_width=2.4, fill_color="#0B1120", fill_opacity=1.0
        )
        box.shift(UP * (0.48 - i * 0.48))
        led = Dot(radius=0.045, color=DIM_LINE).move_to(box.get_left() + RIGHT * 0.22)
        line = Line(
            box.get_left() + RIGHT * 0.42,
            box.get_right() + LEFT * 0.22,
            stroke_color=DIM_LINE, stroke_width=1.6
        )
        tiers.append(VGroup(box, led, line))
    group = VGroup(*tiers).move_to(pos)
    boxes = [t[0] for t in tiers]
    return group, boxes


def make_packet(color: str = BLUE_ACCENT) -> VGroup:
    """Create a glowing circular data packet."""
    outer = Dot(radius=0.16, color=color).set_opacity(0.25)
    mid = Dot(radius=0.10, color=color).set_opacity(0.6)
    core = Dot(radius=0.055, color=BLUE_CORE).set_opacity(1.0)
    return VGroup(outer, mid, core)


class HowTheInternetWorks(Scene):
    def construct(self):
        left_pos = LEFT * 4.5
        mid_pos = ORIGIN
        right_pos = RIGHT * 4.5

        laptop, laptop_screen = build_laptop(left_pos)
        dns_node, dns_hex = build_dns_node(mid_pos)
        server, server_boxes = build_server(right_pos)

        label_font = "DejaVu Sans"
        you_lbl = Text("YOU", font=label_font, font_size=22, color=WHITE_TEXT).next_to(laptop, DOWN, buff=0.35)
        dns_lbl = Text("DNS / ROUTER", font=label_font, font_size=22, color=WHITE_TEXT).next_to(dns_node, DOWN, buff=0.38)
        srv_lbl = Text("SERVER", font=label_font, font_size=22, color=WHITE_TEXT).next_to(server, DOWN, buff=0.35)

        req_lbl = Text("REQUEST", font=label_font, font_size=20, color=BLUE_ACCENT).move_to(UP * 1.35 + LEFT * 2.25)
        pkt_lbl = Text("PACKETS", font=label_font, font_size=20, color=BLUE_ACCENT).move_to(UP * 1.55 + RIGHT * 2.25)
        res_lbl = Text("RESPONSE", font=label_font, font_size=20, color=BLUE_ACCENT).move_to(DOWN * 1.45)
        title_lbl = Text("HOW THE INTERNET WORKS", font=label_font, font_size=32, color=WHITE_TEXT).to_edge(UP, buff=0.65)

        p_laptop_out = laptop.get_right() + RIGHT * 0.15
        p_dns_in = dns_node.get_left() + LEFT * 0.12
        p_dns_out = dns_node.get_right() + RIGHT * 0.12
        p_server_in = server.get_left() + LEFT * 0.15

        line_req = Line(p_laptop_out, p_dns_in, stroke_color=DIM_LINE, stroke_width=2.2)
        glow_req = add_glow(line_req, color=BLUE_ACCENT, base_width=2.2)

        branch_top = CubicBezier(
            p_dns_out,
            p_dns_out + RIGHT * 1.1 + UP * 0.95,
            p_server_in + LEFT * 1.1 + UP * 0.95,
            p_server_in + UP * 0.48,
            stroke_color=DIM_LINE, stroke_width=1.8
        )
        branch_mid = Line(p_dns_out, p_server_in, stroke_color=DIM_LINE, stroke_width=2.2)
        branch_bot = CubicBezier(
            p_dns_out,
            p_dns_out + RIGHT * 1.1 + DOWN * 0.95,
            p_server_in + LEFT * 1.1 + DOWN * 0.95,
            p_server_in + DOWN * 0.48,
            stroke_color=DIM_LINE, stroke_width=1.8
        )
        glow_mid = add_glow(branch_mid, color=BLUE_ACCENT, base_width=2.2)

        return_path = Line(p_server_in, p_laptop_out, stroke_color=BLUE_ACCENT, stroke_width=2.5)

        # BEAT 1 (0.0s - 1.8s)
        self.play(
            FadeIn(laptop, shift=UP * 0.15),
            FadeIn(you_lbl, shift=UP * 0.1),
            run_time=0.8, rate_func=smooth
        )
        pulse_ring = Circle(radius=0.15, stroke_color=BLUE_ACCENT, stroke_width=2.5).move_to(p_laptop_out)
        pkt_req = make_packet().move_to(p_laptop_out)
        self.play(
            FadeIn(pkt_req, scale=0.5),
            pulse_ring.animate.scale(3.2).set_stroke(opacity=0),
            FadeIn(req_lbl, shift=UP * 0.1),
            run_time=1.0, rate_func=smooth
        )
        self.remove(pulse_ring)

        # BEAT 2 (1.8s - 4.2s)
        self.play(
            Create(line_req),
            Create(glow_req),
            MoveAlongPath(pkt_req, line_req),
            run_time=0.9, rate_func=smooth
        )
        dns_ring = RegularPolygon(n=6, radius=0.62, stroke_color=BLUE_ACCENT, stroke_width=2.5).rotate(PI / 6).move_to(mid_pos)
        self.play(
            FadeIn(dns_node, scale=0.85),
            FadeIn(dns_lbl, shift=UP * 0.1),
            FadeOut(pkt_req, scale=0.4),
            dns_ring.animate.scale(1.55).set_stroke(opacity=0),
            run_time=0.7, rate_func=smooth
        )
        self.remove(dns_ring)

        self.play(
            LaggedStart(
                Create(branch_top),
                Create(branch_mid),
                Create(branch_bot),
                lag_ratio=0.15
            ),
            FadeOut(req_lbl, shift=UP * 0.1),
            run_time=0.8, rate_func=smooth
        )

        # BEAT 3 (4.2s - 6.8s)
        self.play(
            FadeIn(server, shift=UP * 0.15),
            FadeIn(srv_lbl, shift=UP * 0.1),
            FadeIn(pkt_lbl, shift=UP * 0.1),
            run_time=0.7, rate_func=smooth
        )

        pkt1 = make_packet().move_to(p_dns_out)
        pkt2 = make_packet().move_to(p_dns_out)
        pkt3 = make_packet().move_to(p_dns_out)

        self.play(
            FadeIn(glow_mid),
            LaggedStart(
                MoveAlongPath(pkt1, branch_top),
                MoveAlongPath(pkt2, branch_mid),
                MoveAlongPath(pkt3, branch_bot),
                lag_ratio=0.18
            ),
            run_time=1.5, rate_func=smooth
        )
        self.play(
            FadeOut(pkt1), FadeOut(pkt2), FadeOut(pkt3),
            FadeOut(pkt_lbl, shift=UP * 0.1),
            run_time=0.4, rate_func=smooth
        )

        # BEAT 4 (6.8s - 9.0s)
        server_glow = VGroup(*[add_glow(b, color=BLUE_ACCENT, base_width=2.4) for b in server_boxes])
        self.play(
            FadeIn(server_glow),
            FadeIn(res_lbl, shift=UP * 0.1),
            run_time=0.5, rate_func=smooth
        )

        pkt_res = make_packet(color=BLUE_ACCENT).move_to(p_server_in)
        self.play(
            MoveAlongPath(pkt_res, return_path),
            run_time=1.2, rate_func=smooth
        )
        self.play(
            FadeOut(pkt_res),
            laptop_screen.animate.set_stroke(color=BLUE_ACCENT, width=2.4).set_fill(color="#0C2D48", opacity=0.85),
            FadeOut(res_lbl, shift=DOWN * 0.1),
            run_time=0.5, rate_func=smooth
        )

        # BEAT 5 (9.0s - 10.0s)
        self.play(
            FadeIn(title_lbl, shift=DOWN * 0.12),
            glow_req.animate.set_opacity(0.35),
            glow_mid.animate.set_opacity(0.35),
            server_glow.animate.set_opacity(0.45),
            run_time=0.6, rate_func=smooth
        )
        self.wait(0.4)
