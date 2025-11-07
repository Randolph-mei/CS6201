# initial comments here
def polarity(v):
    if v > 0:
        return "Positive."
    elif v < 0:
        return"Negative."
    else:
        return "Zero."

print(polarity(4))
print(polarity(-2))
print(polarity(0))