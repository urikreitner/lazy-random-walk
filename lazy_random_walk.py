import networkx as nx
import matplotlib.pyplot as plt
import numpy as np
import random
from matplotlib.animation import FuncAnimation, PillowWriter
from itertools import combinations

def lazy_random_walk(G, start_node, num_steps, lazy_prob=0.5):
    """
    Perform a lazy random walk on graph G.

    Parameters:
    - G: NetworkX graph
    - start_node: Starting node
    - num_steps: Number of steps to take
    - lazy_prob: Probability of staying at current node (default 0.5)

    Returns:
    - path: List of nodes visited
    - edges_used: List of edges traversed (excluding self-loops)
    """
    current_node = start_node
    path = [current_node]
    edges_used = []

    for _ in range(num_steps):
        # With probability lazy_prob, stay at current node
        if random.random() < lazy_prob:
            # Stay at current node (self-loop)
            path.append(current_node)
        else:
            # Move to a random neighbor
            neighbors = list(G.neighbors(current_node))
            if neighbors:
                next_node = random.choice(neighbors)
                edges_used.append(tuple(sorted([current_node, next_node])))
                current_node = next_node
                path.append(current_node)
            else:
                # No neighbors, stay put
                path.append(current_node)

    return path, edges_used

def create_complete_graph_K8():
    """Create complete graph K_8"""
    return nx.complete_graph(8)

def create_hypercube_Q3():
    """Create 3D hypercube Q_3"""
    return nx.hypercube_graph(3)

def create_animation(G, path, title="Lazy Random Walk", pos=None):
    """
    Create an animated visualization of the random walk.

    Parameters:
    - G: NetworkX graph
    - path: List of nodes visited
    - title: Plot title
    - pos: Node positions (if None, will be computed)
    """
    # Compute layout if not provided
    if pos is None:
        if nx.is_isomorphic(G, nx.hypercube_graph(3)):
            # Special layout for hypercube
            pos = nx.spring_layout(G, k=2, iterations=50, seed=42)
        else:
            # Circular layout for complete graph
            pos = nx.circular_layout(G)

    fig, ax = plt.subplots(figsize=(12, 10))

    # Track which edges have been traversed up to each frame
    edges_traversed = []

    def init():
        ax.clear()
        ax.axis('off')
        return []

    def update(frame):
        ax.clear()
        ax.axis('off')

        # Build list of edges traversed up to this frame
        current_edges = []
        for i in range(1, min(frame + 1, len(path))):
            if path[i] != path[i-1]:  # Only add if actually moved
                edge = tuple(sorted([path[i-1], path[i]]))
                current_edges.append(edge)

        # Draw all edges in light gray
        nx.draw_networkx_edges(G, pos, edge_color='lightgray', width=1, alpha=0.3, ax=ax)

        # Count edge usage up to current frame
        edge_counts = {}
        for edge in current_edges:
            edge_counts[edge] = edge_counts.get(edge, 0) + 1

        # Draw traversed edges
        if edge_counts:
            max_count = max(edge_counts.values())
            for edge, count in edge_counts.items():
                color_intensity = count / max_count
                nx.draw_networkx_edges(
                    G, pos,
                    edgelist=[edge],
                    edge_color=[(1, 0.2, 0.2, 0.7 + 0.3 * color_intensity)],
                    width=3 + 2 * color_intensity,
                    ax=ax
                )

        # Color nodes: current node is green, start is yellow, others are lightblue
        current_node = path[min(frame, len(path) - 1)]
        node_colors = []
        for node in G.nodes():
            if node == current_node and frame > 0:
                node_colors.append('lime')  # Current position
            elif node == path[0]:
                node_colors.append('yellow')  # Start
            else:
                node_colors.append('lightblue')  # Other nodes

        nx.draw_networkx_nodes(G, pos, node_color=node_colors, node_size=500, ax=ax)
        nx.draw_networkx_labels(G, pos, font_size=12, font_weight='bold', ax=ax)

        # Build path string up to current frame
        current_path = path[:min(frame + 1, len(path))]
        path_str = ' → '.join([str(node) if i == 0 or current_path[i] != current_path[i-1] else f"({node})"
                               for i, node in enumerate(current_path)])

        ax.set_title(f'{title}\nStep: {frame}/{len(path)-1}\nPath: {path_str}\nEdges traversed: {len(current_edges)}',
                     fontsize=10, pad=20)

        # Add legend
        from matplotlib.patches import Patch
        legend_elements = [
            Patch(facecolor='yellow', label='Start node'),
            Patch(facecolor='lime', label='Current position'),
            Patch(facecolor='lightblue', label='Other nodes'),
            Patch(facecolor=(1, 0.2, 0.2, 0.8), label='Traversed edges')
        ]
        ax.legend(handles=legend_elements, loc='upper right')

        return []

    # Create animation - one frame per step plus initial frame
    anim = FuncAnimation(fig, update, init_func=init, frames=len(path),
                         interval=500, blit=False, repeat=True)

    return anim, fig

def run_simulation(G, graph_name, num_steps=20):
    """Run simulation for a given graph"""
    print(f"\n{'='*60}")
    print(f"Simulation: {graph_name}")
    print(f"{'='*60}")
    print(f"Number of nodes: {G.number_of_nodes()}")
    print(f"Number of edges: {G.number_of_edges()}")

    # Start from a random node
    start_node = random.choice(list(G.nodes()))
    print(f"Starting node: {start_node}")
    print(f"Number of steps: {num_steps}")

    # Perform lazy random walk
    path, edges_used = lazy_random_walk(G, start_node, num_steps, lazy_prob=0.5)

    # Print path
    print(f"\nPath taken:")
    for i, node in enumerate(path):
        if i > 0 and path[i] == path[i-1]:
            print(f"  Step {i}: {node} (stayed)")
        else:
            print(f"  Step {i}: {node}")

    print(f"\nEdges traversed: {len(edges_used)}")
    print(f"Unique edges traversed: {len(set(edges_used))}")

    # Prepare position layout
    pos = None
    if 'hypercube' in graph_name.lower() or 'q3' in graph_name.lower():
        # Better layout for hypercube - use actual 3D coordinates projected to 2D
        pos = {}
        for node in G.nodes():
            # node is a tuple like (0,0,0), (0,0,1), etc.
            x = node[0] + 0.5 * node[2]
            y = node[1] + 0.5 * node[2]
            pos[node] = (x, y)

    # Create animation
    print("\nCreating animation...")
    anim, fig = create_animation(G, path, title=f"{graph_name} - Lazy Random Walk", pos=pos)

    # Save as GIF
    filename = f"{graph_name.lower().replace(' ', '_')}_walk.gif"
    writer = PillowWriter(fps=2)  # 2 frames per second
    anim.save(filename, writer=writer)
    print(f"Animation saved to: {filename}")

    plt.close(fig)

    return path, edges_used

def main():
    """Main function to run simulations"""
    random.seed(42)  # For reproducibility
    np.random.seed(42)

    # Create graphs
    K8 = create_complete_graph_K8()
    Q3 = create_hypercube_Q3()

    # Run simulations
    print("\nLazy Random Walk Simulations")
    print("="*60)

    # Simulation 1: Complete graph K_8
    path1, edges1 = run_simulation(K8, "K_8 (Complete Graph)", num_steps=20)

    # Simulation 2: Hypercube Q_3
    path2, edges2 = run_simulation(Q3, "Q_3 (3D Hypercube)", num_steps=20)

    print("\n" + "="*60)
    print("All animations created successfully!")
    print("="*60)

if __name__ == "__main__":
    main()
