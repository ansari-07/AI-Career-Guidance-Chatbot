print("AI Career Guidance Agent")
print("Type 'exit' to quit")

while True:
    interest = input("Enter your interest: ").lower()
    if interest == "exit":
        print("Thank you for using the Career Guidance AI Agent!")
        break

    if "electronics" in interest:
        print("Recommended Career: Electronics")
        print("Job Roles: Embedded Engineer, VLSI Engineer")
        print("Skills: Embedded C, DSP, MATLAB")
    else:
        print("No matching career found")
