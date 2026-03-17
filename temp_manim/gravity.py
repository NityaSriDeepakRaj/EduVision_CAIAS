from manim import *

class AutoTeach(Scene):
    def construct(self):
        title = Text('Topic: gravity')
        self.play(Write(title))
        self.wait(1)
        self.play(FadeOut(title))
