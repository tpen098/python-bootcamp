def admin_only(function):
    def wrapper(user):
        if user != "admin":
            return "Access denied"

        return function(user)

    return wrapper


@admin_only
def open_records(user):
    return f"Records opened by {user}"


print(open_records("guest"))
print(open_records("admin"))
