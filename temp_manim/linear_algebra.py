from manim import *

class AutoTeach(Scene):
    def construct(self):
        # -----------------------------
        # 1. STRONG TITLE (2-3 s)
        # -----------------------------
        title = Text("Vectors in 60 Seconds", font_size=72, color=YELLOW)
        subtitle = Text("Linear Algebra Basics", font_size=36).next_to(title, DOWN)
        self.play(Write(title), run_time=1.5)
        self.play(FadeIn(subtitle), run_time=1)
        self.wait(1)
        self.play(FadeOut(title), FadeOut(subtitle))
        self.wait(0.5)

        # -----------------------------
        # 2. CONCEPT INTRODUCTION
        # -----------------------------
        what_is = Text("What's a vector?", font_size=48).to_edge(UP)
        self.play(Write(what_is))
        self.wait(1)

        definition = Text(
            "A vector is an arrow with both direction AND length",
            font_size=28,
            color=BLUE
        ).next_to(what_is, DOWN, buff=0.5)
        self.play(FadeIn(definition))
        self.wait(2)

        # -----------------------------
        # 3. STEP-BY-STEP DETAILED ANIMATION
        # -----------------------------
        plane = NumberPlane(
            x_range=[-4, 4, 1],
            y_range=[-3, 3, 1],
            background_line_style={"stroke_opacity": 0.4}
        )
        self.play(Create(plane), run_time=1.5)
        self.wait(0.5)

        # Vector v = (2,1)
        start = Dot(ORIGIN, color=WHITE)
        end = Dot(np.array([2, 1, 0]), color=YELLOW)
        vec = Arrow(
            ORIGIN,
            end.get_center(),
            buff=0,
            color=YELLOW,
            stroke_width=6,
            tip_length=0.25
        )
        label_v = MathTex(r"\vec{v} = \begin{bmatrix}2\\1\end{bmatrix}", font_size=36)
        label_v.next_to(end, UR, buff=0.3)

        self.play(Create(start), Create(end), Create(vec), run_time=1)
        self.play(FadeIn(label_v))
        self.wait(1.5)

        # Highlight x-component
        x_line = Line(ORIGIN, np.array([2, 0, 0]), color=RED, stroke_width=5)
        x_brace = Brace(x_line, DOWN, color=RED)
        x_text = MathTex("x=2", color=RED).next_to(x_brace, DOWN, buff=0.1)
        self.play(Create(x_line), GrowFromCenter(x_brace), FadeIn(x_text))
        self.wait(1.5)

        # Highlight y-component
        y_line = Line(np.array([2, 0, 0]), end.get_center(), color=GREEN, stroke_width=5)
        y_brace = Brace(y_line, RIGHT, color=GREEN)
        y_text = MathTex("y=1", color=GREEN).next_to(y_brace, RIGHT, buff=0.1)
        self.play(Create(y_line), GrowFromCenter(y_brace), FadeIn(y_text))
        self.wait(1.5)

        # -----------------------------
        # 4. FINAL SUMMARY
        # -----------------------------
        summary = Text(
            "Vectors = Numbers + Geometry",
            font_size=40,
            color=YELLOW
        ).to_edge(DOWN)
        self.play(Write(summary))
        self.wait(2)

        # Fade everything out
        self.play(FadeOut(*self.mobjects))
        self.wait(0.5)