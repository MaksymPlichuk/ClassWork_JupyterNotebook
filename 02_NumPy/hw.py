import numpy as np


print("\nTask 1\n")

arr = np.random.randint(0, 51, size=20)
print("Original array:\n", arr)

limit = int(input("\nEnter threshold value: "))
exceedLimit = np.sum(arr > limit)
print(f"Number of elements greater than {limit}: {exceedLimit}")

max_val = np.max(arr)
max_idx = np.argmax(arr)  # np.argmax повертає індекс першого максимального елемента
print(f"Maximum value: {max_val}, index of first occurrence: {max_idx}")

sorted_arr = np.sort(arr)[::-1]
print("Sorted array (descending):\n", sorted_arr)



print("\nTask 2\n")

start = int(input("Enter start of range: "))
end = int(input("Enter end of range: "))

matrix = np.random.randint(start, end + 1, size=(5, 5))
print("\nOriginal 5x5 matrix:\n", matrix)

main_diag = np.diag(matrix)  # Отримання головної діагоналі
print("\nMain diagonal:", main_diag)

diag_sum = np.sum(main_diag)
print("Sum of main diagonal:", diag_sum)

modified_matrix = np.tril(matrix)  # Обнулення елементів строго вище головної діагоналі
print("\nModified matrix (elements above main diagonal set to 0):\n", modified_matrix)



print("\nTask 3\n")

start = int(input("Enter start of range: "))
end = int(input("Enter end of range: "))

sequence = np.random.randint(start, end + 1, size=30)
matrix = sequence.reshape(6, 5)
print("\n6x5 Matrix:\n", matrix)

row_sums = matrix.sum(axis=1)  # rows
print("\nRow sums:", row_sums)

col_maxs = matrix.max(axis=0)  # cols
print("Column maximums:", col_maxs)


print("\nTask 4\n")

start = int(input("Enter start of range: "))
end = int(input("Enter end of range: "))

arr = np.random.randint(start, end + 1, size=15)
print("\nOriginal array:\n", arr)

negative_elements = arr[arr < 0]
print("\nNegative elements:", negative_elements)

modified_arr = np.where(arr < 0, 0, arr)
print("Modified array (negatives replaced with 0):\n", modified_arr)

zero_count = np.count_nonzero(modified_arr == 0)
print("Number of zeros:", zero_count)


print("\nTask 5\n")

length = int(input("Enter array length: "))
arr1 = np.random.randint(0, 11, size=length)
arr2 = np.random.randint(10, 21, size=length)

print("\nFirst array (0-10):", arr1)
print("Second array (10-20):", arr2)

combined_arr = np.concatenate((arr1, arr2))
print("\nCombined array:", combined_arr)

elem_sum = arr1 + arr2
elem_diff = arr1 - arr2

print("\narr1 + arr2:", elem_sum)
print("arr1 - arr2:", elem_diff)


print("\nTask 6\n")

rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

total_elements = rows * cols
matrix = np.arange(1, total_elements + 1).reshape(rows, cols)
print("\nOriginal matrix:\n", matrix)

new_rows = int(input("\nEnter new number of rows: "))
new_cols = int(input("Enter new number of columns: "))


if new_rows * new_cols != total_elements: #Метод reshape() у NumPy вимагає, щоб загальна кількість елементів у матриці залишалася незмінною
    print(f"Error: Cannot reshape {rows}x{cols} ({total_elements} elements) to {new_rows}x{new_cols} ({new_rows * new_cols} elements).")
else:
    new_matrix = matrix.reshape(new_rows, new_cols)
    print("\nReshaped matrix:\n", new_matrix)

    row_mins = new_matrix.min(axis=1)
    row_maxs = new_matrix.max(axis=1)

    print("\nMin values per row:", row_mins)
    print("Max values per row:", row_maxs)

    total_sum = new_matrix.sum()
    print("Total sum of matrix:", total_sum)