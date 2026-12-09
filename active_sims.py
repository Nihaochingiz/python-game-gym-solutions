import json, re

def active_sims(payload):
    active_users = []
    m = re.search(r"\[.*\]", payload, re.DOTALL)
    users = json.loads(m.group(0))

    if users == []:
        return []

    for user in users:
         if user['active'] == True:
            active_users.append(user['name'])
    return active_users

print(active_sims('[{"name":"Лия","active":true},{"name":"Max","active":false}]')) # → ['Лия']
print(active_sims('[]'))  # → []