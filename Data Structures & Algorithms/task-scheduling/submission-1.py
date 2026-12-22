class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        task_count = Counter(tasks)
        max_count = max(task_count.values())
        gaps = max_count-1
        ties = 0
        for t in task_count.keys():
            if task_count[t]==max_count:
                ties+=1
        
        return max(gaps*(n+1)+ties, len(tasks))