#Task 1
try:
    with open("sample.txt",'r') as f:
        content = f.readlines()
        print("Reading file content:")
        for i in range(len(content)):
            print(f"Line {i+1}: {content[i]}")
except FileNotFoundError:
    print("Error: The file 'sample.txt' was not found.")

#Task 2
user = input("Enter text to write to the file: ")
with open("output.txt",'w') as f:
    content = f.write(user)
    print("Data successfully written to output.txt.")
app = input("Enter additional text to append: ")
with open("output.txt","a") as f:
    content = f.write("\n" + app)
    print("Data successfully appended.")
with open("output.txt","r") as f:
    print("Final content of output.txt:")
    for i in f:
        print(i.strip())