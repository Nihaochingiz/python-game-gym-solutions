def harvest_day(planted, growth_days):
    harvest_season = 28
    growth_period = planted + growth_days
    
    if growth_period > 28:
        return None
    return growth_period
    
