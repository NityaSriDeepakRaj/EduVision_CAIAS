from manim import *

class AutoTeach(Scene):
    def construct(self):
        # 1) TITLE
        title = Text("Binary Search", font_size=72, color=YELLOW).to_edge(UP)
        subtitle = Text("Fast searching in a sorted list", font_size=32).next_to(title, DOWN)
        self.play(Write(title), FadeIn(subtitle))
        self.wait(2)
        self.play(FadeOut(subtitle))

        # 2) CONCEPT INTRO
        concept = VGroup(
            Text("Binary Search works like finding a word in a dictionary:", font_size=28),
            Text("open in the middle, then go left or right.", font_size=28)
        ).arrange(DOWN, buff=0.3).next_to(title, DOWN, buff=0.6)
        self.play(Write(concept))
        self.wait(2)
        self.play(FadeOut(concept))

        # 3) STEP-BY-STEP DETAILED ANIMATION
        # Array
        values = [3, 7, 9, 12, 15, 18, 22, 25, 30, 35]
        target = 18
        target_text = Text(f"Target: {target}", font_size=36, color=GREEN).to_edge(LEFT).shift(UP*2)
        self.play(Write(target_text))

        squares = VGroup(*[Square(side_length=1.2).add(Text(str(v), font_size=32)) for v in values])
        squares.arrange(RIGHT, buff=0.05).next_to(title, DOWN, buff=1.2)
        self.play(Create(squares))
        self.wait(1)

        # Pointers
        low = 0
        high = len(values) - 1
        low_arrow = Arrow(start=DOWN, end=UP, color=BLUE).scale(0.8).next_to(squares[low], DOWN, buff=0.3)
        high_arrow = Arrow(start=DOWN, end=UP, color=RED).scale(0.8).next_to(squares[high], DOWN, buff=0.3)
        low_label = Text("low", font_size=24, color=BLUE).next_to(low_arrow, DOWN)
        high_label = Text("high", font_size=24, color=RED).next_to(high_arrow, DOWN)
        self.play(Create(low_arrow), Write(low_label))
        self.play(Create(high_arrow), Write(high_label))
        self.wait(1)

        # Search loop
        while low <= high:
            mid = (low + high) // 2
            mid_arrow = Arrow(start=DOWN, end=UP, color=YELLOW).scale(0.8).next_to(squares[mid], DOWN, buff=0.3)
            mid_label = Text("mid", font_size=24, color=YELLOW).next_to(mid_arrow, DOWN)
            self.play(Create(mid_arrow), Write(mid_label))
            self.wait(1)

            # Highlight comparison
            self.play(squares[mid].animate.set_fill(YELLOW, opacity=0.4))
            self.wait(1)

            if values[mid] == target:
                # Found
                self.play(squares[mid].animate.set_fill(GREEN, opacity=0.6))
                found_text = Text("Found it!", font_size=36, color=GREEN).next_to(squares, DOWN, buff=1.5)
                self.play(Write(found_text))
                self.wait(2)
                break
            elif values[mid] < target:
                # Go right
                self.play(squares[mid].animate.set_fill(WHITE, opacity=0.3))
                explain = Text("18 > mid, move low to mid + 1", font_size=26).next_to(squares, DOWN, buff=1.5)
                self.play(Write(explain))
                self.wait(2)
                low = mid + 1
                new_low_arrow = Arrow(start=DOWN, end=UP, color=BLUE).scale(0.8).next_to(squares[low], DOWN, buff=0.3)
                self.play(Transform(low_arrow, new_low_arrow), low_label.animate.next_to(new_low_arrow, DOWN))
                self.play(FadeOut(explain))
            else:
                # Go left
                self.play(squares[mid].animate.set_fill(WHITE, opacity=0.3))
                explain = Text("18 < mid, move high to mid - 1", font_size=26).next_to(squares, DOWN, buff=1.5)
                self.play(Write(explain))
                self.wait(2)
                high = mid - 1
                new_high_arrow = Arrow(start=DOWN, end=UP, color=RED).scale(0.8).next_to(squares[high], DOWN, buff=0.3)
                self.play(Transform(high_arrow, new_high_arrow), high_label.animate.next_to(new_high_arrow, DOWN))
                self.play(FadeOut(explain))

            self.play(FadeOut(mid_arrow), FadeOut(mid_label))

        # 4) FINAL SUMMARY
        summary = VGroup(
            Text("Binary Search repeatedly halves the search space.", font_size=28),
            Text("Time complexity: O(log n)", font_size=28, color=YELLOW)
        ).arrange(DOWN, buff=0.3).next_to(squares, DOWN, buff=1.5)
        self.play(Write(summary))
        self.wait(3)
        self.play(FadeOut(summary), FadeOut(found_text), FadeOut(target_text), FadeOut(squares), FadeOut(low_arrow), FadeOut(high_arrow), FadeOut(low_label), FadeOut(high_label), FadeOut(title))