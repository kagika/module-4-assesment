from classes.projects import Projects
from classes.users import Users
from classes.tasks import Tasks
import os
import json

DATA_FOLDER = "data"
USER_JSON   = "user.json"
PROJECT_JSON = "project.json"
TASK_JSON   = "tasks.json"


class TaskManager:

    def __init__(self):
        self.users    = []
        self.projects = []
        self.tasks    = []
        self.load()

    # ──────────────────────────────────────────────
    # HELPERS
    # ──────────────────────────────────────────────

    def _path(self, filename):
        return os.path.join(DATA_FOLDER, filename)

    def _load_json(self, filename):
        path = self._path(filename)
        if not os.path.exists(path):
            return []
        try:
            with open(path, "r") as f:
                data = json.load(f)
                return data if isinstance(data, list) else []
        except Exception as e:
            print(f"Could not load {filename}: {e}")
            return []

    def _save_json(self, filename, data):
        os.makedirs(DATA_FOLDER, exist_ok=True)
        try:
            with open(self._path(filename), "w") as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            print(f"Could not save {filename}: {e}")

    def _find_user(self, user_id):
        return next((u for u in self.users if u["id"] == user_id), None)

    def _find_project(self, project_id):
        return next((p for p in self.projects if p["id"] == project_id), None)

    def _find_task(self, task_id):
        return next((t for t in self.tasks if t["id"] == task_id), None)



    def load(self):
        self.users    = self._load_json(USER_JSON)
        self.projects = self._load_json(PROJECT_JSON)
        self.tasks    = self._load_json(TASK_JSON)

    def save(self):
        self._save_json(USER_JSON,    self.users)
        self._save_json(PROJECT_JSON, self.projects)
        self._save_json(TASK_JSON,    self.tasks)

 

    def add_user(self, name, email):
        if not name or not isinstance(name, str):
            print("Error: a valid name (string) must be provided.")
            return
        if not email or "@" not in email or "." not in email:
            print("Error: a valid email must be provided.")
            return
        # duplicate email check
        if any(u["email"] == email for u in self.users):
            print(f"Error: a user with email '{email}' already exists.")
            return

        user = Users(name, email)
        self.users.append(user.to_dict())
        self.save()
        print(f" User added  → {user}")

    def list_users(self):
        if not self.users:
            print("No users found.")
            return
        print("\n── Users ──────────────────────────────")
        for u in self.users:
            projects_count = len(u.get("projects", []))
            print(f"  [{u['id']}] {u['name']} | {u['email']} | Projects: {projects_count}")
        print()

    def delete_user(self, user_id):
        user = self._find_user(user_id)
        if not user:
            print(f"Error: user '{user_id}' not found.")
            return
        self.users = [u for u in self.users if u["id"] != user_id]
        # cascade: remove their projects and tasks
        project_ids = [p["id"] for p in self.projects if p["owner_id"] == user_id]
        self.projects = [p for p in self.projects if p["owner_id"] != user_id]
        self.tasks    = [t for t in self.tasks if t["project_id"] not in project_ids]
        self.save()
        print(f"✓ User '{user['name']}' and all associated data deleted.")

    # ──────────────────────────────────────────────
    # PROJECT METHODS
    # ──────────────────────────────────────────────

    def add_project(self, title, description, due_date, owner_id):
        owner = self._find_user(owner_id)
        if not owner:
            print(f"Error: user '{owner_id}' not found. Create the user first.")
            return
        if not title:
            print("Error: project title is required.")
            return

        project = Projects(title, description, due_date, owner_id)
        self.projects.append(project.to_dict())

        # link project ID to the owner's project list
        owner.setdefault("projects", []).append(project.id)

        self.save()
        print(f" Project added → {project}")

    def list_projects(self, owner_id=None):
        projects = self.projects
        if owner_id:
            projects = [p for p in projects if p["owner_id"] == owner_id]
        if not projects:
            print("No projects found.")
            return
        print("\n── Projects ────────────────────────────")
        for p in projects:
            owner = self._find_user(p["owner_id"])
            owner_name = owner["name"] if owner else p["owner_id"]
            task_count = len(p.get("tasks", []))
            contrib_count = len(p.get("contributors", []))
            print(f"  [{p['id']}] {p['title']}")
            print(f"         Owner: {owner_name} | Due: {p['due_date']} | Tasks: {task_count} | Contributors: {contrib_count}")
            print(f"         {p['description']}")
        print()

    def edit_project(self, project_id, title=None, description=None, due_date=None):
        project = self._find_project(project_id)
        if not project:
            print(f"Error: project '{project_id}' not found.")
            return
        if title:       project["title"]       = title
        if description: project["description"] = description
        if due_date:    project["due_date"]     = due_date
        self.save()
        print(f" Project '{project_id}' updated.")

    def add_contributor_to_project(self, project_id, user_id):
        project = self._find_project(project_id)
        if not project:
            print(f"Error: project '{project_id}' not found.")
            return
        user = self._find_user(user_id)
        if not user:
            print(f"Error: user '{user_id}' not found.")
            return
        if user_id in project.get("contributors", []):
            print(f"'{user['name']}' is already a contributor on this project.")
            return
        project.setdefault("contributors", []).append(user_id)
        self.save()
        print(f" '{user['name']}' added as a contributor to project '{project['title']}'.")

    def delete_project(self, project_id):
        project = self._find_project(project_id)
        if not project:
            print(f"Error: project '{project_id}' not found.")
            return
        self.projects = [p for p in self.projects if p["id"] != project_id]
        self.tasks    = [t for t in self.tasks if t["project_id"] != project_id]
        # remove from owner's project list
        owner = self._find_user(project["owner_id"])
        if owner and project_id in owner.get("projects", []):
            owner["projects"].remove(project_id)
        self.save()
        print(f" Project '{project['title']}' and its tasks deleted.")

   

    def add_task(self, title, assigned_to, project_id, status="pending"):
        project = self._find_project(project_id)
        if not project:
            print(f"Error: project '{project_id}' not found.")
            return
        user = self._find_user(assigned_to)
        if not user:
            print(f"Error: user '{assigned_to}' not found.")
            return

        task = Tasks(title, status, assigned_to, project_id)
        self.tasks.append(task.to_dict())

        # link task ID to the project
        project.setdefault("tasks", []).append(task.id)

        self.save()
        print(f" Task added → {task}")

    def list_tasks(self, project_id=None, assigned_to=None):
        tasks = self.tasks
        if project_id:   tasks = [t for t in tasks if t["project_id"] == project_id]
        if assigned_to:  tasks = [t for t in tasks if t["assigned_to"] == assigned_to]
        if not tasks:
            print("No tasks found.")
            return
        status_icon = {"pending": "○", "in_progress": "◑", "complete": "●"}
        print("\n── Tasks ───────────────────────────────")
        for t in tasks:
            icon = status_icon.get(t["status"], "○")
            user = self._find_user(t["assigned_to"])
            user_name = user["name"] if user else t["assigned_to"]
            project = self._find_project(t["project_id"])
            project_name = project["title"] if project else t["project_id"]
            print(f"  [{t['id']}] {icon} {t['title']}")
            print(f"         Assigned to: {user_name} | Project: {project_name} | Status: {t['status']}")
        print()

    def complete_task(self, task_id):
        task = self._find_task(task_id)
        if not task:
            print(f"Error: task '{task_id}' not found.")
            return
        task["status"] = "complete"
        self.save()
        print(f" Task '{task['title']}' marked as complete.")

    def edit_task(self, task_id, title=None, status=None, assigned_to=None):
        task = self._find_task(task_id)
        if not task:
            print(f"Error: task '{task_id}' not found.")
            return
        if title:       task["title"]       = title
        if status:      task["status"]      = status
        if assigned_to:
            user = self._find_user(assigned_to)
            if not user:
                print(f"Error: user '{assigned_to}' not found.")
                return
            task["assigned_to"] = assigned_to
        self.save()
        print(f" Task '{task_id}' updated.")

    def add_contributor_to_task(self, task_id, user_id):
        task = self._find_task(task_id)
        if not task:
            print(f"Error: task '{task_id}' not found.")
            return
        user = self._find_user(user_id)
        if not user:
            print(f"Error: user '{user_id}' not found.")
            return
        if user_id in task.get("contributors", []):
            print(f"'{user['name']}' is already a contributor on this task.")
            return
        task.setdefault("contributors", []).append(user_id)
        self.save()
        print(f" '{user['name']}' added as contributor to task '{task['title']}'.")

    def delete_task(self, task_id):
        task = self._find_task(task_id)
        if not task:
            print(f"Error: task '{task_id}' not found.")
            return
        self.tasks = [t for t in self.tasks if t["id"] != task_id]
        # remove from project's task list
        project = self._find_project(task["project_id"])
        if project and task_id in project.get("tasks", []):
            project["tasks"].remove(task_id)
        self.save()
        print(f" Task '{task['title']}' deleted.")