# TODO-APP

A simple command-line To-Do application built using Python to manage daily tasks.

## Features

- Add new tasks.
- View all your tasks.
- Mark tasks as completed.
- Delete tasks.
- Save tasks automatically so they are available the next time you run the application.
- Handle invalid inputs and empty task titles.

## Technologies Used

- Python
- JSON for storing tasks.

## Project Structure

```text
TODO-APP/
│
├── Todo.py
├── tasks.json
└── README.md
```

## How to Run

1. Clone this repository:

```bash
git clone https://github.com/JeevanKumar025/TODO-APP.git
```

2. Open the project folder:

```bash
cd TODO-APP
```

3. Run the application:

```bash
python Todo.py
```

## How It Works

When you run the application, a menu appears with five options:

1. Add a task
2. View tasks
3. Mark a task as done
4. Delete a task
5. Quit

Tasks are stored in a local `tasks.json` file. The application automatically saves changes whenever you add, complete, or delete a task.

## Author

Jeevan Kumar

[GitHub Profile](https://github.com/JeevanKumar025)
