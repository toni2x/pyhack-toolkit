# to fetch ip domain name for testing


# the method for testing
import dns.resolver




# the input
transfer = str(input("Please enter domain: "))


#the process
domain = dns.resolver.resolve(transfer, "A")


# the output
for record in domain:

    print(record)
