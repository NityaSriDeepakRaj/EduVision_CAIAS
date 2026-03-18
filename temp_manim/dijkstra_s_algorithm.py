from manim import *

class AutoTeach(Scene):
    def construct(self):
        # 1. Title (2–3 s)
        title = Text("Dijkstra’s Shortest-Path Algorithm", font_size=48).to_edge(UP)
        self.play(Write(title))
        self.wait(1)

        subtitle = Text("Finding the cheapest route on a weighted graph", font_size=28)
        subtitle.next_to(title, DOWN, buff=0.4)
        self.play(FadeIn(subtitle))
        self.wait(2)

        # 2. Build graph (nodes + edges + weights)
        nodes = {
            "A": Dot(point=LEFT*3 + UP*2, color=BLUE),
            "B": Dot(point=LEFT, color=BLUE),
            "C": Dot(point=RIGHT, color=BLUE),
            "D": Dot(point=RIGHT*3 + UP*2, color=BLUE),
            "E": Dot(point=DOWN*1.5, color=BLUE),
        }
        labels = {k: Text(k, font_size=24).next_to(nodes[k], UP, buff=0.15) for k in nodes}

        edges = [
            ("A", "B", 4),
            ("A", "C", 2),
            ("B", "C", 1),
            ("B", "D", 5),
            ("C", "D", 1),
            ("C", "E", 3),
            ("D", "E", 2),
        ]
        edge_objs = []
        weight_texts = []
        for u, v, w in edges:
            line = Line(nodes[u].get_center(), nodes[v].get_center(), stroke_width=3)
            mid = line.get_midpoint()
            wt = Text(str(w), font_size=22).move_to(mid)
            edge_objs.append(line)
            weight_texts.append(wt)

        # Display graph
        self.play(
            *[Create(nodes[k]) for k in nodes],
            *[Write(labels[k]) for k in labels],
            *[Create(e) for e in edge_objs],
            *[Write(w) for w in weight_texts],
            run_time=2
        )
        self.wait(1)

        # 3. Algorithm step-by-step
        # Initial state: distances and visited set
        dist = {"A": 0, "B": 999, "C": 999, "D": 999, "E": 999}
        prev = {k: None for k in nodes}
        visited = set()

        # Distance table
        table_title = Text("Distances:", font_size=28).to_edge(LEFT).shift(UP*2.5)
        self.play(FadeIn(table_title))
        dist_texts = {}
        y_start = table_title.get_bottom() + DOWN*0.4
        for idx, k in enumerate(nodes):
            txt = Text(f"{k}: ∞", font_size=24)
            if idx == 0:
                txt.next_to(table_title, DOWN, buff=0.25).align_to(table_title, LEFT)
            else:
                txt.next_to(prev_txt, DOWN, buff=0.2).align_to(prev_txt, LEFT)
            dist_texts[k] = txt
            prev_txt = txt
        self.play(*[Write(t) for t in dist_texts.values()])
        self.wait(1)

        # Helper to update distance display
        def update_dist_display(node, value):
            new_txt = Text(f"{node}: {value}", font_size=24).move_to(dist_texts[node])
            self.play(Transform(dist_texts[node], new_txt))

        # Start node A
        self.play(nodes["A"].animate.set_color(GREEN))
        update_dist_display("A", 0)
        self.wait(1)

        # Main loop
        def relax_edge(u, v, w):
            nonlocal dist, prev
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                prev[v] = u
                # Highlight relaxation
                self.play(
                    nodes[v].animate.set_color(YELLOW),
                    weight_texts[edges.index((u, v, w))].animate.set_color(RED),
                    run_time=0.7
                )
                update_dist_display(v, dist[v])
                self.play(
                    nodes[v].animate.set_color(BLUE),
                    weight_texts[edges.index((u, v, w))].animate.set_color(WHITE),
                    run_time=0.7
                )

        # Pass 1: from A
        visited.add("A")
        relax_edge("A", "B", 4)
        relax_edge("A", "C", 2)
        self.wait(1)

        # Pick next unvisited with smallest distance: C
        visited.add("C")
        self.play(nodes["C"].animate.set_color(GREEN))
        self.wait(0.5)
        relax_edge("C", "B", 1)
        relax_edge("C", "D", 1)
        relax_edge("C", "E", 3)
        self.wait(1)

        # Next: B
        visited.add("B")
        self.play(nodes["B"].animate.set_color(GREEN))
        self.wait(0.5)
        relax_edge("B", "D", 5)
        self.wait(1)

        # Next: D
        visited.add("D")
        self.play(nodes["D"].animate.set_color(GREEN))
        self.wait(0.5)
        relax_edge("D", "E", 2)
        self.wait(1)

        # Final node E
        visited.add("E")
        self.play(nodes["E"].animate.set_color(GREEN))
        self.wait(1)

        # 4. Final summary
        summary = Text("All shortest distances from A found!", font_size=32, color=YELLOW)
        summary.to_edge(DOWN)
        self.play(FadeIn(summary))
        self.wait(2)

        # Fade out everything
        self.play(*[FadeOut(m) for m in self.mobjects])
        self.wait(0.5)