import argparse
from main import TaskManager

def cli():
    tm = TaskManager()
    parser = argparse.ArgumentParser(
        prog="taskman",
        description="CLI Project Management Tool",
        formatter_class=argparse.RawTextHelpFormatter
    )
    sub = parser.add_subparsers(dest="command", title="commands")

    # USER COMMANDS

    # user add
    p_add_user = sub.add_parser("user-add", help="Add a new user")
    p_add_user.add_argument("--name",  required=True, help="Full name")
    p_add_user.add_argument("--email", required=True, help="Email address")
    p_add_user.set_defaults(func=lambda a: tm.add_user(a.name, a.email))

    # user list
    p_list_users = sub.add_parser("user-list", help="List all users")
    p_list_users.set_defaults(func=lambda a: tm.list_users())

    # user delete
    p_del_user = sub.add_parser("user-delete", help="Delete a user")
    p_del_user.add_argument("--id", required=True, dest="user_id", help="User ID")
    p_del_user.set_defaults(func=lambda a: tm.delete_user(a.user_id))

    
    # PROJECT COMMANDS
    

    # project add
    p_add_proj = sub.add_parser("project-add", help="Add a project to a user")
    p_add_proj.add_argument("--title",       required=True, help="Project title")
    p_add_proj.add_argument("--description", required=True, help="Project description")
    p_add_proj.add_argument("--due-date",    required=True, dest="due_date", help="Due date (YYYY-MM-DD)")
    p_add_proj.add_argument("--owner",       required=True, dest="owner_id", help="Owner user ID")
    p_add_proj.set_defaults(func=lambda a: tm.add_project(a.title, a.description, a.due_date, a.owner_id))

    # project list
    p_list_proj = sub.add_parser("project-list", help="List projects (optionally by user)")
    p_list_proj.add_argument("--owner", dest="owner_id", default=None, help="Filter by owner user ID")
    p_list_proj.set_defaults(func=lambda a: tm.list_projects(a.owner_id))

    # project edit
    p_edit_proj = sub.add_parser("project-edit", help="Edit a project's details")
    p_edit_proj.add_argument("--id",          required=True, dest="project_id", help="Project ID")
    p_edit_proj.add_argument("--title",       default=None, help="New title")
    p_edit_proj.add_argument("--description", default=None, help="New description")
    p_edit_proj.add_argument("--due-date",    default=None, dest="due_date", help="New due date")
    p_edit_proj.set_defaults(func=lambda a: tm.edit_project(a.project_id, a.title, a.description, a.due_date))

    # project add-contributor
    p_contrib_proj = sub.add_parser("project-add-contributor", help="Add a contributor to a project")
    p_contrib_proj.add_argument("--project", required=True, dest="project_id", help="Project ID")
    p_contrib_proj.add_argument("--user",    required=True, dest="user_id",    help="User ID to add")
    p_contrib_proj.set_defaults(func=lambda a: tm.add_contributor_to_project(a.project_id, a.user_id))

    # project delete
    p_del_proj = sub.add_parser("project-delete", help="Delete a project")
    p_del_proj.add_argument("--id", required=True, dest="project_id", help="Project ID")
    p_del_proj.set_defaults(func=lambda a: tm.delete_project(a.project_id))

  
    # TASK COMMANDS
  

    # task add
    p_add_task = sub.add_parser("task-add", help="Add a task to a project")
    p_add_task.add_argument("--title",   required=True, help="Task title")
    p_add_task.add_argument("--project", required=True, dest="project_id", help="Project ID")
    p_add_task.add_argument("--assign",  required=True, dest="assigned_to", help="Assigned user ID")
    p_add_task.add_argument("--status",  default="pending",
                            choices=["pending", "in_progress", "complete"], help="Initial status")
    p_add_task.set_defaults(func=lambda a: tm.add_task(a.title, a.assigned_to, a.project_id, a.status))

    # task list
    p_list_task = sub.add_parser("task-list", help="List tasks (optionally filter by project or user)")
    p_list_task.add_argument("--project", dest="project_id", default=None, help="Filter by project ID")
    p_list_task.add_argument("--user",    dest="assigned_to", default=None, help="Filter by assigned user ID")
    p_list_task.set_defaults(func=lambda a: tm.list_tasks(a.project_id, a.assigned_to))

    # task complete
    p_complete = sub.add_parser("task-complete", help="Mark a task as complete")
    p_complete.add_argument("--id", required=True, dest="task_id", help="Task ID")
    p_complete.set_defaults(func=lambda a: tm.complete_task(a.task_id))

    # task edit
    p_edit_task = sub.add_parser("task-edit", help="Edit a task")
    p_edit_task.add_argument("--id",     required=True, dest="task_id", help="Task ID")
    p_edit_task.add_argument("--title",  default=None, help="New title")
    p_edit_task.add_argument("--status", default=None,
                             choices=["pending", "in_progress", "complete"], help="New status")
    p_edit_task.add_argument("--assign", default=None, dest="assigned_to", help="Reassign to user ID")
    p_edit_task.set_defaults(func=lambda a: tm.edit_task(a.task_id, a.title, a.status, a.assigned_to))

    # task add-contributor
    p_contrib_task = sub.add_parser("task-add-contributor", help="Add a contributor to a task")
    p_contrib_task.add_argument("--task", required=True, dest="task_id", help="Task ID")
    p_contrib_task.add_argument("--user", required=True, dest="user_id", help="User ID to add")
    p_contrib_task.set_defaults(func=lambda a: tm.add_contributor_to_task(a.task_id, a.user_id))

    
    p_del_task = sub.add_parser("task-delete", help="Delete a task")
    p_del_task.add_argument("--id", required=True, dest="task_id", help="Task ID")
    p_del_task.set_defaults(func=lambda a: tm.delete_task(a.task_id))


    args = parser.parse_args()
    if not args.command:
        parser.print_help()
        return
    args.func(args)


if __name__ == "__main__":
    cli()