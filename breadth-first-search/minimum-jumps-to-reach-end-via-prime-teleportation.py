class Solution:
    def minJumps(self, nums: List[int]) -> int:
        primes = [True] * (max(nums) + 1)
        def build_primes():
            largest_num = max(nums)
            primes[0] = primes[1] = False
            for i in range(2, largest_num):
                if primes[i]:
                    for j in range(i + i, largest_num + 1, i):
                        primes[j] = False

        build_primes()
        nums_map = defaultdict(list)
        def build_map():
            for i in range(len(nums)):
                nums_map[nums[i]].append(i)

        build_map()
        largest_num = max(nums)
        visited = set()
        visited.add(0)
        queue = deque()
        queue.append((0, 0))
        while queue:
            curr_index, num_steps = queue.popleft()
            if curr_index == len(nums) - 1:
                return num_steps

            if curr_index - 1 >= 0 and curr_index - 1 not in visited:
                queue.append((curr_index - 1, num_steps + 1))
                visited.add(curr_index - 1)

            if curr_index + 1 not in visited:
                queue.append((curr_index + 1, num_steps + 1))
                visited.add(curr_index + 1)

            if primes[nums[curr_index]]:
            
                for i in range(nums[curr_index], largest_num + 1, nums[curr_index]):
                    for j in nums_map[i]:
                        if j not in visited:
                            visited.add(j)
                            queue.append((j, num_steps + 1))
                        nums_map[i] = []
            

            