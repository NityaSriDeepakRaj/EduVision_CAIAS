from manim import *

class AutoTeach(Scene):
    def construct(self):
        # 1. STRONG TITLE (≈2 s)
        title = Text("Chemical Bonding", font_size=60, color=TEAL)
        subtitle = Text("How atoms share or transfer electrons", font_size=32)
        subtitle.next_to(title, DOWN, buff=0.4)
        self.play(Write(title), run_time=1.2)
        self.play(FadeIn(subtitle, shift=DOWN), run_time=1)
        self.wait(1)
        self.play(FadeOut(title, subtitle))

        # 2. CONCEPT INTRO (≈5 s)
        intro_text = Text("Atoms bond to achieve stable electron shells", font_size=40)
        self.play(Write(intro_text))
        self.wait(2)
        self.play(FadeOut(intro_text))

        # 3. STEP-BY-STEP DETAILED ANIMATION (≈60 s)

        # Step 1: Show two isolated atoms
        atom1 = Circle(radius=0.8, color=BLUE, stroke_width=4)
        atom1.shift(LEFT * 3)
        label1 = Text("H", font_size=32).move_to(atom1.get_center())
        h1 = VGroup(atom1, label1)

        atom2 = Circle(radius=0.8, color=BLUE, stroke_width=4)
        atom2.shift(RIGHT * 3)
        label2 = Text("H", font_size=32).move_to(atom2.get_center())
        h2 = VGroup(atom2, label2)

        self.play(Create(h1), Create(h2))
        self.wait(1)

        # Add electrons (dots)
        e1 = Dot(point=atom1.get_center() + UP * 0.3, color=YELLOW)
        e2 = Dot(point=atom2.get_center() + UP * 0.3, color=YELLOW)
        self.play(FadeIn(e1), FadeIn(e2))
        self.wait(1)

        # Step 2: Move atoms closer
        self.play(
            h1.animate.shift(RIGHT * 2),
            h2.animate.shift(LEFT * 2),
            e1.animate.shift(RIGHT * 2),
            e2.animate.shift(LEFT * 2)
        )
        self.wait(1)

        # Step 3: Form a covalent bond (electron sharing)
        bond = Line(start=atom1.get_right(), end=atom2.get_left(), color=WHITE, stroke_width=6)
        self.play(Create(bond))
        self.wait(1)

        # Step 4: Highlight shared pair
        shared_electron = VGroup(e1, e2)
        self.play(shared_electron.animate.scale(1.3).set_color(GREEN))
        self.wait(1)

        # Step 5: Label the bond
        bond_label = Text("Covalent Bond", font_size=30, color=GREEN)
        bond_label.next_to(bond, DOWN, buff=0.5)
        self.play(Write(bond_label))
        self.wait(1)

        # Step 6: Fade out H2 scene
        self.play(
            FadeOut(h1, h2, e1, e2, bond, bond_label)
        )
        self.wait(1)

        # Step 7: Introduce ionic bonding
        na_atom = Circle(radius=0.8, color=BLUE, stroke_width=4)
        na_atom.shift(LEFT * 3)
        na_label = Text("Na", font_size=32).move_to(na_atom.get_center())
        na = VGroup(na_atom, na_label)

        cl_atom = Circle(radius=0.8, color=RED, stroke_width=4)
        cl_atom.shift(RIGHT * 3)
        cl_label = Text("Cl", font_size=32).move_to(cl_atom.get_center())
        cl = VGroup(cl_atom, cl_label)

        self.play(Create(na), Create(cl))
        self.wait(1)

        # Step 8: Transfer electron
        na_e = Dot(point=na_atom.get_center() + UP * 0.3, color=YELLOW)
        self.play(FadeIn(na_e))
        self.wait(1)

        # Move electron to Cl
        self.play(na_e.animate.move_to(cl_atom.get_center() + UP * 0.3))
        self.wait(1)

        # Step 9: Charge labels
        na_plus = Text("Na⁺", font_size=36, color=BLUE).move_to(na_atom.get_center())
        cl_minus = Text("Cl⁻", font_size=36, color=RED).move_to(cl_atom.get_center())
        self.play(
            Transform(na_label, na_plus),
            Transform(cl_label, cl_minus)
        )
        self.wait(1)

        # Step 10: Ionic bond label
        ionic_label = Text("Ionic Bond", font_size=30, color=YELLOW)
        ionic_label.next_to(VGroup(na, cl), DOWN, buff=0.8)
        self.play(Write(ionic_label))
        self.wait(1)

        # 4. FINAL SUMMARY (≈8 s)
        self.play(FadeOut(na, cl, na_e, na_label, cl_label, ionic_label))
        summary = Text("Covalent = sharing, Ionic = transfer", font_size=40)
        self.play(Write(summary))
        self.wait(2)
        self.play(FadeOut(summary))

        # End card
        thanks = Text("Thanks for watching!", font_size=50, color=TEAL)
        self.play(Write(thanks))
        self.wait(2)