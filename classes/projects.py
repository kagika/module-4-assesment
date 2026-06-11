class Projects:
    def __init__(self,title,description,due_date):
        self.title = title
        self.description = description
        self.due_date = due_date
    def display(self):
        print(
            f"{self.title} , {self.description} , {self.due_date}"
        )
    def to_dict(self):
        return {
            "title":self.title,
            "description":self.description,
            "due_date":self.due_date
        }
        
    @staticmethod
    def from_dict(data):
        return Projects(
            data["title"],
            data["description"],
            data["due_date  "]
            
        )        
        