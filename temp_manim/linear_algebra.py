from manim import *

class AutoTeach(Scene):
    def construct(self):
        # ------------------------------
        # 1. TITLE SEQUENCE (≈3 s)
        # ------------------------------
        title = Text("Linear Algebra in 90 Seconds", font_size=60, color=YELLOW)
        subtitle = Text("Vectors, Matrices & Matrix-Vector Multiplication", font_size=30, color=WHITE)
        subtitle.next_to(title, DOWN, buff=0.3)

        self.play(Write(title), run_time=1.2)
        self.play(FadeIn(subtitle), run_time=1.2)
        self.wait(1)
        self.play(FadeOut(title), FadeOut(subtitle))

        # ------------------------------
        # 2. CONCEPT INTRODUCTION (≈5 s)
        # ------------------------------
        intro = Text("What is a Vector?", font_size=45).to_edge(UP)
        self.play(Write(intro))
        self.wait(1)

        # ------------------------------
        # 3. VISUALIZE VECTOR (≈7 s)
        # ------------------------------
        vec = Arrow(ORIGIN, 3*RIGHT + 2*UP, buff=0, color=BLUE)
        vec_label = MathTex(r"\vec{v} = \begin{bmatrix}3\\2\end{bmatrix}", font_size=36).next_to(vec, RIGHT)
        self.play(Create(vec), run_time=1.5)
        self.play(Write(vec_label), run_time=1.5)
        self.wait(2)

        # ------------------------------
        # 4. MATRIX INTRO (≈5 s)
        # ------------------------------
        matrix_def = MathTex(r"A = \begin{bmatrix}1 & 2\\3 & 4\end{bmatrix}", font_size=44)
        matrix_def.to_edge(LEFT, buff=1.5)
        self.play(Transform(intro, Text("Meet a Matrix", font_size=45).to_edge(UP)))
        self.play(Write(matrix_def))
        self.wait(1.5)

        # ------------------------------
        # 5. MATRIX-VECTOR MULTIPLICATION STEP-BY-STEP (≈45 s)
        # ------------------------------
        # Clean previous elements
        self.play(FadeOut(vec), FadeOut(vec_label))

        # Create grid for matrix
        matrix_rects = VGroup(*[
            Square(side_length=1.2, color=BLUE).move_to(matrix_def[i*2:i*2+2].get_center())
            for i in range(4)
        ])
        self.play(Create(matrix_rects), run_time=1)
        self.wait(1)

        # Create vector column
        vec_col = MathTex(r"\begin{bmatrix}x\\y\end{bmatrix}", font_size=44)
        vec_col.next_to(matrix_def, RIGHT, buff=1.5)
        vec_rects = VGroup(*[
            Square(side_length=1.2, color=GREEN).move_to(vec_col[i].get_center())
            for i in range(2)
        ])
        self.play(Create(vec_rects), run_time=1)
        self.wait(1)

        # Step-by-step multiplication
        eq = MathTex(r"A \vec{v} = ", font_size=44)
        eq.next_to(vec_col, RIGHT, buff=1)
        self.play(Write(eq))
        self.wait(1)

        # First row calculation
        row1 = MathTex(r"1x + 2y", font_size=44)
        row1.next_to(eq, RIGHT, buff=0.5)
        self.play(Write(row1))
        self.wait(1)

        # Second row calculation
        row2 = MathTex(r"3x + 4y", font_size=44)
        row2.next_to(row1, DOWN, buff=0.5)
        self.play(Write(row2))
        self.wait(1)

        # Combine into result vector
        result = MathTex(r"\begin{bmatrix}1x + 2y\\3x + 4y\end{bmatrix}", font_size=44)
        result.next_to(eq, RIGHT, buff=0.5)
        self.play(Transform(VGroup(row1, row2), result))
        self.wait(2)

        # ------------------------------
        # 6. FINAL SUMMARY (≈10 s)
        # ------------------------------
        summary = Text("Matrix A transforms vector v into a new vector!", font_size=30, color=YELLOW)
        summary.to_edge(DOWN)
        self.play(Write(summary))
        self.wait(3)

        # Fade out everything
        self.play(*[FadeOut(mob) for mob in self.mobjects])