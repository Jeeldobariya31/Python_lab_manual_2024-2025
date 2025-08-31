
subject1 = float(input("Enter marks for Subject 1: "))
subject2 = float(input("Enter marks for Subject 2: "))
subject3 = float(input("Enter marks for Subject 3: "))
subject4 = float(input("Enter marks for Subject 4: "))
subject5 = float(input("Enter marks for Subject 5: "))
subject6 = float(input("Enter marks for Subject 6: "))
subject7 = float(input("Enter marks for Subject 7: "))

# Calculating total and percentage
total_marks = subject1 + subject2 + subject3 + subject4+ subject5+ subject6+ subject7
percentage = (total_marks / 700) * 100  

# Displaying results
print("Total Marks =", total_marks)
print("Percentage =", percentage, "%")
