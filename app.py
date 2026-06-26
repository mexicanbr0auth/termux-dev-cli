from abc import ABC, abstractmethod
from re import sub
import subprocess





class ServicesManager(ABC):
    def __init__(self) -> None:
        super().__init__()
    @abstractmethod 
    def checkStatus(self):
        pass
    def startService(self):
        pass
    def stopService(self):
        pass


class SshFtpServices(ServicesManager):
    def __init__(self) -> None:
        super().__init__()
        self.instaled_services = subprocess.run(["pkg list-installed","grep -E  openssh|ftp "])

    def checkStatus(self):
        check = subprocess.run(["ps", "-e"], capture_output=True, text=True)
        if "sshd" in check.stdout and "ftp" in check.stdout:
            return "SSH & FTP SERVICE RUNNING"
        
            return "SSH & FTP SERVICE NOT RUNNIG"
    def startService(self):
        port = int(input("Select Port For Start SSHD Service: "))
        subprocess.run(["sshd", f"-p {port}"])
        return f"SSH SERVICE STARTED ON PORT {port}"
    def stopService(self):
        select = input("Stop Ssh or Ftp: ").lower()
        if select == "ssh":
            subprocess.run(["pkill", "-f sshd"])
            print("SSHD KILLED")
        elif select == "ftp":
            subprocess.run(["pkill", "-f ftp"])
            print("FTP KILLED")
        else:
            return f"Invalid Command: {select}"

            


