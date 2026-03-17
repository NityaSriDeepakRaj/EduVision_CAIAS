from manim import *

class AutoTeach(Scene):
    def construct(self):
        # 1. Strong title
        title = Text("Bubble Sort", font_size=72, color=YELLOW)
        subtitle = Text("A gentle introduction", font_size=36).next_to(title, DOWN)
        self.play(Write(title), FadeIn(subtitle))
        self.wait(2)
        self.play(FadeOut(title), FadeOut(subtitle))

        # 2. Concept introduction
        concept = Text("Repeatedly step through the list,", font_size=32).to_edge(UP)
        concept2 = Text("swap adjacent out-of-order items.", font_size=32).next_to(concept, DOWN)
        self.play(Write(concept), Write(concept2))
        self.wait(2)
        self.play(FadeOut(concept), FadeOut(concept2))

        # 3. Step-by-step detailed animation
        # Initial array
        arr = [5, 3, 4, 1, 2]
        squares = VGroup()
        labels = VGroup()
        for i, val in enumerate(arr):
            sq = Square(side_length=1.0, color=WHITE).shift(RIGHT * (i - 2) * 1.3)
            lbl = Text(str(val), font_size=36).move_to(sq.get_center())
            squares.add(sq)
            labels.add(lbl)
        self.play(Create(squares), Create(labels))
        self.wait(1)

        # Helper to update array visually
        def update_display(new_arr):
            new_labels = VGroup()
            for i, val in enumerate(new_arr):
                lbl = Text(str(val), font_size=36).move_to(squares[i].get_center())
                new_labels.add(lbl)
            return new_labels

        # Perform bubble sort passes
        n = len(arr)
        for pass_no in range(n - 1):
            # Pass label
            pass_text = Text(f"Pass {pass_no + 1}", font_size=28).to_edge(UP)
            self.play(FadeIn(pass_text))
            self.wait(0.5)

            swapped = False
            for i in range(n - pass_no - 1):
                # Highlight comparison
                self.play(squares[i].animate.set_color(YELLOW),
                          squares[i + 1].animate.set_color(YELLOW))
                self.wait(0.5)

                if arr[i] > arr[i + 1]:
                    # Highlight swap
                    self.play(squares[i].animate.set_color(RED),
                              squares[i + 1].animate.set_color(RED))
                    self.wait(0.5)

                    # Swap in array
                    arr[i], arr[i + 1] = arr[i + 1], arr[i]
                    swapped = True

                    # Animate swap
                    self.play(labels[i].animate.shift(RIGHT * 1.3),
                              labels[i + 1].animate.shift(LEFT * 1.3))
                    self.wait(0.5)

                    # Update labels
                    new_labels = update_display(arr)
                    self.remove(labels)
                    labels = new_labels
                    self.add(labels)

                # Reset colors
                self.play(squares[i].animate.set_color(WHITE),
                          squares[i + 1].animate.set_color(WHITE))

            # Finalize pass
            self.play(squares[n - pass_no - 1].animate.set_color(GREEN))
            self.wait(0.5)
            self.play(FadeOut(pass_text))

            if not swapped:
                break

        # Finalize last element
        self.play(squares[0].animate.set_color(GREEN))
        self.wait(0.5)

        # 4. Final summary
        summary = Text("Sorted!", font_size=48, color=GREEN).to_edge(DOWN)
        self.play(Write(summary))
        self.wait(2)

        # Fade out everything
        self.play(FadeOut(squares), FadeOut(labels), FadeOut(summary))
        self.wait(1)