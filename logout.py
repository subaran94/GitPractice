def logout():
    """
    Logs out the current user by clearing their session data.
    """
    # Clear the user's session data
    session.clear()
    
    # Redirect to the login page or home page after logout
    return redirect(url_for('login'))       
