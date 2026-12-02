# Day 35: Default values and scope (the café's usual; the secret recipe stays in the function) (the code from the video)

# def order(drink="Chai"): order() and order("Ghahve")
def order(drink="Chai"):
    print("Yek", drink)
order()
order("Ghahve")

# scope: the secret made inside the function, print(secret) outside → NameError
# (this part shows a NameError on purpose, so it is a comment here: remove the # to see it)
# def order(drink="Chai"):
#     secret = "Darchin"
#     print("Yek", drink)
# order()
# print(secret)

