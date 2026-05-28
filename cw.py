l = [1,2,3]
t = (1,2,3)

print(l)
print(t)

l[1] = 4
print(l)
#t[1] = 4
print(t)

#Once you have created the tupple, modification is not allowed in the tupple.

dic = {
    "apple" : 1,
    "banana" : 2,
    "orange" : 3
}
print(dic.keys())
print(dic.values())

dic["orange"] = 4
print(dic["orange"])

dic["berry"] = 5
print(dic)

#Keys should be unique , values can be repeated

v1 = "Forty years of modern art 1945-1985"
dic2 = {
    "a" : 0,
    "e" : 0,
    "i" : 0,
    "o" : 0,
    "u" : 0
}
for letter in v1:
    if letter == "a":
        dic2["a"] += 1
    elif letter == "e":
        dic2["e"] += 1
    elif letter == "i":
        dic2["i"] += 1
    elif letter == "o":
        dic2["o"] += 1
    elif letter == "u":
        dic2["u"] += 1
print(dic2)

dic3_l = ["cat","act","tac","care","race","acre","steal","least","tales","teals","tesla","opts","spot","post","tops","pots"]
dic3_d = {}
for word in dic3_l:
    testl = list(word)
    testl.sort()
    #print(testl)
    testl = "".join(map(str, testl))
    #print(testl)
    dic3_d[testl] = word
print(dic3_d)