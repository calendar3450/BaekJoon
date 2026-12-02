def solution(prices):
    answer = []
    stack = []
    diction = {}
    n = len(prices)
    
    for i in range(n):
        while stack and prices[stack[-1]] > prices[i]:
            p = stack.pop()
            diction[p] = i - p
        
        stack.append(i)
        
    while stack:
        p = stack.pop()
        diction[p] = n-p-1
    
    for i in range(n):
        answer.append(diction[i])
    
    return answer