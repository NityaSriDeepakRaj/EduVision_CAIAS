from manim import *

class AutoTeach(Scene):
    def construct(self):
        # -----------------------------
        # 1. STRONG TITLE (2–3 s)
        # -----------------------------
        title = Text("Projectile Motion", font_size=72, color=YELLOW)
        subtitle = Text("Motion in Two Dimensions", font_size=36, color=WHITE).next_to(title, DOWN)
        self.play(Write(title), FadeIn(subtitle))
        self.wait(2)
        self.play(FadeOut(title), FadeOut(subtitle))

        # -----------------------------
        # 2. CONCEPT INTRO (simple)
        # -----------------------------
        intro = Text("A projectile moves under gravity with constant horizontal velocity", font_size=30)
        intro.to_edge(UP)
        self.play(Write(intro))
        self.wait(2)

        # -----------------------------
        # 3. STEP-BY-STEP DETAILED ANIMATION
        # -----------------------------
        # Axes
        axes = Axes(
            x_range=[0, 10, 1],
            y_range=[0, 5, 1],
            x_length=10,
            y_length=5,
            axis_config={"include_numbers": False}
        ).shift(DOWN * 0.5)
        x_label = MathTex("x").next_to(axes.x_axis, RIGHT)
        y_label = MathTex("y").next_to(axes.y_axis, UP)
        self.play(Create(axes), Write(x_label), Write(y_label))
        self.wait(1)

        # Initial values
        v0 = 5
        angle = 50 * DEGREES
        g = 9.8
        t_max = 2 * v0 * np.sin(angle) / g
        t_step = 0.2
        times = np.arange(0, t_max + t_step, t_step)

        # Path
        path = VMobject()
        path.set_stroke(color=BLUE, width=3)
        path_points = [
            axes.coords_to_point(
                v0 * t * np.cos(angle),
                v0 * t * np.sin(angle) - 0.5 * g * t**2
            )
            for t in times
        ]
        path.set_points_as_corners(path_points)
        self.play(Create(path), run_time=3)
        self.wait(1)

        # Projectile dot
        dot = Dot(point=path_points[0], color=RED)
        self.play(FadeIn(dot))

        # Velocity vectors
        def get_velocity_vector(t):
            vx = v0 * np.cos(angle)
            vy = v0 * np.sin(angle) - g * t
            vec = Arrow(
                start=axes.coords_to_point(
                    v0 * t * np.cos(angle),
                    v0 * t * np.sin(angle) - 0.5 * g * t**2
                ),
                end=axes.coords_to_point(
                    v0 * t * np.cos(angle) + vx,
                    v0 * t * np.sin(angle) - 0.5 * g * t**2 + vy
                ),
                buff=0,
                color=GREEN
            )
            return vec

        # Animate dot along path with velocity vectors
        for i, t in enumerate(times[:-1]):
            next_point = path_points[i + 1]
            vec = get_velocity_vector(t)
            self.play(
                dot.animate.move_to(next_point),
                Create(vec),
                run_time=0.2
            )
            if i > 0:
                self.remove(prev_vec)
            prev_vec = vec
        self.remove(prev_vec)
        self.wait(1)

        # Highlight horizontal and vertical motion
        h_line = DashedLine(
            start=axes.coords_to_point(0, 0),
            end=axes.coords_to_point(v0 * t_max * np.cos(angle), 0),
            color=YELLOW
        )
        v_line = DashedLine(
            start=axes.coords_to_point(v0 * t_max * np.cos(angle) / 2, 0),
            end=axes.coords_to_point(v0 * t_max * np.cos(angle) / 2, v0 * np.sin(angle)**2 / (2 * g)),
            color=ORANGE
        )
        self.play(Create(h_line), Create(v_line))
        self.wait(2)

        # -----------------------------
        # 4. FINAL SUMMARY
        # -----------------------------
        summary = VGroup(
            Text("Horizontal velocity: constant", font_size=28, color=YELLOW),
            Text("Vertical velocity: changes with gravity", font_size=28, color=ORANGE),
            Text("Path is a parabola", font_size=28, color=BLUE)
        ).arrange(DOWN, aligned_edge=LEFT).to_edge(DOWN)
        self.play(Write(summary))
        self.wait(3)

        # Fade out everything
        self.play(FadeOut(summary), FadeOut(intro), FadeOut(axes), FadeOut(x_label), FadeOut(y_label),
                  FadeOut(path), FadeOut(dot), FadeOut(h_line), FadeOut(v_line))
        self.wait(1)