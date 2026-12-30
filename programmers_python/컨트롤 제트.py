def solution(s):
    lst, answer = list(map(str, s.split())), 0
    box = ""
    
    for i in lst:
        if i =="Z":
            answer = answer - int(box)
        else:
            answer = answer + int(i)
            box = i
            
    return answer