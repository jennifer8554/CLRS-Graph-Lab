import networkx as nx
import time

# 1. 載入 SNAP Facebook 社群網路資料集 (無向圖)
file_path = "facebook_combined.txt"
print(f"正在載入 {file_path} 資料集...")
G = nx.read_edgelist(file_path, nodetype=int)

# 2. 擷取並計算圖形的拓撲基本屬性
num_nodes = G.number_of_nodes()      # |V|
num_edges = G.number_of_edges()      # |E|
avg_degree = (2 * num_edges) / num_nodes  # 平均度數公式：2|E| / |V|

print("\n================ 圖形拓撲屬性統計 ================")
print(f" (1) 節點總數 |V| : {num_nodes}")
print(f" (2) 邊數總數 |E| : {num_edges}")
print(f" (3) 平均度數 (Average Degree) : {avg_degree:.2f}")
print("==================================================\n")

# 統一選擇起點節點 0 進行走訪
source_node = 0

# 3. 量測廣度優先搜尋 (BFS) 執行時間
start_bfs = time.perf_counter()
bfs_edges = list(nx.bfs_edges(G, source=source_node))
end_bfs = time.perf_counter()
bfs_time_ms = (end_bfs - start_bfs) * 1000

# 4. 量測深度優先搜尋 (DFS) 執行時間
start_dfs = time.perf_counter()
dfs_edges = list(nx.dfs_edges(G, source=source_node))
end_dfs = time.perf_counter()
dfs_time_ms = (end_dfs - start_dfs) * 1000

print("================ 演算法執行時間量測 ================")
print(f" BFS 走訪時間 : {bfs_time_ms:.4f} ms")
print(f" DFS 走訪時間 : {dfs_time_ms:.4f} ms")
print(f" 兩者執行時間差 : {abs(bfs_time_ms - dfs_time_ms):.4f} ms")
print("==================================================\n")