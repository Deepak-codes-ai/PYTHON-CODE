import os

directory_path = "/MinGW"

content = os.listdir(directory_path)

for item in content:
    print(item)
