name = input("what your name ")

match name:
    case "harry" | "hermione" | "ron":
        print("gryffindoor")
    case "draco":
        print("slytherin")
    case _:
        print("who")