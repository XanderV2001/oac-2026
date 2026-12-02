knownIds = dict()

with open("input", "r") as input:
  for line in input:
    id = line.strip("\n")
    if id == '':
      continue
    parsedId = int(id)

    knownIds[parsedId] = knownIds.get(parsedId, 0) + 1

sortedIds = sorted(knownIds.items(), key=lambda item: item[1])

lastThree = sortedIds[-3:]

acc = 1
for id in lastThree:
  acc = acc * id[0]

print (acc)