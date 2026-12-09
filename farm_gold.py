def farm_gold(creeps: int, gold_per_creep: int, bonus: int = 0) -> int:
    gold_sum = creeps * gold_per_creep + bonus
    return gold_sum
