from manim import *

class AutoTeach(Scene):
    def construct(self):
        # 1) Title
        title = Text("Projectile Motion", font_size=72).to_edge(UP)
        subtitle = Text("Motion under gravity", font_size=36).next_to(title, DOWN)
        self.play(Write(title), FadeIn(subtitle))
        self.wait(2)
        self.play(FadeOut(title), FadeOut(subtitle))

        # 2) Concept introduction
        concept = Text("A projectile follows a curved path called a parabola", font_size=36).to_edge(UP)
        self.play(Write(concept))
        self.wait(2)

        # 3) Step-by-step animation
        # Axes
        axes = Axes(
            x_range=[0, 10, 1],
            y_range=[0, 5, 1],
            axis_config={"include_numbers": True, "tip_width": 0.2, "tip_height": 0.2},
        ).scale(0.8).to_edge(DOWN, buff=1.2)
        axes_labels = axes.get_axis_labels(x_label="x", y_label="y")
        self.play(Create(axes), Write(axes_labels))
        self.wait(1)

        # Initial velocity vector
        v0_vec = Arrow(start=axes.c2p(0, 0), end=axes.c2p(3, 3), buff=0, color=YELLOW)
        v0_label = MathTex(r"\vec{v}_0", font_size=36).next_to(v0_vec.get_end(), UP)
        self.play(Create(v0_vec), Write(v0_label))
        self.wait(1)

        # Horizontal and vertical components
        v0_x = Arrow(start=axes.c2p(0, 0), end=axes.c2p(3, 0), buff=0, color=BLUE)
        v0_y = Arrow(start=axes.c2p(3, 0), end=axes.c2p(3, 3), buff=0, color=GREEN)
        v0_x_label = MathTex(r"v_{0x}", font_size=32, color=BLUE).next_to(v0_x, DOWN)
        v0_y_label = MathTex(r"v_{0y}", font_size=32, color=GREEN).next_to(v0_y, RIGHT)
        self.play(Create(v0_x), Create(v0_y), Write(v0_x_label), Write(v0_y_label))
        self.wait(1)

        # Fade components
        self.play(FadeOut(v0_x), FadeOut(v0_y), FadeOut(v0_x_label), FadeOut(v0_y_label))
        self.wait(1)

        # Trajectory path
        path_func = lambda t: axes.c2p(3 * t, 3 * t - 0.5 * 9.8 * t ** 2)
        path = VMobject()
        path.set_points_smoothly([path_func(t) for t in np.linspace(0, 1.2, 100)])
        path.set_color(PURPLE)
        self.play(Create(path))
        self.wait(1)

        # Moving projectile dot
        dot = Dot(color=RED).move_to(axes.c2p(0, 0))
        self.add(dot)
        self.wait(1)
        for t in np.linspace(0, 1.2, 60):
            self.play(dot.animate.move_to(path_func(t)), run_time=0.05)
        self.wait(1)

        # Remove trajectory and dot
        self.play(FadeOut(path), FadeOut(dot))

        # 4) Final summary
        summary = VGroup(
            Text("Key takeaways:", font_size=40),
            Text("• Horizontal velocity stays constant", font_size=32),
            Text("• Vertical velocity changes with gravity", font_size=32),
            Text("• Path is a parabola", font_size=32),
        ).arrange(DOWN, aligned_edge=LEFT).to_edge(UP)
        self.play(Write(summary))
        self.wait(4)

        self.play(FadeOut(summary), FadeOut(concept), FadeOut(axes), FadeOut(axes_labels), FadeOut(v0_vec), FadeOut(v0_label))