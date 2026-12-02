class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph = {node: [] for node in range(1, n + 1, 1)}
        for source, dest, time in times:
            graph[source].append((dest, time))
        
        distances = {node: float('inf') for node in graph.keys()}

        distances[k] = 0
        heap = [(0, k)]

        while heap:
            current_distance, node = heapq.heappop(heap)
            if current_distance > distances[node]:
                continue

            for neighbor, time in graph[node]:
                new_distance = current_distance + time
                if new_distance < distances[neighbor]:
                    distances[neighbor] = new_distance
                    heapq.heappush(heap, (new_distance, neighbor))

        max_distance = max(distances.values())

        return max_distance if max_distance != float('inf') else -1
        