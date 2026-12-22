class NameTooShortError(Exception):
    pass
class MustContainAtSymbolError(Exception):
    pass
class InvalidDomainError(Exception):
    pass

valid_domains = ["com", "bg", "org", "net"]

while True:
    email = input()
    if email == 'End':
        break

    if "@" not in email:
        raise MustContainAtSymbolError("Email must contain @")

    mail = email.split('@')[0]
    if len(mail) <= 4:
        raise NameTooShortError("Name must be more than 4 characters")

    domain = (email.split('@')[1]).split('.')[-1]
    if domain not in valid_domains:
        raise InvalidDomainError("Domain must be one of the following: .com, .bg, .org, .net")

    print("Email is valid")