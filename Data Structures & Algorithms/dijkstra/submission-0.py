class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        graph = {node:[] for node in range(n)}
        for source, dest, weight in edges:
            graph[source].append((dest, weight))

        distances = {node: float("inf") for node in graph}
        min_heap = [(0, src)]
        distances[src] = 0

        while min_heap:
            current_distance, node = heapq.heappop(min_heap)
            if current_distance > distances[node]:
                continue

            for neighbor, weight in graph[node]:
                new_distance = current_distance + weight
                if new_distance < distances[neighbor]:
                    distances[neighbor] = new_distance # update the distance
                    heapq.heappush(min_heap, (new_distance, neighbor))

        return {node: distance if distance != float('inf') else -1 for node, distance in distances.items()}