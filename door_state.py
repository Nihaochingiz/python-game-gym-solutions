def door_state(keys, required):
            keys_value = list(keys)[0]
            if required == '':
                raise ValueError('Аргумент required не должен быть пустым')
            elif keys_value == required:
                return 'open'
            else:
                return 'locked'

print(door_state({'simple'}, 'simple'))  # → 'open'
print(door_state({'simple'}, 'Simple'))  # → 'locked'
print(door_state({'simple'}, ''))  # → 'locked'