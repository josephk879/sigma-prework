def find_min_max(num_list):
    '''Function that when given a list of integers, 
    returns the minimum and maximum'''
    num_list.sort()
    min_max = [num_list[0], num_list[-1]]
    print(min_max)


find_min_max([2, 6, 3, -24, 98, 72, -4])  # Example list to check code works
