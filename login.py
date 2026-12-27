#Login Feature
def login(username, password):
    # Check if the username and password are correct
    if username == "admin" and password == "password123":
        return "Login successful!"
    else:
        return "Invalid username or password."
    elif username == "user" and password == "userpass":
        return "Login successful!"  
def logout():
    return "You have been logged out."  

