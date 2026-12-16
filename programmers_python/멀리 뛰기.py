def solution(n):
    
    if n == 1:
        return 1
    
    else:
        box = [1,2] + [0] *(n-2)
        for i in range(2, n):
            box[i] = box[i-1] + box[i-2]
        answer = box[-1]
        
        return answer%1234567