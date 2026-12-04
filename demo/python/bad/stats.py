def process(data):
    total = 0
    for x in data:
        total = total + x
    try:
        return total / len(data)
    except ZeroDivisionError:
        return 0
