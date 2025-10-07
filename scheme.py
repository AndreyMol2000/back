from datetime import date
from pydantic import BaseModel




class Student(BaseModel):
    id: int
    name : str
    d_date: date



if __name__ == "__main__":
        petr = Student(id = 1 ,
                        name = "Petr" ,
                        B_date = date(year = 2004 , moth = 5 , day = 6)
                        )
        
        print(petr)