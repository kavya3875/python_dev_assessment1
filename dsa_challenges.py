def filter_and_sort_evens(numbers):
    evens = []

    for num in numbers:
        if num % 2 == 0:
            evens.append(num)

    evens.sort()
    return evens

def count_character_frequency(text):
    freq = {}

    text = text.lower()

    for char in text:
        if char in freq:
            freq[char] += 1
        else:
            freq[char] = 1

    return freq

print(filter_and_sort_evens([5, 2, 8, 1, 4]))
print(count_character_frequency("Hello World"))