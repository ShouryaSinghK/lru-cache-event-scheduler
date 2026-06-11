import heapq

def can_attend_all(events):
    events.sort()

    for i in range(1, len(events)):
        if events[i][0] < events[i - 1][1]:
            return False
    return True


def min_rooms_required(events):
    events.sort()
    heap = []

    for start, end in events:
        if heap and heap[0] <= start:
            heapq.heappop(heap)

        heapq.heappush(heap, end)

    return len(heap)

events = [(9, 10), (10, 11), (11, 12)]

print(can_attend_all(events))        # True
print(min_rooms_required(events))    # 1