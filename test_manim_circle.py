from manim import *

class AutoTeach(Scene):       
    def construct(self):      
        circle = Circle()
        self.play(Create(circle))
        self.wait(1)
        self.play(FadeOut(circle))
