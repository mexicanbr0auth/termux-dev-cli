from _typeshed import ProfileFunction
from abc import ABC, abstractmethod
import subprocess
from typing_extensions import IntVar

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
            return "SERVICES INSTALLED" 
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
class VpnTunnelGamesServer(ServicesManager):
    def checkStatus(self):
        cmd_pkg = "pkg list-installed | grep -E 'tor|cloudflared|zerotier-one|nginx'"
        instaled_services = subprocess.run(cmd_pkg, shell=True, capture_output=True, text=True)
        if "tor" in instaled_services.stdout and "cloudflared" in instaled_services and "zerotier-one" in instaled_services and "nginx" in instaled_services:
            print("SERVICES INSTALLED")
        else:
            print("SERVICES NOT INSTALLED")
        
        check = subprocess.run(["ps", "-e"], capture_output=True, text=True)

        if "tor" in check.stdout and "cloudflared" in check.stdout and "zerotier-one" in check.stdout and "nginx" in check.stdout:
            return "SERVICES RUNNING: tor|cloudflared|zerotier-one|nginx"
        else:
            return "SERVICES NOT RUNNING: tor|cloudflared|zerotier-one|nginx"
    def startService(self):
        select = input("""
                       -1 START ALL SERVICES 
                       -2 START ANY SERVICE 
                       -3 EXIT
                       """)
        if select == "1":
            #subprocess.run(None )
        elif select == "2":
            service_name = input("Service Name For Start:")
            #subprocess.run([f"{service_name}"])
            #return f"SERVICE {service_name} STARTED"
        elif select == "3":
            return "EXITING..."
            














