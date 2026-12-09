def load_class(weight, limit):
    weight_times_ten = weight * 10
    if weight >= limit:
        return "overloaded"
    if weight_times_ten >= limit * 7:
        return "heavy"
    if weight_times_ten >= limit * 3:
        return "medium"
    return "light"
    
    
