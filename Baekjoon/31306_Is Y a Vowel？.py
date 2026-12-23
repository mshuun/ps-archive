s = input()

a = sum(s.count(i) for i in "aeiou")

print(a, a + s.count("y"))
