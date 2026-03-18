from manim import *

class AutoTeach(Scene):
    def construct(self):
        # Strong title
        title = Text("Bubble Sort Algorithm", font_size=64)
        self.play(Write(title))
        self.wait(2)
        self.play(FadeOut(title))

        # Concept introduction
        intro = Text("A simple sorting algorithm that repeatedly steps through the list, compares adjacent elements and swaps them if they are in the wrong order.")
        intro.next_to(UP, 2*UP)
        self.play(FadeIn(intro))
        self.wait(2)
        self.play(FadeOut(intro))

        # Create the array
        numbers = [64, 34, 25, 12, 22, 11, 90]
        squares = VGroup()
        for i, num in enumerate(numbers):
            square = Square(color=BLUE).scale(0.5)
            text = Text(str(num), font_size=36).move_to(square.get_center())
            squares.add(VGroup(square, text))
        squares.arrange(RIGHT, buff=0.5).center().shift(UP)
        self.play(FadeIn(squares))

        # Highlight comparisons and animate swaps
        for _ in range(len(numbers)):
            for i in range(len(numbers) - 1):
                comparison = Line(squares[i].get_right(), squares[i+1].get_left(), color=YELLOW)
                self.play(Create(comparison), squares[i].animate.set_color(RED), squares[i+1].animate.set_color(RED))
                self.wait(1)
                if numbers[i] > numbers[i+1]:
                    self.play(Transform(numbers[i], numbers[i+1]), Transform(numbers[i+1], numbers[i]))
                    number_text1 = Text(str(numbers[i]), font_size=36).move_to(squares[i].get_center())
                    number_text2 = Text(str(numbers[i+1]), font_size=36).move_to(squares[i+1].get_center())
                    self.play(Transform(squares[i][1], number_text1), Transform(squares[i+1][1], number_text2))
                self.play(FadeOut(comparison), squares[i].animate.set_color(BLUE), squares[i+1].animate.set_color(BLUE))
                self.wait(1)

        # Final summary
        summary = Text("Bubble Sort sorts the array by repeatedly comparing and swapping adjacent elements.", font_size=36)
        summary.next_to(DOWN, 2*DOWN)
        self.play(Write(summary))
        self.wait(2)
        self.play(FadeOut(summary))
        self.play(FadeOut(squares))
        self.wait(1)