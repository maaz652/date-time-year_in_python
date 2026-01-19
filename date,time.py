from datetime import date , time , datetime

#calling the today
#function of date class
today = date.today()
now = datetime.now()

print("today's date is:", today)
print("current date and time is:", now)

#printing date's components
print("\ndate components" , today.year , today.month , today.day)