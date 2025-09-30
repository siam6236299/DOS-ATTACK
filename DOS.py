import requests
import os
os.system('clear')
print("""
 ___________                      ________  ________   ________    _________
\__    ___/__.__.______   ____   \______ \ \______ \  \_____  \  /   _____/
  |    | <   |  |\____ \_/ __ \   |    |  \ |    |  \  /   |   \ \_____  \ 
  |    |  \___  ||  |_> >  ___/   |    `   \|    `   \/    |    \/        \
  |____|  / ____||   __/ \___  > /_______  /_______  /\_______  /_______  /
          \/     |__|        \/          \/        \/         \/        \/
 


 Auture : Siam Islam
 
 """)
target=input("Enter Your Target URL:")
while True:
     r=requests.get(target)
     print(f"[{target} > status >= {r.status_code}")


