parking = [
    [1, 0, 2],
    [1, 0, 1],
    [2, 0, 1],
]


def parking_summary(parking):
    summary = {"total": 0, "occupied": 0, "free": 0}
    for row in parking:
        for place in row:
            if place == 1:
                summary["occupied"] += 1
                summary["total"] += 1
            elif place == 2:
                summary["free"] += 1
                summary["total"] += 1
    return summary


print(parking_summary(parking))
