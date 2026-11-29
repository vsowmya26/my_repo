# Task 1 – OS module
# import os

# script_location = os.path.dirname(os.path.abspath(__file__))
# file_path = os.path.join(script_location, "day15.py")

# if os.path.isfile(file_path):
#     print("File exists")
# else:
#     print("File does not exist")

# Task 2 — Execute system commands using
# import subprocess


# def execute_command(cmd):
    
#     try:
#         command = subprocess.run(cmd, capture_output=True, text=True, )
#         if command.returncode == 0:
#             print("Command executed successfully")
#             return {'stdout': command.stdout ,
#                     'stderr': "" ,
#                     'returncode': command.returncode ,
#                     'status': 'SUCCESS'
#                       }
#         else:
#             print(command.stderr)
#             return {'stdout': "",
#                     'stderr': command.stderr ,
#                     'returncode': command.returncode ,
#                     'status': 'FAILED'
#                       }
        
#     except FileNotFoundError as f:
#         return {
#     "stdout": "",
#     "stderr": f"{f}",
#     "returncode": None,
#     "status": "NOT_FOUND"
# }

# print(execute_command(["whoami"]))
# print(execute_command(["whoamii"]))
# print(execute_command(["git", "whoami"]))
# print(execute_command(["git", "status"]))

# Task -3 Multi-command SRE diagnostic script
import subprocess

commands = [
    ["python", "-c", "import time; time.sleep(10)"],
     ["whoami"],
    ["pwd"],
    ["git", "status"],
    ["git", "whoami"],
    ["whoamii"]
]


def execute_command(cmd):
    
    try:
        command = subprocess.run(cmd, capture_output=True, text=True, check=True, timeout=5)

        return {'cmd': cmd,
                    'stdout': command.stdout ,
                    'stderr': command.stderr ,
                    'returncode': command.returncode ,
                    'status': 'SUCCESS'
        }
        
    except FileNotFoundError as f:
        return {'cmd': cmd,
    "stdout": "",
    "stderr": f"{f}",
    "returncode": None,
    "status": "NOT_FOUND"
}
    except subprocess.CalledProcessError as e:
            return {'cmd': cmd,
        "stdout": e.stdout,
        "stderr": e.stderr,
        "returncode": e.returncode,
        "status": "FAILED"
    }
    except subprocess.TimeoutExpired as t:
        return {'cmd': cmd,
                "stdout": t.stdout,
                "stderr": t.stderr,
                "returncode": None,
                "status": "TIMEOUT"
            }

output = []
for cmd in commands:
    result = execute_command(cmd)
    output.append(result)

successful_cmd_count = 0
failed_cmd_count = 0
not_found_count = 0
timeout_count = 0
with open("c:/Users/navee/Documents/Github_sowmya/my_repo/Python-30-days/day-15/system_diagnostic_report.txt", 'w') as file:
    file.write("SYSTEM DIAGNOSTIC REPORT")
    file.write("-----------------------------")
    for item in output:

        file.writelines(f'''
    Command: {" ".join(item["cmd"])}
    Status: {item['status']}
    ReturnCode: {item['returncode']}
    Stdout: {item['stdout']}
    StdError: {item['stderr']} 
        ''')

        if item['status'] == "SUCCESS":
            successful_cmd_count += 1
        elif item['status'] == "FAILED":
            failed_cmd_count += 1
        elif item['status'] == "TIMEOUT":
            timeout_count += 1
        else:
            not_found_count +=1

    file.writelines(f'''
Command Executed Summary
-----------------------------
Total Command executed: {len(output)}
Successful Command count: {successful_cmd_count}
Failed Command count: {failed_cmd_count}
Time out Command count: {timeout_count}
Not Found Command count: {not_found_count}
''')


#Task - 4  Final production SRE diagnostic challenge




# -----------------Q & A -------------------------------------
# Why should we use subprocess.run() instead of os.system() for production automation?
#subprocess.run() , gives us bettre control , in capturing output , std error, return code and exeception handling
# os.system() can execute external commands too. It isn't restricted to operating-system commands.

# What is the purpose of capture_output=True?
# capture_outpue=True, helps o capture output in file or can help to export the ouput for a later check or report generation .

# Why should we use a timeout when executing remote or external commands?
# to avaoid resource consumption and to conitnue the script execution further 

# What is the difference between stdout and stderr?
# stdout - return the successful command execution ouput 
# stderr - returns the non-zero executed commands error
# These are available in memory and helpul in report generating reports .

# Why should we avoid using shell=True when it isn't required?
#  We should avoid shell=True unless necessary because it introduces command-injection risks when user-controlled input is included in commands. Using a list of arguments with the default shell=False is generally safer and gives better control over command execution

# Five reasons to avoid unnecessary shell=True:
# 1. Security risk from command injection.
# 2. Shell interprets special characters and operators.
# 3. Quoting and escaping become more complicated.
# 4. Behavior can differ across operating systems and shells.
# 5. An additional shell process is involved.
# Interview-ready answer:

# We should avoid shell=True unless necessary because it introduces command-injection risks when user-controlled input is included in commands. Using a list of arguments with the default shell=False is generally safer and gives better control over command execution.

# The main difference is control.
# os.system()	subprocess.run()
# Executes a command through a system shell	Executes a process directly by default
# Limited output handling	Captures stdout and stderr
# Limited return-code handling	Provides return code
# No built-in timeout parameter	Supports timeout
# Less flexible	More control over process execution