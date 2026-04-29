# Shellingo

Shellingo is an AI-powered terminal that generates and executes OS commands and database queries based on natural language input.

## Features

- Natural language to OS command conversion
- Natural language to MySQL query conversion
- Executes generated commands and shows output
- MySQL database connection support
- Color-coded terminal interface

## Installation

1. Install the required dependencies:

    ```
    pip install -r requirements.txt
    ```

## Usage

1. Run the application:

    ```
    python main.py
    ```

2. Available commands:
   - `hello` — Greet the terminal
   - `os_command <prompt>` — Generate and run an OS command
   - `config_db <username> <password> [host]` — Connect to MySQL
   - `run_query <prompt>` — Generate and run a MySQL query
   - `quit` — Exit the application

## Examples

- OS Command:
  ```
  os_command list all files in current directory
  # runs: ls -l
  ```

- Database Query:
  ```
  run_query get all employees from HR department
  # runs: SELECT * FROM employees WHERE department = 'HR';
  ```

## License

This project is licensed under the MIT License.
