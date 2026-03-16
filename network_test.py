import socket 
import os 

domains = ["google.com", "amazon.com", "openai.com"]

success = 0 
fail = 0 

report = open ("net_report.txt" , "w")

for domain in domains:
     print ("testing dns for " , domain)
     try:
         ip = socket.gethostbyname(domain)
         response = os.system("ping -c 1 " + ip)

         if response == 0:
            print("Ping OK")
            success += 1
            report.write(domain + " PING OK\n")
         else:
            print("Ping FAILED")
            fail += 1
            report.write(domain + " PING FAILED\n")
         print ("IP:"  , ip)
         report.write ( domain + " DNS OK " + ip + "\n")
     except:
         print ("DNS failed for "  ,domain)
         report.write ( domain + " DNS failed \n")
         



release = open("release_note.txt", "w")

release.write("Release Note\n")
release.write("Domains tested: " + str(success + fail) + "\n")
release.write("Reachable: " + str(success) + "\n")
release.write("Not reachable: " + str(fail) + "\n")

release.close()

print("Release note saved in release_note.txt")
