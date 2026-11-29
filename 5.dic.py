student = {
    "amit" : 78,
    "rahul" : 35,
    "priya" : 89,
    "sneha" : 65
}

passed = { name:marks for name,marks in student.items() if marks>=40}
print(passed)
