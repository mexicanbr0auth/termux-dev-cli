from abc import ABC, abstractmethod
import subprocess

class ServicesManager(ABC):
    def __init__(self) -> None:
        super().__init__()
        
    @abstractmethod
    def checkStatus(self):
        pass
        
    @abstractmethod
    def startService(self):
        pass
        
    @abstractmethod
    def stopService(self):
        pass


class SshFtpServices(ServicesManager):
    
    def checkStatus(self):
        cmd_pkg = "pkg list-installed | grep -E 'openssh|ftp'"
        instaled_services = subprocess.run(cmd_pkg, shell=True, capture_output=True, text=True)
        
        if "openssh" in instaled_services.stdout and "ftp" in instaled_services.stdout:
            print("SERVICES INSTALLED") 
        else:
            return "SERVICES NOT INSTALLED"

        check = subprocess.run(["ps", "-e"], capture_output=True, text=True)
        if "sshd" in check.stdout and "ftp" in check.stdout:
            return "SSH & FTP SERVICE RUNNING"
        else:
            return "SSH & FTP SERVICE NOT RUNNING"

    def startService(self):
        port = int(input("Select Port For Start SSHD Service: "))
        subprocess.run(["sshd", "-p", str(port)])
        return f"SSH SERVICE STARTED ON PORT {port}"

    def stopService(self):
        select = input("Stop Ssh or Ftp: ").lower()
        if select == "ssh":
            subprocess.run(["pkill", "-f", "sshd"])
            print("SSHD KILLED")
        elif select == "ftp":
            subprocess.run(["pkill", "-f", "ftp"])
            print("FTP KILLED")
        else:
            return f"Invalid Command: {select}"

