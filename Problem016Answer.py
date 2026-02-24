
def removeDuplicates(A):
        k = 0
        i = 0
        while i < len(A):
            if i == 0:
                k+=1
                i+=1
            else:
                if A[i] != A[i-1]:
                    k = 1
                    i+=1
                elif A[i] == A[i-1] and k == 1:
                    k+=1
                    i+=1
                elif A[i] == A[i-1] and k > 1:
                    k += 1
                    A.pop(i)
                else:
                    i+=1
        ans = len(A)
        return ans
x = [1, 1, 1, 2, 2, 3]
ans = removeDuplicates(x)
print(ans)
