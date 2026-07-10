f = open("name.txt", "r")
names = f.read().splitlines()

num = len(names)
vowel = [name for name in names if name[0].lower() in "aeiou"]
nvowel = len(vowel)
longest = max(names, key=len) if names else None

print("Number of names: ", num)
print("Number of names starting with a vowel: ", nvowel)
print("Longest name: ", longest)
f.close()
