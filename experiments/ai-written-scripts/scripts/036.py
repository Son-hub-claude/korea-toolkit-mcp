# packages: networkx
# task: analyze a social network graph
import networkx as nx

G = nx.Graph()
G.add_weighted_edges_from([
    ("ann", "bob", 1), ("ann", "cat", 4), ("bob", "cat", 2), ("cat", "dan", 1),
    ("dan", "eve", 3), ("eve", "fay", 1), ("dan", "fay", 2),
])
nx.set_node_attributes(G, {"ann": "admin"}, "role")

print(G.number_of_nodes(), G.number_of_edges())
print("path:", nx.shortest_path(G, "ann", "fay", weight="weight"))
print("length:", nx.shortest_path_length(G, "ann", "fay", weight="weight"))
print("degree:", nx.degree_centrality(G))
print("betweenness:", nx.betweenness_centrality(G))
print("pagerank:", nx.pagerank(G))
print("clustering:", nx.average_clustering(G))

communities = nx.community.louvain_communities(G, seed=1)
print("communities:", communities)
mst = nx.minimum_spanning_tree(G)
print("mst:", list(mst.edges()))

D = nx.DiGraph([("build", "test"), ("test", "deploy"), ("lint", "test")])
print("order:", list(nx.topological_sort(D)))
print("is dag:", nx.is_directed_acyclic_graph(D))

data = nx.node_link_data(G, edges="links")
H = nx.node_link_graph(data, edges="links")
nx.write_graphml(G, "social.graphml")
print(H.nodes(data=True))
