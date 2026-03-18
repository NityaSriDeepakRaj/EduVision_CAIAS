from manim import *

class AutoTeach(Scene):
    def construct(self):
        # Title
        title = Text("Simple Circle")
        title.to_edge(UP)
        self.play(Write(title))
        self.wait(2)

        # Introduction
        introduction = Text("A circle is a shape where every point is equidistant from a fixed point called the center.")
        introduction.next_to(title, DOWN)
        self.play(Write(introduction))
        self.wait(2)

        # Step-by-step explanation
        self.play(FadeOut(introduction))
        explanation = Text("To create a circle, we need to define its center and radius.")
        explanation.next_to(title, DOWN)
        self.play(Write(explanation))
        self.wait(1)

        # Center of the circle
        center_text = Text("Center")
        center_text.next_to(explanation, DOWN)
        self.play(Write(center_text))
        center_dot = Dot()
        center_dot.next_to(center_text, RIGHT)
        self.play(Create(center_dot))
        self.wait(1)

        # Radius of the circle
        radius_text = Text("Radius")
        radius_text.next_to(center_text, DOWN)
        self.play(Write(radius_text))
        radius_arrow = Arrow(start=center_dot, end=RIGHT)
        radius_arrow.next_to(radius_text, RIGHT)
        self.play(Create(radius_arrow))
        self.wait(2)

        # Circle creation
        self.play(FadeOut(center_text), FadeOut(radius_text), FadeOut(radius_arrow))
        circle = Circle()
        circle.next_to(center_dot, RIGHT)
        self.play(Create(circle))
        self.wait(2)

        # Highlighting the circle
        highlight_circle = circle.copy()
        highlight_circle.set_color(YELLOW)
        self.play(Transform(circle, highlight_circle))
        self.wait(1)

        # Final summary
        self.play(FadeOut(circle), FadeOut(center_dot))
        summary = Text("In summary, a circle is a shape with a fixed center and radius, where every point is equidistant from the center.")
        summary.next_to(title, DOWN)
        self.play(Write(summary))
        self.wait(2)
        self.play(FadeOut(*self.mobjects))

This script creates a 60-90 second video that explains the concept of a simple circle, including its center and radius, and gradually builds up to the creation of a circle. It uses a mix of text explanations, visual representations, and animations to engage the viewer and help them understand the concept.