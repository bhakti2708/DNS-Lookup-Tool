import dns.resolver
import whois

domain = input("Enter Domain: ")

print("\n===== DNS LOOKUP =====\n")

records = ["A", "AAAA", "MX", "NS", "CNAME", "TXT"]

for record in records:
    try:
        answers = dns.resolver.resolve(domain, record)

        print(f"\n{record} Records")

        for data in answers:
            print(data)

    except:
        print(f"\nNo {record} Record Found")

print("\n===== WHOIS =====\n")

try:
    w = whois.whois(domain)

    print("Registrar :", w.registrar)
    print("Creation Date :", w.creation_date)
    print("Expiration :", w.expiration_date)

except:
    print("WHOIS Data Not Available")