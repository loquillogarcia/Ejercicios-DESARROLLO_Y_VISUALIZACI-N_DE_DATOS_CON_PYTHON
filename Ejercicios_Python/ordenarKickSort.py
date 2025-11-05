import random

li = [x for x in range(1,31)]
random.shuffle(li)
print(li)

def partition(array, low, high):
  pivot = array[high]
  i = low - 1

  for j in range(low, high):
     if array[j] <= pivot:
       i += 1
       array[i], array[j] = array[j], array[i]

  array[i+1], array[high] = array[high], array[i+1]
  return i+1

def quicksort(array, low=0, high=None):
  if high is None:
    high = len(array) - 1

  if low < high:
    pivot_index = partition(array, low, high)
    quicksort(array, low, pivot_index-1)
    quicksort(array, pivot_index+1, high)

quicksort(li)
print(li)


print(3 * 'abc' + 'xyz')
# df.to_excel('archivo.xlsx')

my_list = [[0, 1, 2, 3] for i in range(2)]
print(my_list)


my_list = [i for i in range(-1, 2)]
print(len(my_list))

