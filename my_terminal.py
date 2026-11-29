import subprocess
def run_command(command):
    print(" >>>>>>>> MY TERMINAL <<<<<<<<")
    risky =["mkdir","sudo","shutdown","reboot","kill","format"]
    for word in risky:
        if word in command.lower():
            confirm =input(f"WARNING: The command '{command}' may be risky. Are you sure you want to run it? (yes/no): ")
            if confirm.lower() != "yes":
                print("User denied the access")
    result = subprocess.run(command,shell=True,capture_output=True,text=True)
    return(result.stdout or result.stderr).strip()
