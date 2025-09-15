import socket
import os
from pathlib import Path
from commands import *

HOSTNAME = socket.gethostname()
USERNAME = os.getlogin()
CWD = os.getcwd()
HOME = Path.home()


while True:
    CWD = os.getcwd()
    print(f'{USERNAME}@{HOSTNAME}:{CWD}$ ', end="")
    command = input()
    if command == "exit":
        break
    elif command[:3] == "cd " or command == "cd":
        if  len(command) > 3 and command[3] == '$':
            print(f'{command[:3]}{parse(command[3:])}')
        else:
            print(command)
    elif command == "ls" or command[:3] == "ls ":
        if len(command) > 3 and command[3] == '$':
            print(f'{command[:3]}{parse(command[3:])}')
        else:
            print(command)
    elif command == "":
        continue
    elif command[:4] == "echo":
        echo(command[5:])
    else:
        print("unknown command")
