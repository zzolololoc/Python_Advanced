"""
Напишите GET-эндпоинт /ps, который принимает на вход аргументы командной строки,
а возвращает результат работы команды ps с этими аргументами.
Входные значения эндпоинт должен принимать в виде списка через аргумент arg.

Например, для исполнения команды ps aux запрос будет следующим:

/ps?arg=a&arg=u&arg=x
"""

from flask import Flask, request
import subprocess
import shlex

app = Flask(__name__)

@app.route("/ps", methods=["GET"])
def ps() -> str:
    args: list[str] = request.args.getlist("arg")

    safe_args = [shlex.quote(arg) for arg in args]

    cmd = ["ps"] + safe_args

    result = subprocess.run(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )

    output = result.stdout if result.stdout else result.stderr
    return f"<pre>{output}</pre>"


if __name__ == "__main__":
    app.run(debug=True)
