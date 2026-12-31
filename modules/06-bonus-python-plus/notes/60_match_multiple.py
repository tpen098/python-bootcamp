def run(command):
    match command:
        case "add" | "create" | "new":
            return "Adding a song"
        case "remove" | "delete":
            return "Removing a song"
        case _:
            return "Unknown command"


print(run("new"))
print(run("delete"))
print(run("dance"))
