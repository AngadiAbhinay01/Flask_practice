def fun(arr):
    n = len(arr)
    arr.sort()
    squared_val = [i*i for i in arr]

    for i in range(n-1,1,-1):
        c_squared = squared_val[i]

        left = 0
        right = i-1

        while left<right:
            if squared_val[left]+squared_val[right] == c_squared:
                return (arr[i],arr[left],arr[right])
            elif squared_val[left]+squared_val[right]<c_squared:
                left = left + 1
            else:
                right = right - 1
    return False
arr	=	[3,	1,	4,	6,	5]
res = fun(arr)
print(res)