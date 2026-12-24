import numpy as np
import math

def listen(query, keys):
    # query: what "it" is looking for, [animal, place]
    # keys: one row per word, what each word is, [animal, place]
    # return one share per word: how much "it" listens to it
    scores = [sum(q * k for q, k in zip(query, key)) for key in keys]

    max_score = max(scores)
    weights = [math.exp(s - max_score) for s in scores]
    total = sum(weights)

    return [w / total for w in weights]
