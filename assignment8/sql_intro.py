import sqlite3
import os

# Create db directory if it doesn't exist
os.makedirs('db', exist_ok=True)

# Connect to the database (creates it if it doesn't exist)
conn = sqlite3.connect('db/magazines.db')
conn.execute("PRAGMA foreign_keys = 1")
cursor = conn.cursor()

# Task 2: Define Database Structure

# Create publishers table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS publishers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE NOT NULL
    )
''')

# Create magazines table with foreign key to publishers
cursor.execute('''
    CREATE TABLE IF NOT EXISTS magazines (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE NOT NULL,
        publisher_id INTEGER NOT NULL,
        FOREIGN KEY (publisher_id) REFERENCES publishers(id)
    )
''')

# Create subscribers table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS subscribers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        address TEXT NOT NULL
    )
''')

# Create subscriptions table (join table for many-to-many relationship)
cursor.execute('''
    CREATE TABLE IF NOT EXISTS subscriptions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        subscriber_id INTEGER NOT NULL,
        magazine_id INTEGER NOT NULL,
        expiration_date TEXT NOT NULL,
        FOREIGN KEY (subscriber_id) REFERENCES subscribers(id),
        FOREIGN KEY (magazine_id) REFERENCES magazines(id),
        UNIQUE(subscriber_id, magazine_id)
    )
''')

# Commit the changes for table creation
conn.commit()

print("Database tables created successfully!")
print("Tables: publishers, magazines, subscribers, subscriptions")

# Task 3: Populate Tables with Data

def add_publisher(name):
    """Add a publisher to the database. Returns publisher_id or None if already exists."""
    try:
        cursor.execute("INSERT INTO publishers (name) VALUES (?)", (name,))
        print(f"Added publisher: {name}")
        return cursor.lastrowid
    except sqlite3.IntegrityError:
        print(f"Publisher '{name}' already exists")
        # Get the existing publisher id
        cursor.execute("SELECT id FROM publishers WHERE name = ?", (name,))
        return cursor.fetchone()[0]

def add_magazine(name, publisher_id):
    """Add a magazine to the database. Returns magazine_id or None if already exists."""
    try:
        cursor.execute("INSERT INTO magazines (name, publisher_id) VALUES (?, ?)", 
                      (name, publisher_id))
        print(f"Added magazine: {name}")
        return cursor.lastrowid
    except sqlite3.IntegrityError as e:
        if "UNIQUE constraint failed" in str(e):
            print(f"Magazine '{name}' already exists")
            cursor.execute("SELECT id FROM magazines WHERE name = ?", (name,))
            return cursor.fetchone()[0]
        else:
            print(f"Error adding magazine '{name}': {e}")
            return None

def add_subscriber(name, address):
    """Add a subscriber to the database. Returns subscriber_id or None if already exists."""
    # Check if subscriber with same name AND address already exists
    cursor.execute("SELECT id FROM subscribers WHERE name = ? AND address = ?", 
                  (name, address))
    existing = cursor.fetchone()
    
    if existing:
        print(f"Subscriber '{name}' at '{address}' already exists")
        return existing[0]
    
    try:
        cursor.execute("INSERT INTO subscribers (name, address) VALUES (?, ?)", 
                      (name, address))
        print(f"Added subscriber: {name} at {address}")
        return cursor.lastrowid
    except sqlite3.Error as e:
        print(f"Error adding subscriber '{name}': {e}")
        return None

def add_subscription(subscriber_id, magazine_id, expiration_date):
    """Add a subscription to the database."""
    try:
        cursor.execute("""INSERT INTO subscriptions 
                         (subscriber_id, magazine_id, expiration_date) 
                         VALUES (?, ?, ?)""", 
                      (subscriber_id, magazine_id, expiration_date))
        print(f"Added subscription: subscriber_id={subscriber_id}, magazine_id={magazine_id}")
        return cursor.lastrowid
    except sqlite3.IntegrityError as e:
        if "UNIQUE constraint failed" in str(e):
            print(f"Subscription already exists for subscriber_id={subscriber_id}, magazine_id={magazine_id}")
        else:
            print(f"Error adding subscription: {e}")
        return None

# Populate publishers table
print("\n--- Adding Publishers ---")
pub1_id = add_publisher("Time Inc.")
pub2_id = add_publisher("Condé Nast")
pub3_id = add_publisher("Hearst Communications")

# Populate magazines table
print("\n--- Adding Magazines ---")
mag1_id = add_magazine("Time Magazine", pub1_id)
mag2_id = add_magazine("Sports Illustrated", pub1_id)
mag3_id = add_magazine("Vogue", pub2_id)
mag4_id = add_magazine("Wired", pub2_id)
mag5_id = add_magazine("Cosmopolitan", pub3_id)

# Populate subscribers table
print("\n--- Adding Subscribers ---")
sub1_id = add_subscriber("John Smith", "123 Main St, New York, NY")
sub2_id = add_subscriber("Jane Doe", "456 Oak Ave, Los Angeles, CA")
sub3_id = add_subscriber("Bob Johnson", "789 Pine Rd, Chicago, IL")
sub4_id = add_subscriber("Alice Williams", "321 Elm St, Boston, MA")

# Populate subscriptions table
print("\n--- Adding Subscriptions ---")
add_subscription(sub1_id, mag1_id, "2026-12-31")
add_subscription(sub1_id, mag3_id, "2027-06-30")
add_subscription(sub2_id, mag2_id, "2026-08-15")
add_subscription(sub2_id, mag4_id, "2027-03-20")
add_subscription(sub3_id, mag1_id, "2026-11-30")
add_subscription(sub3_id, mag5_id, "2027-01-15")
add_subscription(sub4_id, mag3_id, "2026-10-31")

# Commit all changes
conn.commit()
print("\n=== All data committed to database ===")

# Task 4: Write SQL Queries

# Query 1: Retrieve all information from the subscribers table
print("\n--- Query 1: All Subscribers ---")
cursor.execute("SELECT * FROM subscribers")
subscribers = cursor.fetchall()
print(f"{'ID':<5} {'Name':<20} {'Address':<40}")
print("-" * 65)
for row in subscribers:
    print(f"{row[0]:<5} {row[1]:<20} {row[2]:<40}")

# Query 2: Retrieve all magazines sorted by name
print("\n--- Query 2: All Magazines Sorted by Name ---")
cursor.execute("SELECT * FROM magazines ORDER BY name")
magazines = cursor.fetchall()
print(f"{'ID':<5} {'Magazine Name':<30} {'Publisher ID':<15}")
print("-" * 50)
for row in magazines:
    print(f"{row[0]:<5} {row[1]:<30} {row[2]:<15}")

# Query 3: Find magazines for a particular publisher using JOIN
print("\n--- Query 3: Magazines by 'Time Inc.' (Using JOIN) ---")
cursor.execute("""
    SELECT magazines.id, magazines.name, publishers.name as publisher_name
    FROM magazines
    JOIN publishers ON magazines.publisher_id = publishers.id
    WHERE publishers.name = 'Time Inc.'
""")
time_magazines = cursor.fetchall()
print(f"{'Magazine ID':<15} {'Magazine Name':<30} {'Publisher':<20}")
print("-" * 65)
for row in time_magazines:
    print(f"{row[0]:<15} {row[1]:<30} {row[2]:<20}")

# Close the connection
conn.close()
