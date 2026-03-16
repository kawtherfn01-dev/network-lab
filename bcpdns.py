import socket

success = 0
fail = 0

release = open("dns_release_note.txt", "w")

domains = ["google.com", "amazon.com", "openai.com"]

for domain in domains:
    print("Testing", domain)

    try:
        ip = socket.gethostbyname(domain)
        print("IP:", ip)
        print("_________________________")

        release.write(domain + " OK\n")
        success += 1

    except:
        print("DNS failed")
        release.write(domain + " FAILED\n")
        fail += 1
release = open("release_note_dns.txt", "w")
release.write("\nDomains tested: " + str(success + fail))
release.write("\nReachable: " + str(success))
release.write("\nNot reachable: " + str(fail))

release.close()

print("DNS release note saved in release_note_dns.txt")
