driving = input('Do you ever drive in the past?')
if driving != 'Yes' and driving != 'No':
	print('You can only input Yes/No')
	raise SystemExit
age = input('How old are you?')
age = int(age)

if driving == 'Yes':
	if age >= 18:
		print('Pass')
	else:
		print('Fail')
elif driving == 'No':
	if age >= 18:
		print('Please go to have driving test')
	else:
		print("You can't have the driving test")