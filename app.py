from flask import Flask
from routes.auth import auth
from routes.Expenses import expense
app=Flask(__name__)
app.register_blueprint(auth)
app.register_blueprint(expense)
if __name__=="__main__":
    app.run(debug=True)