from manim import *

class AutoTeach(Scene):
    def construct(self):
        # Strong title
        title = Text("Dijkstra's Algorithm", font_size=72)
        self.play(Create(title), run_time=2)
        self.wait(0.5)
        self.play(FadeOut(title), run_time=0.5)

        # Concept introduction
        intro_text = Text("Dijkstra's algorithm is a graph search algorithm that finds the shortest path between two nodes in a graph.")
        self.play(Write(intro_text), run_time=2)
        self.wait(1.5)
        self.play(FadeOut(intro_text), run_time=0.5)

        # Create graph nodes
        nodes = [Circle(radius=0.5, color=BLUE, fill_opacity=1) for _ in range(6)]
        node_labels = [MathTex(f"{i+1}") for i in range(6)]
        node_positions = [(-4, 2), (-2, 2), (0, 2), (-4, 0), (-2, 0), (0, 0)]
        for node, label, position in zip(nodes, node_labels, node_positions):
            label.next_to(node, UP, buff=0)
            self.add(node, label)
            self.play(node.animate.shift(position), run_time=0.5)
            self.wait(0.1)

        # Create graph edges with weights
        edges = [
            Line(nodes[0], nodes[1], color=BLACK),
            Line(nodes[0], nodes[3], color=BLACK),
            Line(nodes[1], nodes[2], color=BLACK),
            Line(nodes[1], nodes[4], color=BLACK),
            Line(nodes[2], nodes[5], color=BLACK),
            Line(nodes[3], nodes[4], color=BLACK),
            Line(nodes[4], nodes[5], color=BLACK),
        ]
        edge_weights = [MathTex(f"{w}") for w in [4, 2, 5, 10, 3, 1, 2]]
        edge_positions = [
            (nodes[0].get_center() + nodes[1].get_center()) / 2,
            (nodes[0].get_center() + nodes[3].get_center()) / 2,
            (nodes[1].get_center() + nodes[2].get_center()) / 2,
            (nodes[1].get_center() + nodes[4].get_center()) / 2,
            (nodes[2].get_center() + nodes[5].get_center()) / 2,
            (nodes[3].get_center() + nodes[4].get_center()) / 2,
            (nodes[4].get_center() + nodes[5].get_center()) / 2,
        ]
        for edge, weight, position in zip(edges, edge_weights, edge_positions):
            weight.next_to(edge, UP, buff=0)
            weight.shift(position - weight.get_center())
            self.add(edge, weight)
            self.play(Create(edge), run_time=0.5)
            self.play(Write(weight), run_time=0.5)
            self.wait(0.1)

        # Set up distances and previous nodes
        distances = [float("inf") for _ in range(6)]
        previous_nodes = [None for _ in range(6)]
        distances[0] = 0
        current_node = nodes[0]

        # Dijkstra's algorithm step-by-step
        self.wait(1)
        current_node.set_fill(BLUE, 0.5)
        self.wait(0.5)
        for _ in range(5):
            for i, neighbor in enumerate(nodes):
                if neighbor != current_node:
                    neighbor.set_fill(BLUE, 0.2)
                    self.wait(0.5)
                    edge_index = None
                    for j, edge in enumerate(edges):
                        if (edge.start == current_node and edge.end == neighbor) or (edge.start == neighbor and edge.end == current_node):
                            edge_index = j
                            break
                    if edge_index is not None:
                        weight = edge_weights[edge_index]
                        weight.set_color(YELLOW)
                        self.wait(0.5)
                        if distances[nodes.index(current_node)] + int(weight.get_tex()) < distances[nodes.index(neighbor)]:
                            distances[nodes.index(neighbor)] = distances[nodes.index(current_node)] + int(weight.get_tex())
                            previous_nodes[nodes.index(neighbor)] = nodes.index(current_node)
                        weight.set_color(WHITE)
                        self.wait(0.5)
                    neighbor.set_fill(BLUE, 0)
                    self.wait(0.2)
            min_distance = min([d for n, d in enumerate(distances) if d != float("inf") and nodes[n] != current_node])
            current_node = nodes[distances.index(min_distance)]
            current_node.set_fill(BLUE, 0.5)
            self.wait(0.5)
            for i, d in enumerate(distances):
                if d != float("inf") and nodes[i] != current_node:
                    node_labels[i].set_color(RED)
                    self.wait(0.2)
                    node_labels[i].set_color(BLACK)
                    self.wait(0.2)
            self.wait(0.5)

        # Final summary
        self.wait(1)
        summary_text = Text("The shortest path from node 1 to node 6 is:")
        self.play(Write(summary_text), run_time=1)
        self.wait(0.5)
        path = []
        current_node_index = 5
        while current_node_index is not None:
            path.insert(0, current_node_index + 1)
            current_node_index = previous_nodes[current_node_index]
        path_text = Text(f" -> ".join(map(str, path)), color=YELLOW)
        self.play(Write(path_text), run_time=1)
        self.wait(2)
        self.play(FadeOut(summary_text), FadeOut(path_text), run_time=0.5)

        # Clean up
        self.play(FadeOut(*self.mobjects), run_time=0.5)

Note: This code may take some time to run because of the intricate animations involved. Also, the code creates a simple graph with 6 nodes and calculates the shortest path from node 1 to node 6 using Dijkstra's algorithm.