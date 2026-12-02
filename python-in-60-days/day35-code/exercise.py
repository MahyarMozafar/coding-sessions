# Day 35 exercise: get the cafe's secret out of the function with return.
def order(drink="Chai"):
    secret = "Darchin"
    print("Yek", drink)
    return secret          # send the secret out of the function's room


r = order()                # what order gives back goes into r
print(r)                   # Darchin
