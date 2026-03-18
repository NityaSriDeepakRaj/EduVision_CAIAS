from manim import *

class AutoTeach(Scene):
    def construct(self):
        # Title
        title = Text("Binary Search", font_size=72, color=YELLOW)
        subtitle = Text("The Fast Way to Find", font_size=36, color=WHITE).next_to(title, DOWN)
        self.play(Write(title), Write(subtitle))
        self.wait(2)
        self.play(FadeOut(title), FadeOut(subtitle))

        # Concept introduction
        concept = VGroup(
            Text("Binary Search works on SORTED arrays", font_size=32),
            Text("It halves the search space each step", font_size=32),
            Text("Time complexity: O(log n)", font_size=32, color=GREEN)
        ).arrange(DOWN).to_edge(UP)
        self.play(FadeIn(concept))
        self.wait(3)
        self.play(FadeOut(concept))

        # Create array
        arr = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
        squares = VGroup(*[
            Square(side_length=1).add(Text(str(num), font_size=24))
            for num in arr
        ]).arrange(RIGHT, buff=0).to_edge(UP, buff=1.5)
        self.play(Create(squares))
        self.wait(1)

        # Target value
        target_text = Text("Target: 23", font_size=36, color=RED).to_edge(LEFT).shift(UP*2)
        self.play(FadeIn(target_text))
        self.wait(1)

        # Binary search steps
        low, high = 0, len(arr) - 1
        found = False
        step_text = Text("", font_size=28).to_edge(DOWN)

        while low <= high and not found:
            mid = (low + high) // 2
            mid_text = Text(f"Mid index: {mid}", font_size=28, color=BLUE).next_to(target_text, DOWN, buff=0.5)
            self.play(FadeIn(mid_text))
            self.wait(1)

            # Highlight mid
            mid_square = squares[mid]
            self.play(mid_square.animate.scale(1.2).set_color(BLUE))
            self.wait(1)

            if arr[mid] == 23:
                found = True
                result = Text("Found!", font_size=36, color=GREEN).next_to(mid_text, DOWN, buff=0.5)
                self.play(FadeIn(result))
                self.wait(2)
                self.play(FadeOut(mid_text), FadeOut(result))
                break
            elif arr[mid] < 23:
                step = Text(f"{arr[mid]} < 23, search right", font_size=28).next_to(step_text, UP, buff=0.3)
                self.play(FadeIn(step))
                self.wait(1)
                # Fade out left part
                fade_group = VGroup(*squares[low:mid+1])
                self.play(fade_group.animate.set_opacity(0.3))
                low = mid + 1
            else:
                step = Text(f"{arr[mid]} > 23, search left", font_size=28).next_to(step_text, UP, buff=0.3)
                self.play(FadeIn(step))
                self.wait(1)
                # Fade out right part
                fade_group = VGroup(*squares[mid:high+1])
                self.play(fade_group.animate.set_opacity(0.3))
                high = mid - 1

            self.play(FadeOut(mid_text), FadeOut(step))
            self.wait(1)

        # Final summary
        summary = VGroup(
            Text("Binary Search Summary:", font_size=36, color=YELLOW),
            Text("1. Array must be sorted", font_size=28),
            Text("2. Compare with middle element", font_size=28),
            Text("3. Discard half of the array", font_size=28),
            Text("4. Repeat until found", font_size=28),
            Text("Efficient: O(log n) time", font_size=28, color=GREEN)
        ).arrange(DOWN).to_edge(DOWN, buff=1)
        self.play(FadeIn(summary))
        self.wait(4)
        self.play(FadeOut(summary), FadeOut(squares), FadeOut(target_text))