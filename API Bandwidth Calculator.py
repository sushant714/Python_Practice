# 1. API Bandwidth Calculator:
size = int(input("Enter Image Size in MB: "))
users = int(input("Enter Users Number: "))
total_MB = size*users
gb = total_MB/1024
print(f"{gb}GB")