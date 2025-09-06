# takint inputs from user
name = input("Enter your name: ")
num_subj = int(input("Enter number of subjects? "))

# looping to collect the scores
subjects = []
for i in range(num_subj):
    name_subj = input(f"Enter name of the subject (i + 1): ")
    score = int(input(f"Enter score of {name_subj}: "))
    subjects.append((name_subj, score))

# generating report as string
report = f"student report for {name}\n"
report += "-" * 30 + "\n"
total = 0


for name_subj, score in subjects:
    report += f"{name_subj}: {score}\n"
    total += score

average = total / num_subj
report += "-" * 30 + "\n"
report += f"Total: {total}\n"
report += f"Average: {average:.2f}\n"   

# saving report as file
filename = f"{name.replace(' ', '_')}_report.txt"
with open(filename, 'w') as f:
    f.write(report)

print(f"Report save to file {filename}")