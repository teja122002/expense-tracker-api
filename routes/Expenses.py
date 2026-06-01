from flask import Blueprint,jsonify,request
import mysql.connector
import Config
import jwt
expense=Blueprint('expenses',__name__)
#verify token
def verify_token():
    token = request.headers.get('Authorization')
    if not token or not token.startswith("Bearer "):
        return None
    token = token.split(" ")[1]
    if not token:
        return None
    try:
        decoded=jwt.decode(token,Config.SECRET_KEY,algorithms=["HS256"])
        return decoded['user_id']
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None    
    
#Get expenses
@expense.route('/get',methods=['GET'])
def get():
    user_id=verify_token()
    if not user_id:
        return jsonify({"message":"Token is invalid"}),401
    conn=mysql.connector.connect(host=Config.HOST,
                                 user=Config.USER,
                                 password=Config.PASSWORD,
                                 database=Config.DATABASE)
    cursor=conn.cursor()
    cursor.execute("SELECT *FROM expenses where user_id=%s ",(user_id,))
    rows=cursor.fetchall()
    cursor.close()
    conn.close()
    result=[]
    i=0
    while i<len(rows):
        result.append(rows[i])
        i+=1
    return jsonify({"data":result})

#ADD Expenses
@expense.route('/add',methods=['POST'])
def add():
    user_id=verify_token()
    if not user_id:
        return jsonify({"message":"Token is invalid or not found"}),401
    conn=mysql.connector.connect(host=Config.HOST,
                             user=Config.USER,
                             password=Config.PASSWORD,
                             database=Config.DATABASE)
    cursor=conn.cursor()
    data=request.get_json()
    if not data:
        return jsonify({"message":"Please enter the data"}),400
    amount=data.get('amount')
    description=data.get('description')
    category=data.get('category')
    if amount is None or not category:
        return jsonify({'message':'amount and category required'}),400
    try:
        amount=float(amount)
    except:
        return jsonify({'message':'Invalid Amount'}),400
    if amount<=0:
            return jsonify({'message':'Amount should be Above 0'}),400
    cursor.execute("INSERT INTO expenses (user_id,amount,description,category)values(%s,%s,%s,%s)",(user_id,amount,description,category))
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({'message':'Expenses added'}),200
#update data
@expense.route('/update/<int:id>',methods=['PUT'])
def update(id):
    user_id=verify_token()
    if not user_id:
        return jsonify({"message":"Token has not found invalid json"}),401
    data=request.get_json()
    if data==None:
        return jsonify({"message":"Please enter valid input"}),400
    amount=data.get('amount')
    description=data.get('description')
    category=data.get('category')
   
    if not amount:
        return jsonify({"message":"Please enter amount"}),400
    
    if not category:
        return jsonify({"message":"Please enter the category"}),400
    try:
        amount=float(amount)
    except:
        return jsonify({"message":"invalid amount"}),400

    if amount<=0:
        return jsonify({"message":"amount should be greater than 0"}),400
    
    conn=mysql.connector.connect(host=Config.HOST,
                                 user=Config.USER,
                                 password=Config.PASSWORD,
                                 database=Config.DATABASE)
    
    cursor=conn.cursor()
    cursor.execute("update expenses set amount=%s, description=%s,category=%s where id=%s and user_id=%s ",(amount,description,category,id,user_id))
    conn.commit()
    if cursor.rowcount == 0:
        return jsonify({"message": "Expense not found or not yours"}),404

    cursor.close()
    conn.close()

    return jsonify({'message':"User has updated"}),200

#delete 
@expense.route('/delete/expense/<int:id>',methods=['DELETE'])
def delete(id):
    conn=mysql.connector.connect(host=Config.HOST,
                                 user=Config.USER,
                                 password=Config.PASSWORD,
                                 database=Config.DATABASE)
    user_id=verify_token()
    if not user_id:
        conn.close()
        return jsonify({'message':'Token not found invalid json'}),401
    cursor=conn.cursor()
    cursor.execute("delete from expenses where user_id=%s and id=%s",(user_id,id))
    conn.commit()
    if cursor.rowcount==0:
        return jsonify({"message":"Expenses not deleted or not yours"}),404
    cursor.close()
    conn.close()
    return jsonify({"message":"Expenses has deleted"}),200



    
