def solution(s):
    n,lst, answer = str(s), list(), ""
    for i in n:
        lst.append(int(i))
    lst.sort(reverse=True)
    for j in lst:
        answer = answer + str(j)
    return int(answer)