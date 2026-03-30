import os
import sys

project_slug = "{{ cookiecutter.project_slug }}"
project_author_name = "{{ cookiecutter.project_author_name }}".strip()

ERROR_COLOR = "\x1b[31m"
MESSAGE_COLOR = "\x1b[34m"
RESET_ALL = "\x1b[0m"

if project_slug.startswith("x"):
    print(f"{ERROR_COLOR}ERROR: {project_slug=} is not valid name fot this template.{RESET_ALL}")

    sys.exit(1)

if not project_author_name or project_author_name.lower() == "none":
    print(f"{ERROR_COLOR}ERROR: {project_author_name=} empty file, try it again.{RESET_ALL}")

    sys.exit(2)

print(f"{MESSAGE_COLOR}Let's do it! You're going to create something awesome keep going")
print(f"Creating project at { os.getcwd() }{RESET_ALL}")
print(f"DEBUG: '{project_author_name}'")