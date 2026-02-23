# Import FastAPI class to create API application
from fastapi import FastAPI

# Import pymysql to connect Python with MySQL database
import pymysql


# Create FastAPI app instance
app = FastAPI()


# Function to create and return database connection
def get_connection():
    return pymysql.connect(
        host="localhost",      # Database server address (localhost means your own PC)
        user="username",       # MySQL username (replace with your real username)
        password="password",   # MySQL password (replace with your real password)
        database="testdb"      # Database name you want to connect
    )


# Create POST API endpoint
# When user hits POST /users/ this function will run
@app.post("/users/")
def create_user(name: str, email: str):
    
    # Call function to establish database connection
    connection = get_connection()
    
    # Create a cursor object
    # Cursor is used to execute SQL queries
    cursor = connection.cursor()

    # SQL query to insert data into users table
    # %s is placeholder to prevent SQL injection
    query = "INSERT INTO users (name, email) VALUES (%s, %s)"
    
    # Execute query and pass actual values safely
    cursor.execute(query, (name, email))

    # Save changes permanently in database
    # Without commit(), data will not be stored
    connection.commit()

    # Close cursor to free resources
    cursor.close()
    
    # Close database connection
    connection.close()

    # Return response to client
    return {"message": "User created successfully"}