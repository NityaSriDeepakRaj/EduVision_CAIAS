from manim import *

class AutoTeach(Scene):
    def construct(self):
        # Strong title (2-3 sec)
        title = Text("Newton's First Law", font_size=60)
        self.play(Write(title))
        self.wait(2)
        self.play(FadeOut(title))

        # Concept introduction (simple explanation)
        intro = Text("An object at rest will remain at rest, and an object in motion will continue to move with a constant velocity, unless acted upon by an external force.", font_size=24)
        self.play(Write(intro))
        self.wait(5)
        self.play(FadeOut(intro))

        # STEP-BY-STEP detailed animation
        # Create a ball and a table
        table = Line(LEFT * 6, RIGHT * 6)
        self.play(Create(table))
        ball = Circle(radius=0.5, color=RED)
        self.play(FadeIn(ball, shift=UP))

        # Show the ball at rest
        rest_text = Text("At Rest", font_size=24)
        rest_text.next_to(ball, DOWN)
        self.play(Write(rest_text))
        self.wait(1)
        self.play(FadeOut(rest_text))

        # Introduce an external force (arrow)
        force_arrow = Arrow(LEFT * 2, RIGHT * 2, buff=0)
        self.play(Create(force_arrow))
        self.wait(1)

        # Animate the ball moving due to the external force
        self.play(ball.animate.shift(RIGHT * 3), run_time=2)
        motion_text = Text("In Motion", font_size=24)
        motion_text.next_to(ball, DOWN)
        self.play(Write(motion_text))
        self.wait(1)
        self.play(FadeOut(motion_text))

        # Show the ball continuing to move with constant velocity
        velocity_arrow = Arrow(RIGHT * 2, RIGHT * 4, buff=0, color=BLUE)
        self.play(Create(velocity_arrow))
        self.play(ball.animate.shift(RIGHT * 2), run_time=2)
        self.wait(1)

        # Remove old elements
        self.play(FadeOut(force_arrow, velocity_arrow, table, ball))

        # Final summary
        summary = Text("In summary, Newton's First Law states that an object's motion is influenced by external forces. If no external forces are applied, the object's velocity remains constant.", font_size=24)
        self.play(Write(summary))
        self.wait(5)
        self.play(FadeOut(summary))