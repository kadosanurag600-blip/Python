names = ["John", "Emma", "Alex"]
domains = ["gmail.com", "yahoo.com", "outlook.com"]

emails = []

for i in range(len(names)):
    emails.append(names[i] + "@" + domains[i])

print(emails)