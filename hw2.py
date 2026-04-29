import numpy as np

# random array
np.random.seed(42)
array = np.random.uniform(-100, 100, size=200).round(2)
print(f'Array: {array}')

# filtering by positive values
array_filtered = array[array > 0]
print(f'\nOnly positive values: {array_filtered}')

# replacing negative walues with 0
negative_to_zeroes = array
negative_to_zeroes[negative_to_zeroes < 0] = 0
print(f'\nArray with negative values replaced: {negative_to_zeroes}')

# mean value
mean = negative_to_zeroes.mean()
print(f'\nMean: {mean}')