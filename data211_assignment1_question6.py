import math

def circleAreaCoverage(radiusOfCircle1, radiusOfCircle2):
    if not isinstance(radiusOfCircle1, int) or not isinstance(radiusOfCircle2, int):
        return "Values must be integers"
    if radiusOfCircle1 <= 0 or radiusOfCircle2 <= 0:
        return "Values must be positive"
    areaOfCircle1 = radiusOfCircle1 * radiusOfCircle1
    areaOfCircle2 = radiusOfCircle2 * radiusOfCircle2

    smallerCircle = min(areaOfCircle1, areaOfCircle2)
    largerCircle = max(areaOfCircle1, areaOfCircle2)

    coveragePercentage = (smallerCircle/largerCircle) * 100
    return coveragePercentage
print(circleAreaCoverage(10, 5))