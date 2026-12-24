def match(taste, movie):
    # taste: how much you like each genre [action, romance, horror, comedy]
    # movie: how much of each genre the movie has
    # return one number: how much you'll enjoy it
    ans = 0
    for x, y in zip(taste, movie):
        ans += (x*y)

    return ans
