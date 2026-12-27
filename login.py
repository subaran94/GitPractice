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
def reset_password(username, old_password, new_password):
    # Check if the username and old password are correct
    if username == "admin" and old_password == "password123":
        # Update the password to the new password
        return "Password reset successful!"
    elif username == "user" and old_password == "userpass":
        return "Password reset successful!"
    else:
        return "Invalid username or password."
def forgot_password(username):
    # Check if the username exists
    if username == "admin" or username == "user":
        return "Password reset link has been sent to your email."
    else:
        return "Username not found."


