#6)ONLINE LEARNING PLAT
from abc import ABC,abstractmethod
class course(ABC):
    def __init__(self,course_name,duration):
        self.course_name=course_name
        self.duration=duration
    @abstractmethod
    def course_detail(self):
        pass
class programmingCourse(course):
    def course_detail(self):
        print(f"{self.course_name}-Duration:{self.duration}months-includes coding projects.")
class designcourse(course):
    def course_detail(self):
        print(f"{self.course_name}-Duration:{self.duration} months-includes UI/UX Training.")
class marketingcourse(course):
    def course_detail(self):
        print(f"{self.course_name}-Duration:{self.duration}months-Includes digital marketing.")
courses=[programmingCourse("python programming",6),designcourse("Graphic design",4),marketingcourse("Digital Marketing",3)]
for course in courses:
    course.course_detail()