with open ("example.txt", "w") as file:
    file.write("How are you doing today?")
    
with open ("example.txt", "r") as file:
    content = file.read()
    print(content)

new_data = "\nI hope you are having a great day!"
with open ("example.txt", "a") as file:
    file.write(new_data)
   
    print(new_data)

try:
    with open("example.txt", "r") as file:
        content = file.read()
except FileNotFoundError:
    print("The file does not exist.Please check the file path and try again.")
else:
    print(content)  
    