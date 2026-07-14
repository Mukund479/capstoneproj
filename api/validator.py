def validate_users(users):

    valid_users = []

    required_fields = [
        "id",
        "name",
        "email"
    ]

    for user in users:

        if all(field in user for field in required_fields):
            valid_users.append(user)

    return valid_users
