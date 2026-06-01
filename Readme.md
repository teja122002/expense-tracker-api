# Expense Tracker API

A REST API built using Flask, MySQL, JWT Authentication, and bcrypt.

## Features

- User Registration
- User Login
- Password Hashing with bcrypt
- JWT Authentication
- Add Expense
- Get Expenses
- Update Expense
- Delete Expense
- User-specific Expense Protection
- Input Validation
- Proper HTTP Status Codes

## Tech Stack

- Python
- Flask
- MySQL
- JWT
- bcrypt

## Database Tables

-Users

-Expenses

### Users

- id
- user_name
- password

### Expenses

- id
- user_id
- amount
- description
- category
- expense_date

## API Endpoints

### Authentication

POST /register

POST /login

### Expenses

GET /get

POST /add

PUT /update/<id>

DELETE /delete/expense/<id>

## Setup

1. Clone repository

2. Install dependencies

pip install flask mysql-connector-python pyjwt bcrypt

3. Create Config.py from Config_example.py

4. Run application

python app.py

## Author

Vamshi Teja