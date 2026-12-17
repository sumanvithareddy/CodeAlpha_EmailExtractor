import re

print("===== EMAIL EXTRACTOR =====")

# Read the input file
with open("emails.txt", "r") as file:
    text = file.read()

# Extract email addresses
emails = re.findall(
    r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}',
    text
)

# Remove duplicate emails
emails = sorted(set(emails))

# Save extracted emails
with open("extracted_emails.txt", "w") as file:
    for email in emails:
        file.write(email + "\n")

# Display results
print("\nExtracted Email Addresses:")

for email in emails:
    print(email)

print("\nTotal emails found:", len(emails))
print("Results saved in extracted_emails.txt")
