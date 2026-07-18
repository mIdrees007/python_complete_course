#class method: ALlow operations related to the class itself
#take cls as the first parameter ,which represents the class itself



#INSTANCE METHODl: BEST for operations on instance of the class objects
#STATIC MEHTOD: BEST for utility functions that do not need access to data
#CLASS METHOD: BEST FOR CLASS DATA OR REQUIRE ACCESS TO THE CLASS ITSELF


class Students:
    count = 0
    total_gpa= 0
    def __init__(self, name, gpa):
        self.name = name 
        self.gpa = gpa
        Students.count += 1
        Students.total_gpa += 1
    #instance method, self, currently method working
    def get_inf(self):
        print(f"{self.name} {self.gpa}")
    
    #class methoid 
    @classmethod
    def get_count(cls):
        return f"Total number of students :{cls.count}"
    @classmethod
    def get_average_gpa(cls):

        if cls.count == 0:
            return 0
        
        else:
            return f"Average gpa: {cls.total_gpa/cls.count:.2f}"


    
student1 = Students("Muhammad Idrees", 3.06)
student2 = Students("Muhammad Adeel", 2.93)
student2 = Students("Muhammad Mujeeb", 3.93)
print(Students.get_count())
print(Students.get_average_gpa())