from app import SshFtpServices

services = SshFtpServices()


while True:
    print("""
      -1 CHECK SERVICE AND INSTALLED
      -2 START SERVICES
      -3 STOP SERVICES 
      -4 EXIT
      """)
    menu = input("Select Option: ")
    if menu == "1":
        check = services.checkStatus()
        print(check)
    elif menu == "2":
        start = services.startService()
        print(start)
    elif menu == "3":
        stop = services.stopService()
        print(stop)
    elif menu == "4":
        print("EXITING... 👋")
        exit(0)


