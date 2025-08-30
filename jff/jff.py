def cost(a, b, n, m):
	cost = 0
	
    for i in range(min(m,n)):
		if a[i] != b[i]:
			cost+=1
	cost += max(m,n) - min(m,n)
    return cost

n, m = map(int, input().split())
a = list(map(int, input().split()))
b = list(map(int, input().split()))

print(cost(a, b))