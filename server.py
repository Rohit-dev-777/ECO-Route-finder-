from flask import Flask, request, jsonify
from flask_cors import CORS
import mysql.connector
import logging
import sys
from config import Config

# Set up logging with more detailed format
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

# Validate configuration
try:
    Config.validate_config()
    logger.info("Configuration validation successful")
except ValueError as e:
    logger.error(f"Configuration error: {e}")
    logger.error("Please check your .env file and ensure all required variables are set")
    sys.exit(1)

app = Flask(__name__)
app.config['SECRET_KEY'] = Config.SECRET_KEY

CORS(app, resources={
    r"/api/*": {
        "origins": Config.ALLOWED_ORIGINS,
        "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
        "allow_headers": ["Content-Type", "Authorization", "Accept"],
        "expose_headers": ["Content-Type", "Authorization"],
        "supports_credentials": True,
        "max_age": 3600
    }
})

# Database configuration from environment variables
db_config = Config.get_db_config()

# Create database connection
def get_db_connection():
    try:
        logger.info(f"Attempting to connect to database with config: {db_config}")
        connection = mysql.connector.connect(**db_config)
        logger.info("Database connection successful")
        return connection
    except mysql.connector.Error as err:
        logger.error(f"Database connection failed: {err}")
        raise

# Initialize database
def init_db():
    try:
        logger.info("Initializing database...")
        conn = mysql.connector.connect(
            host=db_config['host'],
            user=db_config['user'],
            password=db_config['password']
        )
        cursor = conn.cursor()
        
        # Create database if it doesn't exist
        logger.info(f"Creating database if not exists: {db_config['database']}")
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_config['database']}")
        
        logger.info(f"Using database: {db_config['database']}")
        cursor.execute(f"USE {db_config['database']}")

        # Create personal table if it doesn't exist
        logger.info("Creating personal table if not exists...")
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS personal (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(255) NOT NULL,
                email VARCHAR(255) NOT NULL UNIQUE,
                password_hash VARCHAR(255) NOT NULL,
                phone_number VARCHAR(20) NOT NULL,
                is_available TINYINT(1) DEFAULT 0,
                vehicle_type VARCHAR(20) DEFAULT NULL,
                latitude DECIMAL(10, 8) DEFAULT NULL,
                longitude DECIMAL(11, 8) DEFAULT NULL
            )
        ''')

        # Create orders table if it doesn't exist
        logger.info("Creating orders table if not exists...")
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS orders (
                id INT AUTO_INCREMENT PRIMARY KEY,
                customer_name VARCHAR(255) NOT NULL,
                customer_phone VARCHAR(20) NOT NULL,
                delivery_address VARCHAR(255) NOT NULL,
                latitude DECIMAL(10, 8) NOT NULL,
                longitude DECIMAL(11, 8) NOT NULL,
                status ENUM('pending', 'assigned', 'delivered') DEFAULT 'pending',
                agent_id INT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (agent_id) REFERENCES personal(id) ON DELETE SET NULL
            )
        ''')

        # Create agent_assignments table if it doesn't exist
        logger.info("Creating agent_assignments table if not exists...")
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS agent_assignments (
                id INT AUTO_INCREMENT PRIMARY KEY,
                agent_id INT NOT NULL,
                location VARCHAR(255) NOT NULL,
                latitude DECIMAL(10, 8) NOT NULL,
                longitude DECIMAL(11, 8) NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (agent_id) REFERENCES personal(id) ON DELETE CASCADE
            )
        ''')

        logger.info("Database initialization completed successfully")
        conn.commit()

    except mysql.connector.Error as err:
        logger.error(f"Database initialization failed: {err}")
        raise
    finally:
        if 'cursor' in locals():
            cursor.close()
        if 'conn' in locals():
            conn.close()

# Register route
@app.route('/api/agent/register', methods=['POST', 'OPTIONS'])
def register():
    if request.method == 'OPTIONS':
        return '', 200
        
    data = request.json
    logger.info(f"Received registration request with data: {data}")
    
    name = data.get('name')
    email = data.get('email', '').lower()
    password = data.get('password')
    phone = data.get('phone')
    is_available = data.get('is_available', 0)
    vehicle_type = data.get('vehicle_type', None)

    logger.info(f"Processing registration for email: {email}")

    if not all([name, email, password, phone]):
        logger.warning("Missing required fields in registration request")
        return jsonify({'success': False, 'error': 'Name, email, password and phone are required'}), 400

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        # Check if email already exists
        logger.info(f"Checking if email {email} already exists")
        cursor.execute('SELECT email FROM personal WHERE LOWER(email) = %s', (email,))
        if cursor.fetchone():
            logger.warning(f"Email {email} already registered")
            return jsonify({'success': False, 'error': 'Email already registered'}), 409

        # Insert new agent
        logger.info(f"Inserting new agent with email: {email}")
        cursor.execute('''
            INSERT INTO personal (name, email, password_hash, phone_number, is_available, vehicle_type) 
            VALUES (%s, %s, %s, %s, %s, %s)
        ''', (name, email, password, phone, is_available, vehicle_type))
        conn.commit()

        # Get the newly created agent's ID
        cursor.execute('SELECT id FROM personal WHERE email = %s', (email,))
        agent_id = cursor.fetchone()[0]

        logger.info(f"Registration successful for email: {email}")
        return jsonify({
            'success': True,
            'message': 'Registration successful',
            'agent': {
                'id': str(agent_id),
                'name': name,
                'email': email
            }
        })

    except mysql.connector.IntegrityError as e:
        logger.error(f"Database integrity error: {str(e)}")
        return jsonify({'success': False, 'error': 'Email already registered'}), 409
    except Exception as e:
        logger.error(f"Registration error: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500
    finally:
        if 'cursor' in locals():
            cursor.close()
        if 'conn' in locals():
            conn.close()

# Login route
@app.route('/api/agent/login', methods=['POST', 'OPTIONS'])
def login():
    if request.method == 'OPTIONS':
        return '', 200
        
    data = request.json
    logger.info(f"Received login request for email: {data.get('email')}")
    
    email = data.get('email', '').lower()
    password = data.get('password')

    if not email or not password:
        logger.warning("Missing email or password in login request")
        return jsonify({'error': 'Email and password are required'}), 400

    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        logger.info(f"Checking credentials for email: {email}")
        cursor.execute('''
            SELECT id, name, email, phone_number, is_available, vehicle_type, password_hash 
            FROM personal 
            WHERE LOWER(email) = %s
        ''', (email,))
        agent = cursor.fetchone()

        if agent and agent['password_hash'] == password:
            logger.info(f"Login successful for email: {email}")
            return jsonify({
                'success': True,
                'message': 'Login successful',
                'agent': {
                    'id': str(agent['id']),
                    'email': agent['email'],
                    'name': agent['name'],
                    'phone_number': agent['phone_number'],
                    'is_available': bool(agent['is_available']),
                    'vehicle_type': agent['vehicle_type']
                }
            })
        elif agent:
            logger.warning(f"Invalid password for email: {email}")
            return jsonify({'success': False, 'error': 'Invalid password'}), 401
        else:
            logger.warning(f"Email not found: {email}")
            return jsonify({'success': False, 'error': 'Email not registered'}), 401

    except Exception as e:
        logger.error(f"Login error: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500
    finally:
        if 'cursor' in locals():
            cursor.close()
        if 'conn' in locals():
            conn.close()

@app.route('/api/agent/locations/<int:agent_id>', methods=['GET'])
def get_agent_locations(agent_id):
    logger.info(f"Received request for agent locations. Agent ID: {agent_id}")
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        
        # First verify if the agent exists
        cursor.execute('SELECT id FROM personal WHERE id = %s', (agent_id,))
        if not cursor.fetchone():
            logger.warning(f"Agent not found with ID: {agent_id}")
            return jsonify({'error': 'Agent not found'}), 404
        
        # Get all locations assigned to this agent from agent_assignments table
        logger.info(f"Fetching locations for agent ID: {agent_id}")
        cursor.execute('''
            SELECT id, location as address, latitude, longitude, created_at
            FROM agent_assignments 
            WHERE agent_id = %s
            ORDER BY created_at ASC
        ''', (agent_id,))
        
        locations = cursor.fetchall()
        logger.info(f"Found {len(locations)} locations for agent ID: {agent_id}")
        
        # Format the response to match the expected structure
        formatted_locations = []
        for loc in locations:
            try:
                formatted_locations.append({
                    'id': loc['id'],
                    'address': loc['address'],
                    'latitude': float(loc['latitude']),
                    'longitude': float(loc['longitude']),
                    'customer_name': 'Delivery Location',  # Default name since we don't have customer info
                    'phone': 'N/A'  # Default phone since we don't have customer info
                })
            except (ValueError, TypeError) as e:
                logger.error(f"Error formatting location data: {str(e)}")
                continue
        
        return jsonify(formatted_locations)
        
    except mysql.connector.Error as e:
        logger.error(f"Database error while fetching agent locations: {str(e)}")
        return jsonify({'error': 'Database error occurred'}), 500
    except Exception as e:
        logger.error(f"Unexpected error while fetching agent locations: {str(e)}")
        return jsonify({'error': 'An unexpected error occurred'}), 500
    finally:
        if 'cursor' in locals():
            cursor.close()
        if 'conn' in locals():
            conn.close()

# Run server
if __name__ == '__main__':
    try:
        init_db()
        logger.info("Starting Flask server on port 5000...")
        app.run(port=5000, debug=True)
    except Exception as e:
        logger.error(f"Server startup failed: {str(e)}")