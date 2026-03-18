from manim import *

class NewtonExplainer(Scene):
    def construct(self):
        # 1. Title card
        title = Text("Newton’s Laws of Motion", font_size=72, color=YELLOW)
        subtitle = Text("in 60 seconds", font_size=36).next_to(title, DOWN)
        self.play(Write(title), FadeIn(subtitle))
        self.wait(2)
        self.play(FadeOut(title), FadeOut(subtitle))
        self.wait(0.5)

        # 2. Concept introduction
        concept = Text("Objects change velocity only when a force acts on them", font_size=32).to_edge(UP)
        self.play(Write(concept))
        self.wait(2)

        # 3. Step-by-step animation
        # 3a. First Law – Inertia
        law1_text = Text("1st Law: Inertia", font_size=40, color=BLUE).to_edge(UP, buff=1.5)
        self.play(Write(law1_text))
        self.wait(1)

        # Create a cart on a track
        track = Line(LEFT*4, RIGHT*4, color=GRAY).shift(DOWN*0.5)
        cart = Rectangle(width=1.5, height=0.6, color=GREEN).move_to(track.get_start())
        self.play(Create(track), Create(cart))
        self.wait(1)

        # Move cart with constant velocity (no force)
        self.play(cart.animate(rate_func=linear).shift(RIGHT*6), run_time=3)
        self.wait(1)

        # 3b. Second Law – F = ma
        self.play(FadeOut(law1_text))
        law2_text = Text("2nd Law: F = m a", font_size=40, color=RED).to_edge(UP, buff=1.5)
        self.play(Write(law2_text))
        self.wait(1)

        # Show force arrow
        force_arrow = Arrow(start=cart.get_center(), end=cart.get_center()+RIGHT*2, color=RED, buff=0)
        force_label = MathTex("F", color=RED).next_to(force_arrow, UP)
        self.play(Create(force_arrow), Write(force_label))
        self.wait(1)

        # Accelerate cart
        self.play(
            cart.animate(rate_func=smooth).shift(RIGHT*4),
            force_arrow.animate.shift(RIGHT*4),
            force_label.animate.shift(RIGHT*4),
            run_time=2
        )
        self.wait(1)

        # 3c. Third Law – Action/Reaction
        self.play(FadeOut(law2_text), FadeOut(force_arrow), FadeOut(force_label))
        law3_text = Text("3rd Law: Action & Reaction", font_size=40, color=PURPLE).to_edge(UP, buff=1.5)
        self.play(Write(law3_text))
        self.wait(1)

        # Two blocks push each other
        block1 = Square(side_length=1, color=BLUE).shift(LEFT*2)
        block2 = Square(side_length=1, color=ORANGE).shift(RIGHT*2)
        self.play(Create(block1), Create(block2))
        self.wait(1)

        # Action/Reaction arrows
        action_arrow = Arrow(start=block1.get_right(), end=block1.get_right()+RIGHT*1.5, color=YELLOW, buff=0)
        reaction_arrow = Arrow(start=block2.get_left(), end=block2.get_left()+LEFT*1.5, color=YELLOW, buff=0)
        action_label = MathTex("F", color=YELLOW).next_to(action_arrow, UP)
        reaction_label = MathTex("-F", color=YELLOW).next_to(reaction_arrow, UP)

        self.play(
            Create(action_arrow),
            Create(reaction_arrow),
            Write(action_label),
            Write(reaction_label)
        )
        self.wait(2)

        # 4. Final summary
        self.play(FadeOut(law3_text), FadeOut(concept), FadeOut(track), FadeOut(cart), FadeOut(block1), FadeOut(block2),
                  FadeOut(action_arrow), FadeOut(reaction_arrow), FadeOut(action_label), FadeOut(reaction_label))
        summary = VGroup(
            Text("1. Inertia: objects resist change", font_size=32),
            Text("2. F = m a: acceleration ∝ force", font_size=32),
            Text("3. Forces come in pairs", font_size=32)
        ).arrange(DOWN, buff=0.4)
        self.play(Write(summary))
        self.wait(3)
        self.play(FadeOut(summary))