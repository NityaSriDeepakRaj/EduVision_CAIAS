from manim import *

class AutoTeach(Scene):
    def construct(self):
        title = Text('Topic: matrices')
        self.play(Write(title))
        self.wait(1)
        self.play(FadeOut(title))
