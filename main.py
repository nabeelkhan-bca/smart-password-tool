from password_utils import check_strength, generate_password

def line():
    print("=" * 45)

def main():
    while True:
        line()
        print("🔐  SMART PASSWORD TOOL  🔐")
        print("      Secure • Simple • Fast")
        line()

        print("1️⃣  Check Password Strength")
        print("2️⃣  Generate Strong Password")
        print("3️⃣  Exit")
        line()

        choice = input("👉 Choose an option (1/2/3): ")
        line()

        if choice == "1":
            pwd = input("🔑 Enter password: ")
            strength = check_strength(pwd)

            line()
            print(f"📊 Password Strength : {strength}")
            line()

            if strength == "WEAK":
                print("⚠️  Weak password detected!")
                print("✅ Suggested Strong Password:")
                print(f"👉 {generate_password()}")

        elif choice == "2":
            try:
                length = int(input("📏 Enter password length: "))
                line()
                print("🔐 Generated Strong Password:")
                print(f"👉 {generate_password(length)}")
            except ValueError:
                print("❌ Please enter a valid number")

        elif choice == "3":
            print("👋 Thanks for using Smart Password Tool")
            break

        else:
            print("❌ Invalid choice")

        line()
        input("🔁 Press Enter to continue...")

if __name__ == "__main__":
    main()