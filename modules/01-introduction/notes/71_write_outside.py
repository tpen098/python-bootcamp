outer_variable = 10


def function():
    outer_variable = 999
    print("Inner", outer_variable)


function()
print("Outer", outer_variable)
