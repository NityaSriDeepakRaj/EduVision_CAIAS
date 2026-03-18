from manim import *

class AutoTeach(Scene):
    def construct(self):
        # 1) Title
        title = Text("Statistics: Mean, Median & Mode", font_size=48)
        self.play(Write(title))
        self.wait(2)
        self.play(title.animate.to_edge(UP))

        # 2) Simple concept intro
        intro = Text("Summarizing a data set with 3 numbers", font_size=30)
        self.play(Write(intro))
        self.wait(2)
        self.play(FadeOut(intro))

        # 3) Data set visual
        data = [4, 2, 9, 5, 9, 3]
        squares = VGroup()
        labels = VGroup()
        for i, val in enumerate(data):
            sq = Square(side_length=1, stroke_width=2).shift(LEFT*3 + RIGHT*i*1.2)
            lbl = Text(str(val), font_size=36).move_to(sq.get_center())
            squares.add(sq)
            labels.add(lbl)
        self.play(Create(squares), Create(labels))
        self.wait(1)

        # 4) STEP-BY-STEP: MEAN
        mean_label = Text("Mean:", font_size=30).next_to(squares, DOWN, buff=1)
        self.play(Write(mean_label))
        self.wait(1)

        # Show sum step
        plus_text = Text("Sum: 4+2+9+5+9+3 = 32", font_size=28).next_to(mean_label, DOWN, aligned_edge=LEFT)
        self.play(Write(plus_text))
        self.wait(1)

        # Show divide step
        div_text = Text("Divide by 6: 32/6 = 5.33", font_size=28).next_to(plus_text, DOWN, aligned_edge=LEFT)
        self.play(Write(div_text))
        self.wait(2)

        # 5) STEP-BY-STEP: MEDIAN (sort first)
        median_label = Text("Median:", font_size=30).next_to(div_text, DOWN, aligned_edge=LEFT, buff=0.5)
        self.play(Write(median_label))
        self.wait(1)

        # Animate bubble-sort to order the data
        order_text = Text("Sort first:", font_size=28).next_to(median_label, DOWN, aligned_edge=LEFT)
        self.play(Write(order_text))
        self.wait(1)

        # Sorted copy for animation
        sorted_data = sorted(data)
        sorted_squares = VGroup()
        sorted_labels = VGroup()
        for i, val in enumerate(sorted_data):
            sq = Square(side_length=1, stroke_width=2).shift(LEFT*3 + RIGHT*i*1.2 + DOWN*3.5)
            lbl = Text(str(val), font_size=36).move_to(sq.get_center())
            sorted_squares.add(sq)
            sorted_labels.add(lbl)

        # Animate each element moving into sorted place
        for old_sq, old_lbl, new_sq, new_lbl in zip(squares, labels, sorted_squares, sorted_labels):
            self.play(
                old_sq.animate.move_to(new_sq.get_center()),
                old_lbl.animate.move_to(new_lbl.get_center()),
                run_time=0.6
            )
        self.wait(1)

        # Highlight middle pair and average
        mid_text = Text("Middle two: 4 & 5 → (4+5)/2 = 4.5", font_size=28).next_to(order_text, DOWN, aligned_edge=LEFT)
        self.play(Write(mid_text))
        self.wait(2)

        # 6) STEP-BY-STEP: MODE
        mode_label = Text("Mode:", font_size=30).next_to(mid_text, DOWN, aligned_edge=LEFT, buff=0.5)
        self.play(Write(mode_label))
        self.wait(1)

        mode_desc = Text("Most frequent value: 9 appears twice", font_size=28).next_to(mode_label, DOWN, aligned_edge=LEFT)
        self.play(Write(mode_desc))
        self.wait(2)

        # 7) Final summary
        summary = Text("Mean = 5.33 | Median = 4.5 | Mode = 9", font_size=30).to_edge(DOWN)
        self.play(Write(summary))
        self.wait(3)

        # Fade out everything
        self.play(FadeOut(*self.mobjects))