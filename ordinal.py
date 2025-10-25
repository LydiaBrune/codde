def ordin(ch):
    if ch in 'abcdefghijklmnopqrstuvwxyz':
        o=ord(ch)-97
    else:
        o=ord(ch)-65
        return o
mew=list(input())
sum=0
for i in range(len(mew)):
    if mew[i]==' ':
        sum-=2*ordin(mew[i-1])
    else:
        sum+=ordin(mew[i])
print(sum)
