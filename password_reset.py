import random

print("=== Password Reset System ===")

# Stored user data (simulation)
stored_username = "admin"
stored_password = "admin123"

username = input("Enter your username: ")

if username != stored_username:
    print("❌ User not found")
else:
    print("User verified")

    # Generate reset code
    reset_code = random.randint(1000, 9999)
    print("(Simulation) Reset code sent to registered email")

    # For testing only
    print("DEBUG Reset Code:", reset_code)

    user_code = input("Enter reset code: ")

    if user_code == str(reset_code):
        new_password = input("Enter new password: ")
        stored_password = new_password
        print("✅ Password reset successful")
    else:
        print("❌ Invalid reset code")
