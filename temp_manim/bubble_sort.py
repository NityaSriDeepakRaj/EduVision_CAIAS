from manim import *

class AutoTeach(Scene):
    def construct(self):
        # -----------------------------
        # 1. Title (2–3 sec)
        # -----------------------------
        title = Text("Bubble Sort", font_size=72, color=YELLOW)
        subtitle = Text("A gentle introduction", font_size=36, color=WHITE).next_to(title, DOWN)
        self.play(Write(title), FadeIn(subtitle))
        self.wait(2)
        self.play(FadeOut(title), FadeOut(subtitle))
        self.wait(0.5)

        # -----------------------------
        # 2. Concept introduction
        # -----------------------------
        concept = Text("Bubble Sort repeatedly steps through the list,", font_size=30)
        concept2 = Text("compares adjacent elements and swaps them if they are in the wrong order.",
                        font_size=28).next_to(concept, DOWN)
        concept_grp = VGroup(concept, concept2).to_edge(UP)
        self.play(Write(concept_grp))
        self.wait(2)

        # -----------------------------
        # 3. Visual array
        # -----------------------------
        array = [7, 3, 1, 4, 2]
        colors = [RED, GREEN, BLUE, YELLOW, PURPLE]
        squares = VGroup(*[
            Square(side_length=1, color=WHITE).set_fill(colors[i], opacity=0.8)
            for i in range(len(array))
        ]).arrange(RIGHT, buff=0.2).shift(UP * 1.5)
        numbers = VGroup(*[
            Text(str(array[i]), font_size=36).move_to(squares[i].get_center())
            for i in range(len(array))
        ])
        self.play(Create(squares), FadeIn(numbers))
        self.wait(1)

        # -----------------------------
        # 4. Step-by-step animation
        # -----------------------------
        # Pass 1
        self.play(Indicate(squares[0], scale_factor=1.2), Indicate(squares[1], scale_factor=1.2))
        self.wait(1)
        # 7 and 3 -> swap
        self.play(
            squares[0].animate.shift(RIGHT * 1.2),
            squares[1].animate.shift(LEFT * 1.2),
            numbers[0].animate.shift(RIGHT * 1.2),
            numbers[1].animate.shift(LEFT * 1.2),
        )
        squares[0], squares[1] = squares[1], squares[0]
        numbers[0], numbers[1] = numbers[1], numbers[0]
        self.wait(1)

        # 7 and 1 -> swap
        self.play(Indicate(squares[1], scale_factor=1.2), Indicate(squares[2], scale_factor=1.2))
        self.wait(1)
        self.play(
            squares[1].animate.shift(RIGHT * 1.2),
            squares[2].animate.shift(LEFT * 1.2),
            numbers[1].animate.shift(RIGHT * 1.2),
            numbers[2].animate.shift(LEFT * 1.2),
        )
        squares[1], squares[2] = squares[2], squares[1]
        numbers[1], numbers[2] = numbers[2], numbers[1]
        self.wait(1)

        # 7 and 4 -> swap
        self.play(Indicate(squares[2], scale_factor=1.2), Indicate(squares[3], scale_factor=1.2))
        self.wait(1)
        self.play(
            squares[2].animate.shift(RIGHT * 1.2),
            squares[3].animate.shift(LEFT * 1.2),
            numbers[2].animate.shift(RIGHT * 1.2),
            numbers[3].animate.shift(LEFT * 1.2),
        )
        squares[2], squares[3] = squares[3], squares[2]
        numbers[2], numbers[3] = numbers[3], numbers[2]
        self.wait(1)

        # 7 and 2 -> swap
        self.play(Indicate(squares[3], scale_factor=1.2), Indicate(squares[4], scale_factor=1.2))
        self.wait(1)
        self.play(
            squares[3].animate.shift(RIGHT * 1.2),
            squares[4].animate.shift(LEFT * 1.2),
            numbers[3].animate.shift(RIGHT * 1.2),
            numbers[4].animate.shift(LEFT * 1.2),
        )
        squares[3], squares[4] = squares[4], squares[3]
        numbers[3], numbers[4] = numbers[4], numbers[3]
        self.wait(1)

        # Highlight sorted element
        self.play(squares[4].animate.set_fill(GRAY, opacity=0.8))
        self.wait(1)

        # Pass 2
        self.play(Indicate(squares[0], scale_factor=1.2), Indicate(squares[1], scale_factor=1.2))
        self.wait(1)
        # 3 and 1 -> swap
        self.play(
            squares[0].animate.shift(RIGHT * 1.2),
            squares[1].animate.shift(LEFT * 1.2),
            numbers[0].animate.shift(RIGHT * 1.2),
            numbers[1].animate.shift(LEFT * 1.2),
        )
        squares[0], squares[1] = squares[1], squares[0]
        numbers[0], numbers[1] = numbers[1], numbers[0]
        self.wait(1)

        # 3 and 4 -> no swap
        self.play(Indicate(squares[1], scale_factor=1.2), Indicate(squares[2], scale_factor=1.2))
        self.wait(1)

        # 4 and 2 -> swap
        self.play(Indicate(squares[2], scale_factor=1.2), Indicate(squares[3], scale_factor=1.2))
        self.wait(1)
        self.play(
            squares[2].animate.shift(RIGHT * 1.2),
            squares[3].animate.shift(LEFT * 1.2),
            numbers[2].animate.shift(RIGHT * 1.2),
            numbers[3].animate.shift(LEFT * 1.2),
        )
        squares[2], squares[3] = squares[3], squares[2]
        numbers[2], numbers[3] = numbers[3], numbers[2]
        self.wait(1)

        # Highlight sorted elements
        self.play(
            squares[3].animate.set_fill(GRAY, opacity=0.8),
            squares[4].animate.set_fill(GRAY, opacity=0.8)
        )
        self.wait(1)

        # Pass 3
        self.play(Indicate(squares[0], scale_factor=1.2), Indicate(squares[1], scale_factor=1.2))
        self.wait(1)
        # 1 and 3 -> no swap
        self.wait(1)

        # 3 and 2 -> swap
        self.play(Indicate(squares[1], scale_factor=1.2), Indicate(squares[2], scale_factor=1.2))
        self.wait(1)
        self.play(
            squares[1].animate.shift(RIGHT * 1.2),
            squares[2].animate.shift(LEFT * 1.2),
            numbers[1].animate.shift(RIGHT * 1.2),
            numbers[2].animate.shift(LEFT * 1.2),
        )
        squares[1], squares[2] = squares[2], squares[1]
        numbers[1], numbers[2] = numbers[2], numbers[1]
        self.wait(1)

        # Highlight sorted elements
        self.play(
            squares[2].animate.set_fill(GRAY, opacity=0.8),
            squares[3].animate.set_fill(GRAY, opacity=0.8),
            squares[4].animate.set_fill(GRAY, opacity=0.8)
        )
        self.wait(1)

        # Pass 4
        self.play(Indicate(squares[0], scale_factor=1.2), Indicate(squares[1], scale_factor=1.2))
        self.wait(1)
        # 1 and 2 -> no swap
        self.wait(1)

        # All sorted
        self.play(
            squares[0].animate.set_fill(GRAY, opacity=0.8),
            squares[1].animate.set_fill(GRAY, opacity=0.8)
        )
        self.wait(1)

        # -----------------------------
        # 5. Final summary
        # -----------------------------
        summary = Text("Sorted!", font_size=48, color=GREEN)
        summary.next_to(squares, DOWN, buff=1)
        self.play(Write(summary))
        self.wait(2)

        # Fade out everything
        self.play(FadeOut(*self.mobjects))
        self.wait(0.5)