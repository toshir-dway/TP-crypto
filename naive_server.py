import flask
import pandas as pd
import time

app = flask.Flask(__name__)

@app.route('/validate_password', methods=['POST'])
def dummy_validate_password():
    password = "my_secure_password123"
    user_input = flask.request.json.get('user_input')
    list_pswd = list(password)
    list_user = list(user_input)
    for i in range(0, len(list_pswd) - 1):
        time.sleep(0.05)
        if list_pswd[i] == list_user[i]:
            continue
        else:
            return "False"
    return "True"
if __name__ == '__main__':
    app.run(debug=True)
