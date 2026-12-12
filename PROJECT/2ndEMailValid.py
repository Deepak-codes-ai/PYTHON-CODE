email = input("Enter your email address: ")

if len(email) >= 6:

    if email[0].islower() and email[0].isalpha():

        if ("@" in email) and (email.count("@") == 1):

            if (email[-4] == ".") ^ (email[-3] == "."):

                for i in email:
                    if i.isspace():
                        print("Email must not contain any spaces")
                        break

                    elif i.isupper():
                        print("Capital letters are not allowed")
                        break

                    elif i.islower() or i.isdigit() or i in ["@", ".", "_", "-"]:
                        continue

                    else:
                        print("Email contains an invalid character")
                        break

                else:
                    print("Email is valid")

            else:
                print("Email must contain a '.' at the correct position")
        else:
            print("Email must contain exactly one '@' symbol")
    else:
        print("Email must start with a lowercase alphabet")
else:
    print("Email length must be at least 6 characters")
