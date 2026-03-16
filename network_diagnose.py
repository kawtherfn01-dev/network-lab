import os 
import socket 
success = 0
fail = 0
report = open ("diagnose_report.txt" , "w")

print ("----netwoerk diganostis---")

#check IP
print (" IP addresse :") 
os.system(" ip addr show eth0")

report.write(" ip chek : ok \n" )
success += 1 

#check gatway
print("\nGateway:")
gatway = os.popen("ip route | grep default").read()

if gatway:
   print (gatway)
   report.write( " Gatway check : OK \n")
   success += 1 
else:
   report.write(" Gatway check : FAILED \n")
   fail += 1


#check dns 
print (" \n DNS server :")
dns = os.popen(" cat /etc/resolv.conf | grep nameserver").read()
if dns:
   print(dns)
   report.write( "DNS check : OK \n")
   success += 1
else:
   report.write (" DNS check : FAILED\n")
   fail += 1


#test intrnet
print (" \n testing Internet connectivity" )
Test = os.system (" ping -c 2 google.com")
if Test == 0:
    report.write("Internet chek : OK \n")
    success += 1
else:
     report.write("Internet check: FAILED\n")
     fail += 1 



#DHCP chek 
print ( "\n DHCP check:")
dhcp = os.popen ("hostname -I").read()

if dhcp: 
   print ("DHCP IP:" , dhcp)
   report.write(" DHCP check : OK \n")
   success +=1
else:
   report.write(" DHCP check: FAILED\n")
   fail += 1


report.close()
# Release note
release = open("diagnose_release_note.txt", "w")

release.write("Network Diagnose Release Note\n")
release.write("Tests executed: " + str(success + fail) + "\n")
release.write("Success: " + str(success) + "\n")
release.write("Failed: " + str(fail) + "\n")

release.close()
