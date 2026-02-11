import bcrypt

# Test password verification
stored_hash = '$2b$12$frua0MQThawYiE6sEtZ2weQQ9ocrMvZgpzntpg295e.DBCrIkfqtW'
test_password = 'password123'

print(f"Stored hash: {stored_hash}")
print(f"Test password: {test_password}")

# Verify the password
is_valid = bcrypt.checkpw(test_password.encode('utf-8'), stored_hash.encode('utf-8'))
print(f"Password verification result: {is_valid}")

# Let's also try with 'password' (without numbers)
test_password2 = 'password'
is_valid2 = bcrypt.checkpw(test_password2.encode('utf-8'), stored_hash.encode('utf-8'))
print(f"Password verification result for 'password': {is_valid2}")

# Let's try with 'password' (without numbers) but truncated to 72 chars as per the auth utils
truncated_password = test_password2.encode("utf-8")[:72]
is_valid3 = bcrypt.checkpw(truncated_password, stored_hash.encode('utf-8'))
print(f"Truncated password verification result for 'password': {is_valid3}")

# And with the original password truncated
truncated_password_orig = test_password.encode("utf-8")[:72]
is_valid4 = bcrypt.checkpw(truncated_password_orig, stored_hash.encode('utf-8'))
print(f"Truncated password verification result for 'password123': {is_valid4}")