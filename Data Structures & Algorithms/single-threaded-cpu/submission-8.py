class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        order = []

        # part 1
        # (processing_time, original_idx, enqueue_time)
        # get a sorted list of tasks by (enqueue time, processing_time, original idx) increasely
        tasks_with_idx = [
            (processing_time, original_idx, enqueue_time)
            for original_idx, (enqueue_time, processing_time) in enumerate(tasks)
        ]
        sorted_tasks = sorted(tasks_with_idx, key = lambda x: (x[2], x[0], x[1])) 

        # part 2
        # heapq the tasks to process
        # (processing_time, original_idx, enqueue_time)
        heap = []
        curr_time = 0
        next_task_id = 0

        # part 3
        # process next task loop
        while next_task_id < len(sorted_tasks) or len(heap) > 0:
            # if heap empty, heap push next available tasks
            if len(heap) == 0:
                heapq.heappush(heap, sorted_tasks[next_task_id])
                next_task_id += 1

            # process next task
            (processing_time, original_idx, enqueue_time) = heap[0]
            heapq.heappop(heap)
            order.append(original_idx)
            curr_time = enqueue_time + processing_time if curr_time == 0 else curr_time + processing_time

            while next_task_id < len(sorted_tasks) and sorted_tasks[next_task_id][2] <= curr_time:
                heapq.heappush(heap, sorted_tasks[next_task_id])
                next_task_id += 1

        return order