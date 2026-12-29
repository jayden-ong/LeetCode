class Solution:
    def assignTasks(self, servers: list[int], tasks: list[int]) -> list[int]:
        free_heap = []
        occupied_heap = []
        # Get the min 
        for i, server in enumerate(servers):
            heapq.heappush(free_heap, (server, i))
        
        curr_time = 0
        answer = []
        for i, task_time in enumerate(tasks):
            curr_time = max(curr_time, i)
            if not free_heap:
                curr_time = max(curr_time, occupied_heap[0][0])
            while occupied_heap and occupied_heap[0][0] <= curr_time:
                new_time, free_server_weight, server_index = heapq.heappop(occupied_heap)
                heapq.heappush(free_heap, (free_server_weight, server_index))
            
            selected_server_weight, server_index = heapq.heappop(free_heap)
            answer.append(server_index)
            heapq.heappush(occupied_heap, (curr_time + task_time, selected_server_weight, server_index))
        return answer
            
        