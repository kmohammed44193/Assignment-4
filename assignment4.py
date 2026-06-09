# Assignment 4: Heap Data Structures
# Heapsort and Priority Queue Implementation
# PART 1: HEAPSORT IMPLEMENTATION
def heapify(arr, n, i):
    """
    Maintains the max-heap property for a subtree.

    Parameters:
    arr : list
        List being sorted.
    n : int
        Current heap size.
    i : int
        Root index of the subtree.
    """

    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and arr[left] > arr[largest]:
        largest = left

    if right < n and arr[right] > arr[largest]:
        largest = right

    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)


def heapsort(arr):
    """
    Sorts a list using the Heapsort algorithm.

    Time Complexity:
    Best Case: O(n log n)
    Average Case: O(n log n)
    Worst Case: O(n log n)
    """

    n = len(arr)

    # Build max heap
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)

    # Extract elements one at a time
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        heapify(arr, i, 0)

    return arr


# PART 2: TASK CLASS

class Task:
    """
    Represents a task stored in the priority queue.
    """

    def __init__(self, task_id, priority, arrival_time, deadline):
        self.task_id = task_id
        self.priority = priority
        self.arrival_time = arrival_time
        self.deadline = deadline

    def __str__(self):
        return (
            f"Task ID: {self.task_id}, "
            f"Priority: {self.priority}, "
            f"Arrival Time: {self.arrival_time}, "
            f"Deadline: {self.deadline}"
        )


# PART 3: PRIORITY QUEUE IMPLEMENTATION

class PriorityQueue:
    """
    Priority Queue implemented using a Max Heap.

    Higher priority values are processed first.
    """

    def __init__(self):
        self.heap = []

    def is_empty(self):
        """
        Returns True if queue is empty.

        Time Complexity: O(1)
        """
        return len(self.heap) == 0

    def parent(self, index):
        return (index - 1) // 2

    def left_child(self, index):
        return 2 * index + 1

    def right_child(self, index):
        return 2 * index + 2

    def insert(self, task):
        """
        Inserts a task into the heap.

        Time Complexity: O(log n)
        """

        self.heap.append(task)
        self.heapify_up(len(self.heap) - 1)

    def heapify_up(self, index):
        """
        Restores heap property after insertion.
        """

        while index > 0:
            parent_index = self.parent(index)

            if self.heap[index].priority > self.heap[parent_index].priority:
                self.heap[index], self.heap[parent_index] = (
                    self.heap[parent_index],
                    self.heap[index]
                )
                index = parent_index
            else:
                break

    def extract_max(self):
        """
        Removes and returns the highest-priority task.

        Time Complexity: O(log n)
        """

        if self.is_empty():
            return None

        if len(self.heap) == 1:
            return self.heap.pop()

        max_task = self.heap[0]

        self.heap[0] = self.heap.pop()

        self.heapify_down(0)

        return max_task

    def heapify_down(self, index):
        """
        Restores heap property after extraction.
        """

        size = len(self.heap)

        while True:
            largest = index

            left = self.left_child(index)
            right = self.right_child(index)

            if (
                left < size and
                self.heap[left].priority > self.heap[largest].priority
            ):
                largest = left

            if (
                right < size and
                self.heap[right].priority > self.heap[largest].priority
            ):
                largest = right

            if largest != index:
                self.heap[index], self.heap[largest] = (
                    self.heap[largest],
                    self.heap[index]
                )
                index = largest
            else:
                break

    def increase_key(self, task_id, new_priority):
        """
        Increases a task's priority.

        Time Complexity: O(log n)
        """

        for i in range(len(self.heap)):

            if self.heap[i].task_id == task_id:

                if new_priority < self.heap[i].priority:
                    print("New priority must be higher.")
                    return

                self.heap[i].priority = new_priority
                self.heapify_up(i)
                return

        print("Task not found.")

    def decrease_key(self, task_id, new_priority):
        """
        Decreases a task's priority.

        Time Complexity: O(log n)
        """

        for i in range(len(self.heap)):

            if self.heap[i].task_id == task_id:

                if new_priority > self.heap[i].priority:
                    print("New priority must be lower.")
                    return

                self.heap[i].priority = new_priority
                self.heapify_down(i)
                return

        print("Task not found.")

    def display(self):
        """
        Displays all tasks currently in the queue.
        """

        if self.is_empty():
            print("Priority Queue is empty.")
        else:
            print("\nCurrent Priority Queue:")

            for task in self.heap:
                print(task)


# PART 4: PROGRAM TESTING

if __name__ == "__main__":

    print("HEAPSORT DEMONSTRATION")
    print("-" * 40)

    numbers = [45, 12, 78, 34, 23, 89, 1, 67]

    print("Original List:")
    print(numbers)

    sorted_numbers = heapsort(numbers)

    print("\nSorted List:")
    print(sorted_numbers)

    print("\n" + "=" * 50)

    print("PRIORITY QUEUE DEMONSTRATION")
    print("-" * 40)

    pq = PriorityQueue()

    task1 = Task("T1", 3, "09:00 AM", "12:00 PM")
    task2 = Task("T2", 5, "09:15 AM", "11:00 AM")
    task3 = Task("T3", 1, "09:30 AM", "02:00 PM")
    task4 = Task("T4", 4, "10:00 AM", "01:00 PM")

    print("\nInserting Tasks...")

    pq.insert(task1)
    pq.insert(task2)
    pq.insert(task3)
    pq.insert(task4)

    pq.display()

    print("\nExtract Highest Priority Task:")
    print(pq.extract_max())

    pq.display()

    print("\nIncrease Priority of T3 to 6")
    pq.increase_key("T3", 6)

    pq.display()

    print("\nDecrease Priority of T3 to 2")
    pq.decrease_key("T3", 2)

    pq.display()

    print("\nProcess Remaining Tasks:")

    while not pq.is_empty():
        print(pq.extract_max())

    print("\nAll tasks processed.")