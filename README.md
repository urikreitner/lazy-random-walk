# Lazy Random Walk Simulation

Animated visualizations of lazy random walks on graphs, demonstrating probabilistic graph traversal algorithms.

## Overview

This project simulates and visualizes **lazy random walks** on two types of graphs:
1. **K₈** - Complete graph on 8 vertices
2. **Q₃** - 3-dimensional hypercube (8 vertices, 12 edges)

A lazy random walk is a stochastic process where at each step, the walker either:
- Stays at the current vertex with probability 0.5
- Moves to a uniformly random neighbor with probability 0.5

## Features

- **Animated GIF outputs** showing step-by-step progression
- **Visual edge tracking** - traversed edges are highlighted in red and become thicker with repeated use
- **Current position indicator** - walker's position shown in lime green
- **Path history** - complete path displayed with notation for "stayed" steps

## Examples

### K₈ (Complete Graph)
All 8 vertices are connected to each other, creating 28 total edges.

![K₈ Lazy Random Walk](k_8_(complete_graph)_walk.gif)

### Q₃ (3D Hypercube)
8 vertices representing binary strings (0,0,0) through (1,1,1), where edges connect vertices differing in exactly one bit.

![Q₃ Lazy Random Walk](q_3_(3d_hypercube)_walk.gif)

## Installation

### Prerequisites
- Python 3.8+
- pip

### Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd lazy-random-walk
```

2. Create and activate a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the simulation:
```bash
python lazy_random_walk.py
```

This will:
- Generate two GIF animations (one for each graph)
- Print the complete path and statistics to console
- Save the animations as:
  - `k_8_(complete_graph)_walk.gif`
  - `q_3_(3d_hypercube)_walk.gif`

## Customization

### Modify Number of Steps

In `lazy_random_walk.py`, change the `num_steps` parameter in the `main()` function:

```python
path1, edges1 = run_simulation(K8, "K_8 (Complete Graph)", num_steps=30)
```

### Change Lazy Probability

Modify the `lazy_prob` parameter in the `lazy_random_walk()` function call:

```python
path, edges_used = lazy_random_walk(G, start_node, num_steps, lazy_prob=0.5)
```

- `lazy_prob=0.0` - Standard random walk (never stays)
- `lazy_prob=0.5` - Lazy random walk (default)
- `lazy_prob=1.0` - Never moves (trivial case)

### Adjust Animation Speed

In `run_simulation()`, modify the `fps` parameter:

```python
writer = PillowWriter(fps=2)  # 2 frames per second
```

Higher fps = faster animation, lower fps = slower animation.

## How It Works

1. **Graph Creation**: NetworkX generates the graph structures
2. **Random Walk**: Starting from a random vertex, the algorithm performs the lazy random walk
3. **Animation**: matplotlib creates frame-by-frame visualizations
4. **GIF Export**: Pillow writer saves the animation as a GIF

### Algorithm

```python
At each step t:
  1. With probability p = 0.5, stay at current vertex
  2. With probability (1-p) = 0.5:
     - Choose a neighbor uniformly at random
     - Move to that neighbor
```

## Graph Properties

### K₈ (Complete Graph)
- **Vertices**: 8
- **Edges**: 28 (every vertex connected to every other vertex)
- **Degree**: 7 (each vertex connected to all others)
- **Diameter**: 1

### Q₃ (Hypercube)
- **Vertices**: 8
- **Edges**: 12
- **Degree**: 3 (each vertex has exactly 3 neighbors)
- **Diameter**: 3

## Dependencies

- `networkx` - Graph data structures and algorithms
- `matplotlib` - Visualization and animation
- `numpy` - Numerical computations
- `Pillow` - GIF creation (installed with matplotlib)

## License

MIT License

## Applications

Lazy random walks are used in:
- **Markov Chain Monte Carlo (MCMC)** methods
- **Graph sampling** algorithms
- **PageRank** and web crawling
- **Community detection** in networks
- **Statistical physics** (modeling diffusion processes)

## References

- [Random Walks on Graphs](https://en.wikipedia.org/wiki/Random_walk)
- [Markov Chains and Mixing Times](https://pages.uoregon.edu/dlevin/MARKOV/)
