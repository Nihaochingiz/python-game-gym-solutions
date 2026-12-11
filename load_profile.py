import json

def load_profile(fetch, player_id):
    path = f'/players/{player_id}'
    status, body = fetch(path)
    if status == 200:
        d = json.loads(body)
        return d["name"]
    elif status == 404:
        return None
    else:
        raise RuntimeError(f'Статус не 200 и не 404')

print(load_profile({'/players/7': (200, '{"name":"Луна"}')}.__getitem__, 7))  # → 'Луна'
print(load_profile(lambda path: (404, 'not json'), 7))  # → None
