from fastmcp import FastMCP
import mysql.connector
import json

app = FastMCP("MySQL-CRUD-MCP")

# Configure MySQL connection
def get_connection():
    return mysql.connector.connect(
        host="localhost",       # Change if remote
        user="root",   # Replace with your MySQL username
        password="", # Replace with your password
        database="rahulshettyacademy"
    )

@app.tool()
def create_record(table: str, data: str):
    """
    Create a new record in the specified table.
    
    Args:
        table: Table name (e.g., "Customers", "Orders")
        data: JSON string of column-value pairs (e.g., '{"name": "John", "email": "john@email.com"}')
    
    Example: create_record("Customers", '{"name": "John Doe", "email": "john@example.com"}')
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        # Parse the data
        record_data = json.loads(data)
        
        # Build INSERT query
        columns = ', '.join(record_data.keys())
        placeholders = ', '.join(['%s'] * len(record_data))
        values = list(record_data.values())
        
        query = f"INSERT INTO {table} ({columns}) VALUES ({placeholders})"
        cursor.execute(query, values)
        conn.commit()
        
        result = {
            "success": True,
            "message": f"Record created successfully in {table}",
            "inserted_id": cursor.lastrowid,
            "rows_affected": cursor.rowcount
        }
        
    except Exception as e:
        result = {"success": False, "error": str(e)}
    finally:
        cursor.close()
        conn.close()
    
    return result

@app.tool()
def get_all_records(table: str, limit: int = 100):
    """
    Get all records from the specified table.
    
    Args:
        table: Table name (e.g., "Customers", "Orders")
        limit: Maximum number of records to return (default: 100)
    
    Example: get_all_records("Customers", 10)
    """
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    
    try:
        query = f"SELECT * FROM {table} LIMIT %s"
        cursor.execute(query, (limit,))
        result = {
            "success": True,
            "data": cursor.fetchall(),
            "count": cursor.rowcount
        }
        
    except Exception as e:
        result = {"success": False, "error": str(e)}
    finally:
        cursor.close()
        conn.close()
    
    return result

@app.tool()
def get_record_by_id(table: str, id_column: str, id_value: str):
    """
    Get a specific record by ID from the specified table.
    
    Args:
        table: Table name (e.g., "Customers", "Orders")
        id_column: Name of the ID column (e.g., "id", "customer_id")
        id_value: Value of the ID to search for
    
    Example: get_record_by_id("Customers", "id", "123")
    """
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    
    try:
        query = f"SELECT * FROM {table} WHERE {id_column} = %s"
        cursor.execute(query, (id_value,))
        records = cursor.fetchall()
        
        result = {
            "success": True,
            "data": records,
            "found": len(records) > 0,
            "count": len(records)
        }
        
    except Exception as e:
        result = {"success": False, "error": str(e)}
    finally:
        cursor.close()
        conn.close()
    
    return result

@app.tool()
def update_record(table: str, id_column: str, id_value: str, data: str):
    """
    Update an existing record in the specified table.
    
    Args:
        table: Table name (e.g., "Customers", "Orders")
        id_column: Name of the ID column (e.g., "id", "customer_id")
        id_value: Value of the ID to update
        data: JSON string of column-value pairs to update
    
    Example: update_record("Customers", "id", "123", '{"name": "John Smith", "email": "johnsmith@email.com"}')
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        # Parse the data
        update_data = json.loads(data)
        
        # Build UPDATE query
        set_clause = ', '.join([f"{col} = %s" for col in update_data.keys()])
        values = list(update_data.values()) + [id_value]
        
        query = f"UPDATE {table} SET {set_clause} WHERE {id_column} = %s"
        cursor.execute(query, values)
        conn.commit()
        
        result = {
            "success": True,
            "message": f"Record updated successfully in {table}",
            "rows_affected": cursor.rowcount
        }
        
    except Exception as e:
        result = {"success": False, "error": str(e)}
    finally:
        cursor.close()
        conn.close()
    
    return result

@app.tool()
def delete_record(table: str, id_column: str, id_value: str):
    """
    Delete a record from the specified table.
    
    Args:
        table: Table name (e.g., "Customers", "Orders")
        id_column: Name of the ID column (e.g., "id", "customer_id")
        id_value: Value of the ID to delete
    
    Example: delete_record("Customers", "id", "123")
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        query = f"DELETE FROM {table} WHERE {id_column} = %s"
        cursor.execute(query, (id_value,))
        conn.commit()
        
        result = {
            "success": True,
            "message": f"Record deleted successfully from {table}",
            "rows_affected": cursor.rowcount
        }
        
    except Exception as e:
        result = {"success": False, "error": str(e)}
    finally:
        cursor.close()
        conn.close()
    
    return result

@app.tool()
def search_records(table: str, column: str, value: str, limit: int = 50):
    """
    Search for records in a table based on a column value.
    
    Args:
        table: Table name (e.g., "Customers", "Orders")
        column: Column name to search in
        value: Value to search for (supports partial matching)
        limit: Maximum number of records to return (default: 50)
    
    Example: search_records("Customers", "name", "John", 10)
    """
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    
    try:
        query = f"SELECT * FROM {table} WHERE {column} LIKE %s LIMIT %s"
        search_value = f"%{value}%"
        cursor.execute(query, (search_value, limit))
        
        result = {
            "success": True,
            "data": cursor.fetchall(),
            "count": cursor.rowcount,
            "search_term": value
        }
        
    except Exception as e:
        result = {"success": False, "error": str(e)}
    finally:
        cursor.close()
        conn.close()
    
    return result

@app.tool()
def get_table_schema(table: str):
    """
    Get the schema/structure of a table.
    
    Args:
        table: Table name (e.g., "Customers", "Orders")
    
    Example: get_table_schema("Customers")
    """
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    
    try:
        query = f"DESCRIBE {table}"
        cursor.execute(query)
        
        result = {
            "success": True,
            "table": table,
            "schema": cursor.fetchall()
        }
        
    except Exception as e:
        result = {"success": False, "error": str(e)}
    finally:
        cursor.close()
        conn.close()
    
    return result

@app.tool()
def run_custom_query(query: str):
    """
    Run a custom SQL query (for complex operations not covered by CRUD tools).
    
    Args:
        query: SQL query to execute
    
    Example: run_custom_query("SELECT COUNT(*) as total FROM Customers")
    """
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    
    try:
        cursor.execute(query)
        
        # Handle different types of queries
        if query.strip().lower().startswith("select"):
            result = {
                "success": True,
                "data": cursor.fetchall(),
                "count": cursor.rowcount
            }
        elif query.strip().lower().startswith("describe") or query.strip().lower().startswith("show"):
            result = {
                "success": True,
                "data": cursor.fetchall()
            }
        else:
            conn.commit()
            result = {
                "success": True,
                "message": "Query executed successfully",
                "rows_affected": cursor.rowcount
            }
            
    except Exception as e:
        result = {"success": False, "error": str(e)}
    finally:
        cursor.close()
        conn.close()
    
    return result

if __name__ == "__main__":
    app.run()