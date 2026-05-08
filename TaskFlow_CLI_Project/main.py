import argparse
from taskflow.manager import TaskManager

def main():
    manager = TaskManager()
    parser = argparse.ArgumentParser(description="TaskFlow CLI - Manage your daily work.")
    subparsers = parser.add_subparsers(dest="command")

    add_p = subparsers.add_parser("add", help="Add a new task")
    add_p.add_argument("title", help="Task title")
    add_p.add_argument("--desc", default="", help="Description")
    add_p.add_argument("--cat", default="General", help="Category")
    add_p.add_argument("--pri", choices=["Low", "Medium", "High"], default="Medium", help="Priority")

    list_p = subparsers.add_parser("list", help="List all tasks")
    list_p.add_argument("--done", action="store_true", help="Show only completed tasks")

    comp_p = subparsers.add_parser("done", help="Mark task as complete")
    comp_p.add_argument("id", type=int, help="Task ID")

    args = parser.parse_args()

    if args.command == "add":
        manager.add_task(args.title, args.desc, args.cat, args.pri, None)
    elif args.command == "list":
        manager.list_tasks(filter_status=True if args.done else None)
    elif args.command == "done":
        manager.mark_completed(args.id)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
