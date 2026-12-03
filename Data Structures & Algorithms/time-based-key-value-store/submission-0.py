class TimeMap:

    def __init__(self):
        self.data = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.data:
            self.data[key] = []
        
        self.data[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.data:
            return ''
        
        values = self.data[key]
        start, end = 0, len(values) - 1
        answer = ''
        while start <= end:
            mid = (start + end) // 2
            if values[mid][0] == timestamp:
                return values[mid][1]
            elif values[mid][0] < timestamp:
                answer = values[mid][1]
                start = mid + 1
            else:
                end = mid - 1 

        return answer
