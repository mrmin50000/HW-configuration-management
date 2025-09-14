import os
import re

def cd(path):
    print(f"cd {path}")

def echo(text):
    print(parse(text))

def ls():
    print("ls")

def parse(var):
    pattern = r'^\$\w+$'
    match = re.search(pattern, var)
    if match:
        return os.environ.get(var[1:])
    else:
        return var

def shit(SHITRC_PATH, HOSTNAME, USERNAME):
    with open(SHITRC_PATH, "r") as file:
        contents = file.readlines()
        for command in contents:
            CWD = os.getcwd()
            print(f'{HOSTNAME}@{USERNAME}:{CWD}$ {command}', end="")
            if command == "exit":
                exit()
            elif command[:3] == "cd ":
                cd(command[3:])
            elif command == "ls":
                ls()
            elif command == "":
                continue
            elif command[:4] == "echo":
                echo(command[5:])
            else:
                print("unknown command")

