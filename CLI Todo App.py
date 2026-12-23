
import click
import os

FILE_NAME = "./todo.txt"


def load_tasks():
    """Load tasks from todo.txt."""
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w") as f:
            f.write("0\n")

    with open(FILE_NAME, "r") as f:
        content = f.readlines()

    latest = int(content[0].strip()) if content else 0
    tasks = {}

    for line in content[1:]:
        line = line.strip()

        if "```" in line:
            task_id, task_name = line.split("```", 1)
            tasks[task_id] = task_name

    return latest, tasks


def save_tasks(latest, tasks):
    """Save current tasks to todo.txt."""
    with open(FILE_NAME, "w") as f:
        f.write(str(latest) + "\n")

        for task_id, task_name in tasks.items():
            f.write(f"{task_id}```{task_name}\n")


@click.group()
@click.pass_context
def todo(ctx):
    """Simple CLI Todo App."""
    ctx.ensure_object(dict)

    latest, tasks = load_tasks()

    ctx.obj["LATEST"] = latest
    ctx.obj["TASKS"] = tasks


@todo.command()
@click.pass_context
def tasks(ctx):
    """Display all tasks."""

    if ctx.obj["TASKS"]:
        click.echo("\nYOUR TASKS")
        click.echo("**********")

        for task_id, task in ctx.obj["TASKS"].items():
            click.echo(f"• {task} (ID: {task_id})")

        click.echo()

    else:
        click.echo("No tasks yet! Use ADD to add one.")


@todo.command()
@click.pass_context
@click.option(
    "--add_task",
    prompt="Enter task to add",
    help="Task description"
)
def add(ctx, add_task):
    """Add a new task."""

    if add_task.strip():

        ctx.obj["LATEST"] += 1

        task_id = str(ctx.obj["LATEST"])

        ctx.obj["TASKS"][task_id] = add_task.strip()

        save_tasks(ctx.obj["LATEST"], ctx.obj["TASKS"])

        click.echo(
            f'Added task "{add_task}" with ID {task_id}'
        )

    else:
        click.echo("Error: Task cannot be empty.")


@todo.command()
@click.pass_context
@click.option(
    "--fin_taskid",
    prompt="Enter ID of task to finish",
    type=int,
    help="ID of the completed task"
)
def done(ctx, fin_taskid):
    """Delete a completed task by ID."""

    task_id = str(fin_taskid)

    if task_id in ctx.obj["TASKS"]:

        task = ctx.obj["TASKS"].pop(task_id)

        save_tasks(ctx.obj["LATEST"], ctx.obj["TASKS"])

        click.echo(
            f'Finished and removed task "{task}" with ID {task_id}'
        )

    else:
        click.echo(
            f"Error: No task with ID {fin_taskid}"
        )


if __name__ == "__main__":
    todo()
