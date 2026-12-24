def scores(movies, taste):
    # movies: the catalogue (a numpy array), one row per movie: how much of each genre it has
    # taste: how much you like each genre (a numpy array), the same genres in the same order
    # return how much you'll enjoy each movie: one score per movie
    ans = []
    for movie in movies:
        temp = 0
        for x, y in zip(movie, taste):
            temp += (x * y)
        ans.append(temp)
    
    return ans
