def create_file(name):
    f=open(name, "w")
    f.close()
    print("File criated successfully!")

def write_file(name):
    data = input("Enter data to write: ")
    f = open(name, "w")
    f.write(data)
    f.close()
    print("Data written successfully!")

def read_file(name):
    f = open(name, "r")
    print("File Content:")
    print(f.read())
    f.close()

def append_file(name):
    data = input("Enter data to append: ")
    f = open(name, "a")
    f.write(data)
    f.close()
    print("Data appended successfully!")