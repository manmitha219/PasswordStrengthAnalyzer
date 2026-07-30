import os

print("========== Phishing Email Detection ==========")
print("1. Train Model")
print("2. Detect Email")

choice = input("Enter your choice (1/2): ")

if choice == "1":
    os.system("python train_model.py")
elif choice == "2":
    os.system("python predict.py")
else:
    print("Invalid Choice")