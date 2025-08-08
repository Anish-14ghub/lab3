def student_profile(**kwargs):
    for key,value in kwargs.items():
        print(f"{key} : {value}")
student_profile(Name="Anish",Age=18,Roll="081BEL014	")
