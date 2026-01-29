#Get the characters from the start to position 5 (not included):
b = "Hello, World!"
print(b[:5])

x = "Huuyyg, jjhgfderv!"
print(x[2:]) #all the way to end

#From: "o" in "World!" (position -5) To, but not included: "d" in "World!" (position -2):
c = "Hello, World!"
print(c[-5:-2])
#returns the string in upper case:
a = "Heeetf, kiiuh!"
print(a.upper())

p = "SSRFGV IUUUO!"
print(p.lower())

#strip() removes any whitespace from the beginning or the end:
a = "  HHGRRds,nhhh! "
print(a.strip()) # returns "Hello, World!"


#The replace() method replaces a string with another string:
a = "Hello, Worhld!"
print(a.replace("H", "J"))