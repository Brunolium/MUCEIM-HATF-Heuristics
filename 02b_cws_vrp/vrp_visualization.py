import matplotlib.pyplot as plt
import networkx as nx
import matplotlib.colors as mcolors

def plot_map(nodes, sol=None, instanceName=None, show_routes=True):
    colors = list(mcolors.TABLEAU_COLORS)
    figure = plt.figure(figsize=(8, 6), dpi=300)
    G = nx.Graph()

    for node in nodes:
        G.add_node(node.ID, coord=(node.x, node.y))

    if sol and show_routes:
        i = 0
        for route in sol.routes:
            for edge in route.edges:
                G.add_edge(edge.origin.ID, edge.end.ID, color=colors[i % len(colors)])
                G.add_node(edge.end.ID, coord=(edge.end.x, edge.end.y), color=colors[i % len(colors)])
            i += 1

    coord = nx.get_node_attributes(G, 'coord')

    if sol and show_routes:
        col = nx.get_node_attributes(G, 'color')
        node_color = [col[u] for u in col]
        edges = G.edges()
        edgecolor = [G[u][v]['color'] for u, v in edges]
        nx.draw_networkx(G, coord, node_color=node_color, node_size=10, edge_color='black',
                         font_color='black', font_size=10, linewidths=0.5)
        nx.draw_networkx(G, coord, node_color='white', edge_color=edgecolor, font_color='black', font_size=10)
    else:
        nx.draw_networkx(G, coord, node_color='blue', node_size=10, edge_color='black',
                         font_color='black', font_size=10, linewidths=0.5)

    limits = plt.axis('on')
    ax = figure.gca()
    ax.tick_params(left=True, bottom=True, labelleft=True, labelbottom=True)

    if instanceName:
        plt.title(instanceName)

    plt.show()
