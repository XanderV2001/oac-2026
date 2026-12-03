knownIds = dict()

with open("input", "r") as input:
  for line in input:
    id = line.strip("\n")
    if id == '':
      continue
    parsedId = int(id)

    knownIds[parsedId] = knownIds.get(parsedId, 0) + 1

sortedIds = sorted(knownIds.items(), key=lambda item: item[1])

firstThree = sortedIds[:3]
lastThree = sortedIds[-3:]

acc = 1
for id in lastThree:
  acc = acc * id[0]

acc2 = 1
for id in firstThree:
  acc2 = acc2 * id[0]

print ("Result part 1: ", acc)
print ("Result part 2: ", acc2)