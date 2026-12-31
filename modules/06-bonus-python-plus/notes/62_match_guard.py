def describe_status(code):
    match code:
        case 200:
            return "OK"
        case 404:
            return "Not Found"
        case code if 400 <= code < 500:
            return "Client Error"
        case code if 500 <= code < 600:
            return "Server Error"
        case _:
            return "Unknown Status"


print(describe_status(404))
print(describe_status(403))
print(describe_status(503))
