from dataclasses import dataclass

#this dataclass represents a student with basic information
@dataclass
class Student:
    #student's info
    name: str
    school_id: str
    gpa: float

def main():
    #create first student object
    abir = Student(name="abir", school_id="kdjub", gpa=3.5)

    #print individual fields
    print(abir.name)
    print(abir.school_id)
    print(abir.gpa)

    #print full student object (uses dataclass __str__)
    print(abir)

    #create second student object
    renda = Student(name="renda", school_id="xyxyx", gpa=2.9)

    #print individual fields
    print(renda.name)
    print(renda.school_id)
    print(renda.gpa)

    #print full student object
    print(renda)


#run main only when this file is executed directly
if __name__ == "__main__":
    main()

#dataclasses automatically generate __init__ and __str__ methods
#traditional classes require writing these methods manually
