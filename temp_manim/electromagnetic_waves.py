from manim import *

class AutoTeach(Scene):
    def construct(self):
        # 1) TITLE
        title = Text("Electromagnetic Waves", font_size=60, color=YELLOW)
        subtitle = Text("Electric & Magnetic fields dancing together", font_size=30)
        subtitle.next_to(title, DOWN)
        self.play(Write(title), FadeIn(subtitle))
        self.wait(2)
        self.play(FadeOut(title), FadeOut(subtitle))

        # 2) CONCEPT INTRODUCTION
        intro = Text("What is an EM wave?", font_size=40)
        self.play(Write(intro))
        self.wait(1)
        self.play(intro.animate.to_edge(UP))

        # Simple explanation text
        explanation = Text(
            "A self-propagating wave of oscillating electric and magnetic fields",
            font_size=28,
            color=WHITE
        )
        explanation.next_to(intro, DOWN, buff=0.5)
        self.play(Write(explanation))
        self.wait(2)
        self.play(FadeOut(intro), FadeOut(explanation))

        # 3) STEP-BY-STEP DETAILED ANIMATION

        # Axes
        axes = NumberPlane(
            x_range=[-4, 4, 1],
            y_range=[-2, 2, 1],
            x_length=8,
            y_length=4,
            background_line_style={"stroke_opacity": 0.3}
        )
        self.play(Create(axes))
        self.wait(1)

        # Labels
        x_label = MathTex("x", font_size=30).next_to(axes, RIGHT)
        y_label = MathTex("y", font_size=30).next_to(axes, UP)
        self.play(Write(x_label), Write(y_label))

        # Electric field wave
        e_wave = axes.plot(
            lambda x: np.sin(PI * x),
            x_range=[-4, 4],
            color=BLUE
        )
        e_label = MathTex("\\vec{E}", color=BLUE, font_size=36)
        e_label.next_to(e_wave, UP, buff=0.2)
        self.play(Create(e_wave))
        self.play(Write(e_label))
        self.wait(1)

        # Magnetic field wave
        b_wave = axes.plot(
            lambda x: np.sin(PI * x + PI / 2),
            x_range=[-4, 4],
            color=RED
        )
        b_label = MathTex("\\vec{B}", color=RED, font_size=36)
        b_label.next_to(b_wave, DOWN, buff=0.2)
        self.play(Create(b_wave))
        self.play(Write(b_label))
        self.wait(1)

        # Animate wave moving
        for i in range(3):
            new_e = axes.plot(
                lambda x: np.sin(PI * x + i * PI / 4),
                x_range=[-4, 4],
                color=BLUE
            )
            new_b = axes.plot(
                lambda x: np.sin(PI * x + PI / 2 + i * PI / 4),
                x_range=[-4, 4],
                color=RED
            )
            self.play(
                Transform(e_wave, new_e),
                Transform(b_wave, new_b),
                run_time=1
            )
            self.wait(0.5)

        # Show oscillating field vectors
        field_vectors = VGroup()
        for x in np.arange(-3, 3.5, 1):
            # Electric vector (vertical)
            e_vec = Arrow(
                start=axes.c2p(x, 0),
                end=axes.c2p(x, np.sin(PI * x)),
                color=BLUE,
                buff=0
            )
            # Magnetic vector (out of plane)
            b_vec = Dot(
                point=axes.c2p(x, 0),
                color=RED,
                radius=0.15
            )
            field_vectors.add(VGroup(e_vec, b_vec))
        self.play(
            *[Create(vec) for vec in field_vectors],
            run_time=2
        )
        self.wait(1)

        # Highlight perpendicular fields
        perp_text = Text("E ⊥ B ⊥ direction of travel", font_size=28, color=YELLOW)
        perp_text.to_edge(DOWN)
        self.play(Write(perp_text))
        self.wait(2)

        # Fade out detailed axes
        self.play(
            FadeOut(axes),
            FadeOut(x_label),
            FadeOut(y_label),
            FadeOut(e_wave),
            FadeOut(b_wave),
            FadeOut(e_label),
            FadeOut(b_label),
            FadeOut(perp_text),
            *[FadeOut(vec) for vec in field_vectors]
        )

        # 4) FINAL SUMMARY
        summary = Text("Key takeaways", font_size=40, color=YELLOW)
        self.play(Write(summary))
        self.wait(1)
        self.play(summary.animate.to_edge(UP))

        # Bullets
        bullet1 = Text("• EM waves consist of oscillating E and B fields", font_size=30)
        bullet1.next_to(summary, DOWN, aligned_edge=LEFT, buff=0.5)
        self.play(Write(bullet1))
        self.wait(1)

        bullet2 = Text("• Fields are perpendicular to each other", font_size=30)
        bullet2.next_to(bullet1, DOWN, aligned_edge=LEFT)
        self.play(Write(bullet2))
        self.wait(1)

        bullet3 = Text("• They travel at the speed of light", font_size=30)
        bullet3.next_to(bullet2, DOWN, aligned_edge=LEFT)
        self.play(Write(bullet3))
        self.wait(2)

        self.play(
            FadeOut(summary),
            FadeOut(bullet1),
            FadeOut(bullet2),
            FadeOut(bullet3)
        )

        # End card
        end = Text("Thanks for watching!", font_size=50)
        self.play(Write(end))
        self.wait(2)
        self.play(FadeOut(end))