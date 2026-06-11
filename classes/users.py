import uuid

class Users:
    def __init__(self, name, email, user_id=None):
        self.id = user_id or str(uuid.uuid4())[:8]
        self.name = name
        self.email = email
        self.projects = []  # list of project IDs owned by this user

    def __str__(self):
        return f"[{self.id}] {self.name} | {self.email}"

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "projects": self.projects
        }

    @staticmethod
    def from_dict(data):
        user = Users(
            name=data["name"],
            email=data["email"],
            user_id=data.get("id")
        )
        user.projects = data.get("projects", [])
        return user