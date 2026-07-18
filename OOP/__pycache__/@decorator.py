#DECORATOR: A fucntion that extends the behaviour of anthor function

#without  modifying the base function
#pass the base function as an argument to the decorator
#  @add_Sprinkles----> get_ice_cream("vanilla")
def add_sprinkles(function):
    def wrapper():
        print("You added Sprinkles 🧁")
        #print(f"Here is your ice cream 🍨")
        function()
        #function()
    return wrapper  #returning values


def add_fudge(function):
    def wrapper():
        print("You added fudge 🍫")
        function()
    return wrapper
#return whole function
#apply decorator function to base function , preceeding that function add decorator
#@add_fudge
@add_sprinkles
@add_fudge
def get_ice_cream(): #base function 
    print(f"Here is your ice cream 🍨")

print("___________________________________________________________")
get_ice_cream() #if this function is not called then nothing will printed
print("___________________________________________________________")



print("________SECOND METHOD_______________")


def add_sprinkles1(function):
    
    print("You added Sprinkles 🧁")
    print(f"Here is your ice cream 🍨")
        
#return whole function
#apply decorator function to base function , preceeding that function add decorator
@add_sprinkles1
def get_ice_cream1(): #base function 
    print(f"Here is your ice cream 🍨")

print("___________________________________________________________")
#get_ice_cream1() #if this function is not called then nothing will printed
print("___________________________________________________________")



print("____________GET_ICE_CREAM_HAS ATTRIBUTE_______________")


def add_sprinkles2(function):
    def wrapper(*args, **kwargs):
        print("You added Sprinkles 🧁")
        #print(f"Here is your ice cream 🍨")
        function(*args, **kwargs)
        #function()
    return wrapper  #returning values


def add_fudge2(function):
    def wrapper(*args, **kwargs):
        print("You added fudge 🍫")
        function(*args, **kwargs)
    return wrapper
#return whole function
#apply decorator function to base function , preceeding that function add decorator
#@add_fudge
@add_sprinkles2
@add_fudge2
def get_ice_cream2(flavour): #base function 
    print(f"Here is your {flavour} ice cream 🍨")

print("___________________________________________________________")
get_ice_cream2("Vanilla") #if this function is not called then nothing will printed
print("___________________________________________________________")
get_ice_cream2("Chocolate")
print("___________________________________________________________")