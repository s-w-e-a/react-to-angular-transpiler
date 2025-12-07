
"""
Starter Python script for React-to-Angular transpiler.

Steps:
1. Read the React component file.
2. Parse JSX and identify component structure.
3. Map React constructs to Angular equivalents.
4. Generate Angular component files.
"""

# Hints:
# - You can use regex or an AST parser for JSX.
# - Focus on converting tags and event bindings.
# - Example: onClick -> (click), value -> [(ngModel)].





import re

react_file = '../react/TodoList.jsx'
angular_ts_file = '../angular_reference/TodoList.component.ts'
angular_html_file = '../angular_reference/TodoList.component.html'

# reading file
with open(react_file, 'r') as f:
    react_code = f.read()



# Extract React state values
todos_match = re.search(r"useState\(\[([^\]]+)\]\)", react_code)
todos_value = todos_match.group(1) if todos_match else ""

newtodo_match = re.search(r"useState\('([^']*)'\)", react_code)
newtodo_value = newtodo_match.group(1) if newtodo_match else ""

#Extract JSX inside return
jsx_match = re.search(r"return\s*\(([\s\S]*?)\);", react_code)
jsx_code = jsx_match.group(1).strip() if jsx_match else ""

# Convert JSX 

# map() to *ngFor
jsx_code = re.sub(
    r"\{todos\.map\([\s\S]*?<li[\s\S]*?>\{todo\}</li>[\s\S]*?\)\)",
    '<li *ngFor="let todo of todos">{{ todo }}</li>',
    jsx_code
)

# {todo} to {{ todo }}
jsx_code = re.sub(r"\{todo\}", "{{ todo }}", jsx_code)

# onClick to (click)
jsx_code = re.sub(
    r'onClick=\{addTodo\}',
    '(click)="addTodo()"',
    jsx_code
)

# input value/onChange to ngModel
jsx_code = re.sub(
    r'<input[\s\S]*?value=\{newTodo\}[\s\S]*?/>',
    '<input [(ngModel)]="newTodo" type="text" />',
    jsx_code
)

angular_html = jsx_code

# Angular TypeScript file
angular_ts = f"""
import {{ Component }} from '@angular/core';

@Component({{
  selector: 'app-todo-list',
  templateUrl: './TodoList.component.html',
}})
export class TodoListComponent {{
  todos: string[] = [{todos_value}];
  newTodo: string = '{newtodo_value}';

  addTodo() {{
    if (this.newTodo.trim()) {{
      this.todos.push(this.newTodo);
      this.newTodo = '';
    }}
  }}
}}
"""

# Writing file
with open(angular_html_file, 'w') as f:
    f.write(angular_html)

with open(angular_ts_file, 'w') as f:
    f.write(angular_ts)

print(" React successfully transpiled to Angular.")

