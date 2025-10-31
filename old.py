from fastmcp import FastMCP
import mysql.connector
import json

app = FastMCP("MySQL-CRUD-MCP")

# Configure MySQL connection
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="rahulshettyacademy"
    )

# ================ CUSTOMERS CRUD OPERATIONS ================

@app.tool()
def create_customer(name: str, email: str, phone: str = "", address: str = ""):
    """
    Create a new customer.
    
    Args:
        name: Customer name
        email: Customer email
        phone: Customer phone (optional)
        address: Customer address (optional)
    
    Example: create_customer("John Doe", "john@example.com", "555-1234", "123 Main St")
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        query = "INSERT INTO Customers (name, email, phone, address) VALUES (%s, %s, %s, %s)"
        cursor.execute(query, (name, email, phone, address))
        conn.commit()
        
        result = {
            "success": True,
            "message": "Customer created successfully",
            "customer_id": cursor.lastrowid
        }
        
    except Exception as e:
        result = {"success": False, "error": str(e)}
    finally:
        cursor.close()
        conn.close()
    
    return result

@app.tool()
def get_all_customers(limit: int = 100):
    """
    Get all customers.
    
    Args:
        limit: Maximum number of customers to return (default: 100)
    
    Example: get_all_customers(10)
    """
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    
    try:
        query = "SELECT * FROM Customers LIMIT %s"
        cursor.execute(query, (limit,))
        
        result = {
            "success": True,
            "customers": cursor.fetchall(),
            "count": cursor.rowcount
        }
        
    except Exception as e:
        result = {"success": False, "error": str(e)}
    finally:
        cursor.close()
        conn.close()
    
    return result

@app.tool()
def get_customer_by_id(customer_id: int):
    """
    Get a specific customer by ID.
    
    Args:
        customer_id: Customer ID to find
    
    Example: get_customer_by_id(123)
    """
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    
    try:
        query = "SELECT * FROM Customers WHERE id = %s"
        cursor.execute(query, (customer_id,))
        customer = cursor.fetchone()
        
        result = {
            "success": True,
            "customer": customer,
            "found": customer is not None
        }
        
    except Exception as e:
        result = {"success": False, "error": str(e)}
    finally:
        cursor.close()
        conn.close()
    
    return result

@app.tool()
def update_customer(customer_id: int, name: str = None, email: str = None, phone: str = None, address: str = None):
    """
    Update an existing customer.
    
    Args:
        customer_id: Customer ID to update
        name: New name (optional)
        email: New email (optional)
        phone: New phone (optional)
        address: New address (optional)
    
    Example: update_customer(123, name="John Smith", email="johnsmith@email.com")
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        # Build dynamic update query
        updates = []
        values = []
        
        if name is not None:
            updates.append("name = %s")
            values.append(name)
        if email is not None:
            updates.append("email = %s")
            values.append(email)
        if phone is not None:
            updates.append("phone = %s")
            values.append(phone)
        if address is not None:
            updates.append("address = %s")
            values.append(address)
        
        if not updates:
            return {"success": False, "error": "No fields to update"}
        
        values.append(customer_id)
        query = f"UPDATE Customers SET {', '.join(updates)} WHERE id = %s"
        cursor.execute(query, values)
        conn.commit()
        
        result = {
            "success": True,
            "message": "Customer updated successfully",
            "rows_affected": cursor.rowcount
        }
        
    except Exception as e:
        result = {"success": False, "error": str(e)}
    finally:
        cursor.close()
        conn.close()
    
    return result

@app.tool()
def delete_customer(customer_id: int):
    """
    Delete a customer.
    
    Args:
        customer_id: Customer ID to delete
    
    Example: delete_customer(123)
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        query = "DELETE FROM Customers WHERE id = %s"
        cursor.execute(query, (customer_id,))
        conn.commit()
        
        result = {
            "success": True,
            "message": "Customer deleted successfully",
            "rows_affected": cursor.rowcount
        }
        
    except Exception as e:
        result = {"success": False, "error": str(e)}
    finally:
        cursor.close()
        conn.close()
    
    return result

# ================ ORDERS CRUD OPERATIONS ================

@app.tool()
def create_order(customer_id: int, order_id: int, subject: str, company: str, order_date: str = None):
    """
    Create a new order.
    
    Args:
        customer_id: Customer ID
        order_id: Order ID
        subject: Order subject
        company: Company name
        order_date: Order date (YYYY-MM-DD format, optional)
    
    Example: create_order(5, 1001, "Web Development", "Tech Corp", "2024-08-28")
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        if order_date:
            query = "INSERT INTO Orders (customer_id, order_id, subject, company, order_date) VALUES (%s, %s, %s, %s, %s)"
            cursor.execute(query, (customer_id, order_id, subject, company, order_date))
        else:
            query = "INSERT INTO Orders (customer_id, order_id, subject, company) VALUES (%s, %s, %s, %s)"
            cursor.execute(query, (customer_id, order_id, subject, company))
        
        conn.commit()
        
        result = {
            "success": True,
            "message": "Order created successfully",
            "inserted_id": cursor.lastrowid
        }
        
    except Exception as e:
        result = {"success": False, "error": str(e)}
    finally:
        cursor.close()
        conn.close()
    
    return result

@app.tool()
def get_all_orders(limit: int = 100):
    """
    Get all orders.
    
    Args:
        limit: Maximum number of orders to return (default: 100)
    
    Example: get_all_orders(20)
    """
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    
    try:
        query = "SELECT * FROM Orders LIMIT %s"
        cursor.execute(query, (limit,))
        
        result = {
            "success": True,
            "orders": cursor.fetchall(),
            "count": cursor.rowcount
        }
        
    except Exception as e:
        result = {"success": False, "error": str(e)}
    finally:
        cursor.close()
        conn.close()
    
    return result

@app.tool()
def get_order_by_id(order_id: int):
    """
    Get a specific order by order ID.
    
    Args:
        order_id: Order ID to find
    
    Example: get_order_by_id(1001)
    """
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    
    try:
        query = "SELECT * FROM Orders WHERE order_id = %s"
        cursor.execute(query, (order_id,))
        order = cursor.fetchone()
        
        result = {
            "success": True,
            "order": order,
            "found": order is not None
        }
        
    except Exception as e:
        result = {"success": False, "error": str(e)}
    finally:
        cursor.close()
        conn.close()
    
    return result

@app.tool()
def get_orders_by_customer(customer_id: int):
    """
    Get all orders for a specific customer.
    
    Args:
        customer_id: Customer ID
    
    Example: get_orders_by_customer(5)
    """
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    
    try:
        query = "SELECT * FROM Orders WHERE customer_id = %s"
        cursor.execute(query, (customer_id,))
        
        result = {
            "success": True,
            "orders": cursor.fetchall(),
            "count": cursor.rowcount
        }
        
    except Exception as e:
        result = {"success": False, "error": str(e)}
    finally:
        cursor.close()
        conn.close()
    
    return result

@app.tool()
def update_order(order_id: int, subject: str = None, company: str = None, order_date: str = None):
    """
    Update an existing order.
    
    Args:
        order_id: Order ID to update
        subject: New subject (optional)
        company: New company (optional)
        order_date: New order date (optional)
    
    Example: update_order(1001, subject="Mobile App Development", company="New Tech Corp")
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        updates = []
        values = []
        
        if subject is not None:
            updates.append("subject = %s")
            values.append(subject)
        if company is not None:
            updates.append("company = %s")
            values.append(company)
        if order_date is not None:
            updates.append("order_date = %s")
            values.append(order_date)
        
        if not updates:
            return {"success": False, "error": "No fields to update"}
        
        values.append(order_id)
        query = f"UPDATE Orders SET {', '.join(updates)} WHERE order_id = %s"
        cursor.execute(query, values)
        conn.commit()
        
        result = {
            "success": True,
            "message": "Order updated successfully",
            "rows_affected": cursor.rowcount
        }
        
    except Exception as e:
        result = {"success": False, "error": str(e)}
    finally:
        cursor.close()
        conn.close()
    
    return result

@app.tool()
def delete_order(order_id: int):
    """
    Delete an order.
    
    Args:
        order_id: Order ID to delete
    
    Example: delete_order(1001)
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        query = "DELETE FROM Orders WHERE order_id = %s"
        cursor.execute(query, (order_id,))
        conn.commit()
        
        result = {
            "success": True,
            "message": "Order deleted successfully",
            "rows_affected": cursor.rowcount
        }
        
    except Exception as e:
        result = {"success": False, "error": str(e)}
    finally:
        cursor.close()
        conn.close()
    
    return result

# ================ USERNAMES CRUD OPERATIONS ================

@app.tool()
def create_username(id_number: str, email: str):
    """
    Create a new username record.
    
    Args:
        id_number: User ID number (e.g., "USER123")
        email: User email
    
    Example: create_username("USER999", "newuser@example.com")
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        query = "INSERT INTO UserNames (id_number, email) VALUES (%s, %s)"
        cursor.execute(query, (id_number, email))
        conn.commit()
        
        result = {
            "success": True,
            "message": "Username created successfully",
            "inserted_id": cursor.lastrowid
        }
        
    except Exception as e:
        result = {"success": False, "error": str(e)}
    finally:
        cursor.close()
        conn.close()
    
    return result

@app.tool()
def get_all_usernames(limit: int = 100):
    """
    Get all username records.
    
    Args:
        limit: Maximum number of records to return (default: 100)
    
    Example: get_all_usernames(10)
    """
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    
    try:
        query = "SELECT * FROM UserNames LIMIT %s"
        cursor.execute(query, (limit,))
        
        result = {
            "success": True,
            "usernames": cursor.fetchall(),
            "count": cursor.rowcount
        }
        
    except Exception as e:
        result = {"success": False, "error": str(e)}
    finally:
        cursor.close()
        conn.close()
    
    return result

@app.tool()
def get_username_by_id(id_number: str):
    """
    Get a specific username by ID number.
    
    Args:
        id_number: User ID number to find
    
    Example: get_username_by_id("USER001")
    """
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    
    try:
        query = "SELECT * FROM UserNames WHERE id_number = %s"
        cursor.execute(query, (id_number,))
        username = cursor.fetchone()
        
        result = {
            "success": True,
            "username": username,
            "found": username is not None
        }
        
    except Exception as e:
        result = {"success": False, "error": str(e)}
    finally:
        cursor.close()
        conn.close()
    
    return result

@app.tool()
def update_username(id_number: str, email: str):
    """
    Update a username's email.
    
    Args:
        id_number: User ID number to update
        email: New email address
    
    Example: update_username("USER001", "newemail@example.com")
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        query = "UPDATE UserNames SET email = %s WHERE id_number = %s"
        cursor.execute(query, (email, id_number))
        conn.commit()
        
        result = {
            "success": True,
            "message": "Username updated successfully",
            "rows_affected": cursor.rowcount
        }
        
    except Exception as e:
        result = {"success": False, "error": str(e)}
    finally:
        cursor.close()
        conn.close()
    
    return result

@app.tool()
def delete_username(id_number: str):
    """
    Delete a username record.
    
    Args:
        id_number: User ID number to delete
    
    Example: delete_username("USER999")
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        query = "DELETE FROM UserNames WHERE id_number = %s"
        cursor.execute(query, (id_number,))
        conn.commit()
        
        result = {
            "success": True,
            "message": "Username deleted successfully",
            "rows_affected": cursor.rowcount
        }
        
    except Exception as e:
        result = {"success": False, "error": str(e)}
    finally:
        cursor.close()
        conn.close()
    
    return result

# ================ REGISTRATION DETAILS CRUD OPERATIONS ================

@app.tool()
def create_registration(id_number: str, first_name: str, last_name: str, occupation: str, gender: str, is_18_or_older: int):
    """
    Create a new registration detail.
    
    Args:
        id_number: User ID number
        first_name: First name
        last_name: Last name
        occupation: Occupation
        gender: Gender (Male/Female)
        is_18_or_older: Age status (1 for yes, 0 for no)
    
    Example: create_registration("USER999", "John", "Doe", "Engineer", "Male", 1)
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        query = """INSERT INTO RegistrationDetails 
                   (id_number, first_name, last_name, occupation, gender, is_18_or_older) 
                   VALUES (%s, %s, %s, %s, %s, %s)"""
        cursor.execute(query, (id_number, first_name, last_name, occupation, gender, is_18_or_older))
        conn.commit()
        
        result = {
            "success": True,
            "message": "Registration created successfully",
            "inserted_id": cursor.lastrowid
        }
        
    except Exception as e:
        result = {"success": False, "error": str(e)}
    finally:
        cursor.close()
        conn.close()
    
    return result

@app.tool()
def get_all_registrations(limit: int = 100):
    """
    Get all registration details.
    
    Args:
        limit: Maximum number of records to return (default: 100)
    
    Example: get_all_registrations(15)
    """
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    
    try:
        query = "SELECT * FROM RegistrationDetails LIMIT %s"
        cursor.execute(query, (limit,))
        
        result = {
            "success": True,
            "registrations": cursor.fetchall(),
            "count": cursor.rowcount
        }
        
    except Exception as e:
        result = {"success": False, "error": str(e)}
    finally:
        cursor.close()
        conn.close()
    
    return result

@app.tool()
def get_registration_by_id(id_number: str):
    """
    Get registration details by ID number.
    
    Args:
        id_number: User ID number to find
    
    Example: get_registration_by_id("USER001")
    """
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    
    try:
        query = "SELECT * FROM RegistrationDetails WHERE id_number = %s"
        cursor.execute(query, (id_number,))
        registration = cursor.fetchone()
        
        result = {
            "success": True,
            "registration": registration,
            "found": registration is not None
        }
        
    except Exception as e:
        result = {"success": False, "error": str(e)}
    finally:
        cursor.close()
        conn.close()
    
    return result

@app.tool()
def get_registrations_by_gender(gender: str):
    """
    Get registration details by gender.
    
    Args:
        gender: Gender to filter by (Male/Female)
    
    Example: get_registrations_by_gender("Female")
    """
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    
    try:
        query = "SELECT * FROM RegistrationDetails WHERE gender = %s"
        cursor.execute(query, (gender,))
        
        result = {
            "success": True,
            "registrations": cursor.fetchall(),
            "count": cursor.rowcount
        }
        
    except Exception as e:
        result = {"success": False, "error": str(e)}
    finally:
        cursor.close()
        conn.close()
    
    return result

# ================ ENHANCED USER REGISTRATION WITH VALIDATION ================

@app.tool()
def check_user_exists(email: str = None, id_number: str = None):
    """
    Check if a user already exists by email or ID number.
    
    Args:
        email: Email to check (optional)
        id_number: ID number to check (optional)
    
    Example: check_user_exists(email="jitendra@tagtalk.ai")
    Example: check_user_exists(id_number="USER006")
    """
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    
    try:
        exists = False
        existing_user = None
        
        if email:
            # Check in UserNames table
            query = "SELECT * FROM UserNames WHERE email = %s"
            cursor.execute(query, (email,))
            existing_user = cursor.fetchone()
            if existing_user:
                exists = True
        
        if id_number and not exists:
            # Check in RegistrationDetails table
            query = "SELECT * FROM RegistrationDetails WHERE id_number = %s"
            cursor.execute(query, (id_number,))
            existing_registration = cursor.fetchone()
            if existing_registration:
                exists = True
                existing_user = existing_registration
        
        result = {
            "success": True,
            "exists": exists,
            "user": existing_user,
            "message": f"User {'exists' if exists else 'does not exist'}"
        }
        
    except Exception as e:
        result = {"success": False, "error": str(e)}
    finally:
        cursor.close()
        conn.close()
    
    return result

@app.tool()
def register_complete_user(id_number: str, email: str, first_name: str, last_name: str, 
                          phone_number: str = None, occupation: str = None, 
                          gender: str = None, password: str = None):
    """
    Register a complete user with validation (Registration + Username).
    Checks for existing email and ID before creating.
    
    Args:
        id_number: User ID number (e.g., "USER007")
        email: User email
        first_name: First name
        last_name: Last name  
        phone_number: Phone number (optional)
        occupation: Occupation (optional)
        gender: Gender (optional)
        password: Password (optional)
    
    Example: register_complete_user("USER007", "john@example.com", "John", "Doe", "555-1234", "Developer", "Male")
    """
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    
    try:
        # First check if user already exists
        # Check email in UserNames
        cursor.execute("SELECT * FROM UserNames WHERE email = %s", (email,))
        existing_email = cursor.fetchone()
        
        if existing_email:
            return {
                "success": False,
                "error": f"User with email '{email}' already exists",
                "existing_user": existing_email
            }
        
        # Check ID in RegistrationDetails
        cursor.execute("SELECT * FROM RegistrationDetails WHERE id_number = %s", (id_number,))
        existing_id = cursor.fetchone()
        
        if existing_id:
            return {
                "success": False,
                "error": f"User with ID '{id_number}' already exists",
                "existing_user": existing_id
            }
        
        # If no duplicates, proceed with registration
        # Create registration details first
        reg_query = """INSERT INTO RegistrationDetails 
                      (id_number, first_name, last_name, phone_number, occupation, gender, password, is_18_or_older) 
                      VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"""
        cursor.execute(reg_query, (id_number, first_name, last_name, phone_number, occupation, gender, password, 1))
        
        # Create username record
        username_query = "INSERT INTO UserNames (id_number, email) VALUES (%s, %s)"
        cursor.execute(username_query, (id_number, email))
        
        conn.commit()
        
        result = {
            "success": True,
            "message": f"User {id_number} registered successfully",
            "user_id": id_number,
            "email": email,
            "registration_created": True,
            "username_created": True
        }
        
    except Exception as e:
        conn.rollback()  # Rollback in case of error
        result = {"success": False, "error": str(e)}
    finally:
        cursor.close()
        conn.close()
    
    return result

@app.tool()
def update_user_email(id_number: str, new_email: str):
    """
    Update user email with validation to prevent duplicates.
    
    Args:
        id_number: User ID number
        new_email: New email address
    
    Example: update_user_email("USER006", "newemail@example.com")
    """
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    
    try:
        # Check if new email already exists for different user
        cursor.execute("SELECT * FROM UserNames WHERE email = %s AND id_number != %s", (new_email, id_number))
        existing_email = cursor.fetchone()
        
        if existing_email:
            return {
                "success": False,
                "error": f"Email '{new_email}' is already used by user '{existing_email['id_number']}'",
                "existing_user": existing_email
            }
        
        # Check if user exists
        cursor.execute("SELECT * FROM UserNames WHERE id_number = %s", (id_number,))
        user = cursor.fetchone()
        
        if not user:
            return {
                "success": False,
                "error": f"User '{id_number}' not found"
            }
        
        # Update email
        cursor.execute("UPDATE UserNames SET email = %s WHERE id_number = %s", (new_email, id_number))
        conn.commit()
        
        result = {
            "success": True,
            "message": f"Email updated successfully for user {id_number}",
            "old_email": user['email'],
            "new_email": new_email,
            "rows_affected": cursor.rowcount
        }
        
    except Exception as e:
        result = {"success": False, "error": str(e)}
    finally:
        cursor.close()
        conn.close()
    
    return result

@app.tool()
def get_user_by_email(email: str):
    """
    Get complete user information by email (Registration + Username data).
    
    Args:
        email: Email to search for
    
    Example: get_user_by_email("jitendra@tagtalk.ai")
    """
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    
    try:
        query = """
        SELECT r.*, u.email 
        FROM RegistrationDetails r 
        INNER JOIN UserNames u ON r.id_number = u.id_number 
        WHERE u.email = %s
        """
        cursor.execute(query, (email,))
        user = cursor.fetchone()
        
        result = {
            "success": True,
            "user": user,
            "found": user is not None
        }
        
        if not user:
            result["message"] = f"No user found with email '{email}'"
        
    except Exception as e:
        result = {"success": False, "error": str(e)}
    finally:
        cursor.close()
        conn.close()
    
    return result

@app.tool()
def validate_user_registration_data(id_number: str, email: str, first_name: str, last_name: str):
    """
    Validate user registration data before creating user.
    
    Args:
        id_number: User ID number
        email: Email address
        first_name: First name
        last_name: Last name
    
    Example: validate_user_registration_data("USER008", "test@example.com", "John", "Doe")
    """
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    
    try:
        validation_errors = []
        warnings = []
        
        # Check ID number format
        if not id_number.startswith("USER"):
            validation_errors.append("ID number should start with 'USER'")
        
        # Check email format (basic validation)
        if "@" not in email or "." not in email:
            validation_errors.append("Invalid email format")
        
        # Check for existing email
        cursor.execute("SELECT id_number FROM UserNames WHERE email = %s", (email,))
        existing_email = cursor.fetchone()
        if existing_email:
            validation_errors.append(f"Email '{email}' already exists for user '{existing_email['id_number']}'")
        
        # Check for existing ID
        cursor.execute("SELECT id_number FROM RegistrationDetails WHERE id_number = %s", (id_number,))
        existing_id = cursor.fetchone()
        if existing_id:
            validation_errors.append(f"ID number '{id_number}' already exists")
        
        # Check name fields
        if len(first_name.strip()) < 2:
            validation_errors.append("First name must be at least 2 characters")
        
        if len(last_name.strip()) < 2:
            validation_errors.append("Last name must be at least 2 characters")
        
        result = {
            "success": True,
            "valid": len(validation_errors) == 0,
            "errors": validation_errors,
            "warnings": warnings,
            "can_proceed": len(validation_errors) == 0
        }
        
    except Exception as e:
        result = {"success": False, "error": str(e)}
    finally:
        cursor.close()
        conn.close()
    
    return result
    
@app.tool()
def update_registration(id_number: str, first_name: str = None, last_name: str = None, occupation: str = None, gender: str = None, is_18_or_older: int = None):
    """
    Update registration details.
    
    Args:
        id_number: User ID number to update
        first_name: New first name (optional)
        last_name: New last name (optional)
        occupation: New occupation (optional)
        gender: New gender (optional)
        is_18_or_older: New age status (optional)
    
    Example: update_registration("USER001", first_name="Johnny", occupation="Senior Engineer")
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        updates = []
        values = []
        
        if first_name is not None:
            updates.append("first_name = %s")
            values.append(first_name)
        if last_name is not None:
            updates.append("last_name = %s")
            values.append(last_name)
        if occupation is not None:
            updates.append("occupation = %s")
            values.append(occupation)
        if gender is not None:
            updates.append("gender = %s")
            values.append(gender)
        if is_18_or_older is not None:
            updates.append("is_18_or_older = %s")
            values.append(is_18_or_older)
        
        if not updates:
            return {"success": False, "error": "No fields to update"}
        
        values.append(id_number)
        query = f"UPDATE RegistrationDetails SET {', '.join(updates)} WHERE id_number = %s"
        cursor.execute(query, values)
        conn.commit()
        
        result = {
            "success": True,
            "message": "Registration updated successfully",
            "rows_affected": cursor.rowcount
        }
        
    except Exception as e:
        result = {"success": False, "error": str(e)}
    finally:
        cursor.close()
        conn.close()
    
    return result

@app.tool()
def delete_registration(id_number: str):
    """
    Delete registration details.
    
    Args:
        id_number: User ID number to delete
    
    Example: delete_registration("USER999")
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        query = "DELETE FROM RegistrationDetails WHERE id_number = %s"
        cursor.execute(query, (id_number,))
        conn.commit()
        
        result = {
            "success": True,
            "message": "Registration deleted successfully",
            "rows_affected": cursor.rowcount
        }
        
    except Exception as e:
        result = {"success": False, "error": str(e)}
    finally:
        cursor.close()
        conn.close()
    
    return result

# ================ UTILITY TOOLS ================

@app.tool()
def get_database_summary():
    """
    Get a summary of all tables and their record counts.
    
    Example: get_database_summary()
    """
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    
    try:
        tables = ["Customers", "Orders", "UserNames", "RegistrationDetails"]
        summary = {}
        
        for table in tables:
            cursor.execute(f"SELECT COUNT(*) as count FROM {table}")
            result = cursor.fetchone()
            summary[table] = result['count']
        
        result = {
            "success": True,
            "database": "rahulshettyacademy",
            "table_counts": summary,
            "total_records": sum(summary.values())
        }
        
    except Exception as e:
        result = {"success": False, "error": str(e)}
    finally:
        cursor.close()
        conn.close()
    
    return result

if __name__ == "__main__":
    app.run()