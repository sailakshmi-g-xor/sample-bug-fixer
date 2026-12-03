users = [
    {"id": 1, "name": "Alice"},
    {"id": 2, "name": "Bob"}
]


def get_user(user_id):
    for user in users:
        if user["id"] == user_id:
            return user
    return None
