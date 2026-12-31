class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = []
        for i in range(len(position) - 1, -1, -1):
            cars.append([position[i], speed[i]])
        cars.sort(reverse=True)
        arrival = 0
        count = 0
        for p, s in cars:
            time = (target - p) / s
            if arrival == 0:
                arrival = time
                count += 1
            elif arrival >= time:
                continue
            elif arrival < time:
                count += 1
                arrival = time
        return count