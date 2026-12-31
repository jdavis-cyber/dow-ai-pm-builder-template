#!/usr/bin/env python3
"""Check a task board against the schema in orchestration/task-schema.md."""
import pathlib, sys


def validate(path):
    import task_board, user_stories
    board = task_board.read_board(pathlib.Path(path))
    problems = task_board.board_problems(board)
    if user_stories.tracked(pathlib.Path(__file__).resolve().parent.parent):
        problems += user_stories.board_problems(task_board.parse_tasks(board))
    for problem in problems:
        print(f"ERROR: {problem}")
    if not problems:
        print(f"task board schema validation passed for {path}")
    return not problems


if __name__ == '__main__':
    # Survive a console that is not UTF-8, e.g. cp1252 on Windows (AI-1151).
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
    sys.dont_write_bytecode = True  # leave no __pycache__ behind in the project
    sys.pycache_prefix = '/dev/null'  # never run cached bytecode; see gatekeeper.py
    import safe_console
    safe_console.make_console_safe()
    sys.exit(0 if validate(sys.argv[1] if len(sys.argv) > 1 else 'orchestration/tasks.md') else 1)
