# React to Angular Transpiler 

## Objective
The objective is to build a Python script that converts a simple React functional component into an Angular component. The script focuses on extracting JSX from the React component, translating commonly used React patterns into Angular template syntax, and generating Angular-compatible HTML and TypeScript files.

## My Approach
I began by understanding the structural differences between React and Angular components. Since React uses JSX and hooks while Angular follows a class-based architecture with separate templates, I planned a mapping-based conversion strategy suitable for a basic component.

The React component is read as plain text and processed using Python. I used regular expressions to locate the JSX returned by the component and identify commonly used React patterns. These patterns were then transformed into their Angular equivalents, such as converting event bindings, data bindings, and list rendering syntax.

After transforming the JSX, the script generates an Angular HTML template file and a corresponding TypeScript component file using predefined formatting aligned with Angular conventions. This approach keeps the implementation simple while clearly demonstrating the conversion logic.

## Technologies Used
- Python 3
- Regular Expressions for JSX parsing and transformation
- File handling using Python standard libraries

## Notes
- This implementation supports only basic React functional components.
- A regex-based approach was chosen for simplicity and clarity within the scope of an interview task.
- Complex JSX structures, props, and advanced React hooks are not handled.
- With additional time, the solution could be extended using an AST-based parser for more robust conversion.

