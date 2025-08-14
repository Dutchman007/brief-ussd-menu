counter = 0
balance = 1000
while counter < 3:
	code = input("Welcome to MTN USSD Menu. Type '*555#' to get started: \n>>>>> ")
	if code == "*555#":
		options = int(input(
		"""MENU:
		1. Buy Airtime.
		2. Buy Data.
		3. Borrow Airtime/Data.
		4. Check balance
		5. Exit. \n>>>>>
		"""))
		
		
		if options == 1:
			airtime = int(input("Enter an amount to buy: Eg 100, 200, 500, 1000 or custom amount: \n>>>>> "))
			if balance - airtime < 0:
				print("Your balance is insufficient for this transaction!")
				break
			if airtime <= 1000:
				balance -= airtime
				print(f"Your purchase of {airtime} airtime is successful, your new balance is now {balance}")

		
		if options == 2:
			data = int(input(
			"""DATA PLANS:
			1. 1GB for #500.
			2. 2GB for #800.
			3. 3GB for #1,000. \n>>>>>
			"""))

			if data == 1:
				if balance - 500 < 0:
					print("Your balance is insufficient for this transaction!")
					break
				else:
					balance -= 500
					print(f"Your data plan of 1GB was successful and your new balance is now {balance}")
			if data == 2:
				if balance - 800 < 0:
					print("Your balance is insufficient for this transaction!")
					break
				else:
					balance -= 800
					print(f"Your data plan of 2GB was successful and your new balance is now {balance}")
			if data == 3:
				if balance - 1000 < 0:
					print("Your balance is insufficient for this transaction!")
					break
				else:
					balance -= 1000
					print(f"Your data plan of 3GB was successful and your new balance is now {balance}")
				

		if options == 3:
			select = int(input(
			"""Borrow Options:
			1. Borrow Airtime.
			2. Borrow Data. \n>>>>>
			"""))
			if select == 1:
				borrow_airtime = int(input("Enter an amount to Borrow: Eg 100, 200, 500, 1000 or custom amount: \n>>>>> "))
				balance -= borrow_airtime
				print(f"You have successfully borrowed {borrow_airtime} and your new balance is now {balance}")
			if select == 2:
				borrow_data = int(input(
				"""DATA BORROWING:
				1. 1GB for #500.
				2. 2GB for #800.
				3. 3GB for #1,000. \n>>>>>
				"""))
				if borrow_data == 1:
					balance -= 500
					print(f"Your loan of 1GB was successful and your new balance is now {balance}")
				if data == 2:
					balance -= 800
					print(f"Your loan of 2GB was successful and your new balance is now {balance}")
				if data == 3:
					balance -= 1000
					print(f"Your loan of 3GB was successful and your new balance is now {balance}")
					break
		
		if options == 4:
			print(f"Your current airtime balance is #{balance}...")
			break
		if options == 5:
			print("exitting the menu....")
			break

		counter += 1
