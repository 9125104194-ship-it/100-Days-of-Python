class SecondLargest:
    def find_second_largest(self, numbers):
        largest = float('-inf')
        second = float('-inf')

        for num in numbers:
            if num > largest:
                second = largest
                largest = num

            elif num > second and num != largest:
                second = num

        if second == float('-inf'):
            return "No second largest distinct number"

        return second


obj = SecondLargest()

numbers = [10, 20, 30, 30, 40, 40]

result = obj.find_second_largest(numbers)

print("Second largest:", result)