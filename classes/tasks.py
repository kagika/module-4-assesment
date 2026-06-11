import uuid

VALID_STATUSES = ["pending", "in_progress", "complete"]

class Tasks:
    def __init__(self, title, status, assigned_to, project_id, task_id=None):
        self.id = task_id or str(uuid.uuid4())[:8]
        self.title = title
        self.status = status if status in VALID_STATUSES else "pending"
        self.assigned_to = assigned_to   # user ID
        self.project_id = project_id     # project ID this task belongs to
        self.contributors = []           # additional user IDs

    def __str__(self):
        status_icon = {"pending": "○", "in_progress": "◑", "complete": "●"}.get(self.status, "○")
        return f"[{self.id}] {status_icon} {self.title} | Assigned: {self.assigned_to} | Status: {self.status}"

    def mark_complete(self):
        self.status = "complete"

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "status": self.status,
            "assigned_to": self.assigned_to,
            "project_id": self.project_id,
            "contributors": self.contributors
        }

    @staticmethod
    def from_dict(data):
        task = Tasks(
            title=data["title"],
            status=data["status"],
            assigned_to=data["assigned_to"],
            project_id=data["project_id"],
            task_id=data.get("id")
        )
        task.contributors = data.get("contributors", [])
        return task