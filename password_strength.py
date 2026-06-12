#This program checks the strength of a password and provides suggestions for improvement.
print("Welcome to BLS services")
print("Please enter a user name and password.")

#This prompts the user to enter a username and password
#then checks the strength of the password based on certain criterias
username = input("Please enter your username: ")

strength = False

while strength == False:
     password = input("\nPlease enter your password: ")
     suggestions = []

     has_uppercase = False
     has_lowercase = False
     has_digits = False
   
     for char in password:
        
            if char.isupper():
                has_uppercase = True
            
            if char.islower():
                has_lowercase = True

            if char.isdigit():
                has_digits = True
        
     point = 0
    
     if len(password) >= 8:
            point += 1
     else:
        suggestions.append("Password has to be atleast 8 characters")
     
     if has_uppercase:
                point += 1
     else:           
            suggestions.append("There should be atleast 1 uppercase letter")
                            
     if has_lowercase:
               point += 1
     else:          
        suggestions.append("There should be atleast 1 lowercase letter")
                        
     if has_digits:
            point += 1
     else:           
        suggestions.append("There should be atleast 1 digit")

     for suggestion in suggestions:
      print(suggestion)

     if 0 <= point <= 2:
      print("strength: Weak")
           
     elif point == 3:
      print("Strength: Medium")
           
     else:
      strength = True
      print("All requirements met, you can proceed to login.")

#After the sign up has be successful, 
#the user will be asked if he or she wants to login, and prompts them to inputs the details he just used to login to the system

while True: 
      login = input("\nDo you want to login now? (yes/no): ").lower() 
      if login == "yes":

            username1 = input("\nPlease enter your username to login: ")
            password1 = input("Please enter your password to login: ")

            if username1 == username and password1 == password:
                  print("Login successful, welcome to BLS services.")
                  break

            else:
                  print("Login failed, please check your username and password and try again.")
      elif login == "no":
            print("Thank you for using BLS services, see you next time.")
            break
      else:
            print("Invalid input, please enter 'yes' to login or 'no' to exit.")
