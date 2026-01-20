# 1. string example
command = "finish"

match command.lower():
    case "start":
        print("let's start the race")
    case "stop":
        print("it's emergency")
    case "finish":
        print("race finished")
    case _:
        print("Unknown command.")
print('_'*20)

# 2. number example
grade = 35

match grade:
    case 100:
        print("perfect score!")
    case n if n >= 90:
        print("excellent!")
    case n if n >= 70:
        print("good")
    case n if n >= 35:
        print("passing marks")
    case _:
        print("Needs improvement.")
print('_'*20)

# 3. list example
colors = ["red"]

match colors:
    case ["red"]:
        print("stop")
    case ["yellow"]:
        print("slow down")
    case ["green"]:
        print("it's clear")
    case []:
        print("The list is empty.")
print('_'*20)

# 4. dictionery example
student = {"study":"laptop"}

match student:
    case{"study":"books"}:
        print("it's necessory")
    case{"study":"pen"}:
        print("for writing")
    case{"study":"laptop"}:
        print("for coding")
    case{"study":"mobile"}:
        print("for communication")
    case _:
        print("not mentioned")
print('_'*20)

# 5. set example
tools = {"excel"}
    
match tools:
    case _ if "excel" in tools:
        print("for data analysis")
    case _ if "powerbi" in tools:
        print("for data visualization")
    case _ if "python" in tools:
        print("for scripting")
    case _:
        print("not mentioned")
print('_'*20)

# 6. tuple example
status = ("admin",)

match status:
    case ("admin",):
        print("full access")
    case ("user",):
        print("limited access")
    case ("guest",):
        print("view only access")
    case _:
        print("no access")
print('_'*20)