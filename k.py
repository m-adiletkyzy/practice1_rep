n=input()
c=n.replace(" ", " ").lower()
if c==c[::-1]:
    print("yes")
else:
    print("no")