class SortAlgorithms:

    @staticmethod
    def bubble_sort(data, key, reverse=False):
        arr = data[:]
        n = len(arr)
        for i in range(n):
            swapped = False
            for j in range(n - i - 1):
                a, b = getattr(arr[j], key), getattr(arr[j + 1], key)
                if (a > b) if not reverse else (a < b):
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
                    swapped = True
            if not swapped:
                break
        return arr

    @staticmethod
    def insertion_sort(data, key, reverse=False):
        arr = data[:]
        for i in range(1, len(arr)):
            current = arr[i]
            curr_val = getattr(current, key)
            j = i - 1
            while j >= 0:
                comp_val = getattr(arr[j], key)
                if (curr_val < comp_val) if not reverse else (curr_val > comp_val):
                    arr[j + 1] = arr[j]
                    j -= 1
                else:
                    break
            arr[j + 1] = current
        return arr

    @staticmethod
    def quick_sort(data, key, reverse=False):
        if len(data) <= 1:
            return data[:]

        pivot_val = getattr(data[len(data) // 2], key)
        left, middle, right = [], [], []
        for x in data:
            val = getattr(x, key)
            if val < pivot_val:
                left.append(x)
            elif val > pivot_val:
                right.append(x)
            else:
                middle.append(x)

        if reverse:
            return (SortAlgorithms.quick_sort(right, key, True)
                    + middle
                    + SortAlgorithms.quick_sort(left, key, True))
        return (SortAlgorithms.quick_sort(left, key, False)
                + middle
                + SortAlgorithms.quick_sort(right, key, False))

    @staticmethod
    def merge_sort(data, key, reverse=False):
        if len(data) <= 1:
            return data[:]

        mid = len(data) // 2
        left = SortAlgorithms.merge_sort(data[:mid], key, reverse)
        right = SortAlgorithms.merge_sort(data[mid:], key, reverse)

        result = []
        i = j = 0
        while i < len(left) and j < len(right):
            val_l = getattr(left[i], key)
            val_r = getattr(right[j], key)
            if (val_l <= val_r) if not reverse else (val_l >= val_r):
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1

        result.extend(left[i:])
        result.extend(right[j:])
        return result