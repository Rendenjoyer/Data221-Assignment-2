def computePower(baseValue, exponentValue):
    return baseValue ** exponentValue

pairs = [(5,2),(3,-1),(4,3),(2,0)]
positiveValueResults = []

for baseValue, exponentValue in pairs:
    if exponentValue < 0:
        continue
    positiveValueResults.append(computePower(baseValue, exponentValue))
print(positiveValueResults)