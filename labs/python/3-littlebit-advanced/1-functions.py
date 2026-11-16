
# another concept used in here is arbitrary argumnets
# basically we are allowing to put any numberof parameters to the function call so the arguments will be packed into a dictionary. 
# "args" in this case 
def func(**args):
  for key, value in args.items():
    print("para names: ", key)
    print("para vlaues: ", value)

dict = {"name":"lamidu", "age":23}

func(**dict)

# output:
# para names:  name
# para vlaues:  lamidu
# para names:  age
# para vlaues:  23


# this is called unpacking and we use '**' for that. basically in my knowladge
# it opens up the dictionary and spreads its key values on the place where we unpack it. 