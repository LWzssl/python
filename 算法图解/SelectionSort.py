# ##选择排序
# def findSmallest(param):
#     smallest = param[0]
#     smallest_index = 0
#     for i in range(1, len(param)):
#         if param[i] < smallest:
#             smallest = param[i]
#             smallest_index = i
#     return smallest_index
#
#
# def selectionSort(param):
#     arr = []
#     for i in range(len(param)):
#         smallest = findSmallest(param)
#         arr.append(param.pop(smallest))
#     return arr
#
#
# print(selectionSort([5, 3, 6, 2, 10]))
#
def findSmallest(arr):
    smallest = arr[0]
    smallest_index = 0
    for i in range(1, len(arr)):
        if arr[i] < smallest:
            smallest = arr[i]
            smallest_index = i
    return smallest_index
def selectionSort(arr):
    newArr = []
    for i in range(len(arr)):
        smallest = findSmallest(arr)
        newArr.append(arr.pop(smallest))
    return newArr
print(selectionSort([5, 3, 2, 6, 10]))
