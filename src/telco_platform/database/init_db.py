
from .connection import get_connection

DATABASE_NAME = "telco_platform"

def create_database():
    connection = get_connection("master", autocommit=True)

    try:
        cursor = connection.cursor()

        cursor.execute(
            f"""
            IF DB_ID(N'{DATABASE_NAME}') IS NULL
            BEGIN
                CREATE DATABASE [{DATABASE_NAME}]
            END
            """
        )

        print(f"Database '{DATABASE_NAME}' is ready.")

    finally:
        connection.close()

def create_base_tables():
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            IF OBJECT_ID(N'dbo.customers', N'U') IS NULL
            BEGIN
                CREATE TABLE dbo.customers (
                    customer_id NVARCHAR(50) NOT NULL PRIMARY KEY,
                    full_name NVARCHAR(120) NULL,
                    phone_number NVARCHAR(20) NULL,
                    created_at DATETIME2 NOT NULL
                        DEFAULT SYSUTCDATETIME()
                )
            END
        """)

        cursor.execute("""
            IF OBJECT_ID(N'dbo.bundles', N'U') IS NULL
            BEGIN
                CREATE TABLE dbo.bundles (
                    bundle_id NVARCHAR(50) NOT NULL PRIMARY KEY,
                    bundle_name NVARCHAR(100) NOT NULL,
                    data_volume_gb DECIMAL(10,2) NOT NULL,
                    price DECIMAL(10,2) NOT NULL,
                    validity_days INT NOT NULL,
                    is_active BIT NOT NULL DEFAULT 1,
                    created_at DATETIME2 NOT NULL
                        DEFAULT SYSUTCDATETIME()
                )
            END
        """)

        connection.commit()

        print("Customers and bundles tables are ready.")

    finally:
        connection.close()


    
    

def create_purchases_table():
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            IF OBJECT_ID(N'dbo.purchases', N'U') IS NULL
            BEGIN
                CREATE TABLE dbo.purchases (
                    purchase_id NVARCHAR(50) NOT NULL PRIMARY KEY,

                    customer_id NVARCHAR(50) NOT NULL,

                    bundle_id NVARCHAR(50) NOT NULL,

                    status NVARCHAR(30) NOT NULL
                        DEFAULT 'pending',

                    created_at DATETIME2 NOT NULL
                        DEFAULT SYSUTCDATETIME(),

                    CONSTRAINT FK_purchases_customers
                        FOREIGN KEY (customer_id)
                        REFERENCES dbo.customers(customer_id),

                    CONSTRAINT FK_purchases_bundles
                        FOREIGN KEY (bundle_id)
                        REFERENCES dbo.bundles(bundle_id)
                )
            END
        """)

        connection.commit()

        print("Purchases table is ready.")

    finally:
        connection.close()



def create_payments_table():
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            IF OBJECT_ID(N'dbo.payments', N'U') IS NULL
            BEGIN
                CREATE TABLE dbo.payments (
                    payment_id NVARCHAR(50) NOT NULL PRIMARY KEY,

                    purchase_id NVARCHAR(50) NOT NULL,

                    status NVARCHAR(30) NOT NULL,

                    created_at DATETIME2 NOT NULL
                        DEFAULT SYSUTCDATETIME(),

                    CONSTRAINT FK_payments_purchases
                        FOREIGN KEY (purchase_id)
                        REFERENCES dbo.purchases(purchase_id)
                )
            END
        """)

        connection.commit()

        print("Payments table is ready.")

    finally:
        connection.close()




def create_allocations_table():
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            IF OBJECT_ID(N'dbo.allocations', N'U') IS NULL
            BEGIN
                CREATE TABLE dbo.allocations (
                    allocation_id NVARCHAR(50) NOT NULL PRIMARY KEY,

                    purchase_id NVARCHAR(50) NOT NULL,

                    payment_id NVARCHAR(50) NOT NULL,

                    status NVARCHAR(30) NOT NULL,

                    created_at DATETIME2 NOT NULL
                        DEFAULT SYSUTCDATETIME(),

                    CONSTRAINT FK_allocations_purchases
                        FOREIGN KEY (purchase_id)
                        REFERENCES dbo.purchases(purchase_id),

                    CONSTRAINT FK_allocations_payments
                        FOREIGN KEY (payment_id)
                        REFERENCES dbo.payments(payment_id)
                )
            END
        """)

        connection.commit()

        print("Allocations table is ready.")

    finally:
        connection.close()



def create_notifications_table():
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            IF OBJECT_ID(N'dbo.notifications', N'U') IS NULL
            BEGIN
                CREATE TABLE dbo.notifications (
                    notification_id UNIQUEIDENTIFIER NOT NULL
                        PRIMARY KEY DEFAULT NEWID(),

                    purchase_id NVARCHAR(50) NOT NULL,

                    customer_id NVARCHAR(50) NOT NULL,

                    status NVARCHAR(30) NOT NULL,

                    message NVARCHAR(500) NOT NULL,

                    created_at DATETIME2 NOT NULL
                        DEFAULT SYSUTCDATETIME(),

                    CONSTRAINT FK_notifications_purchases
                        FOREIGN KEY (purchase_id)
                        REFERENCES dbo.purchases(purchase_id),

                    CONSTRAINT FK_notifications_customers
                        FOREIGN KEY (customer_id)
                        REFERENCES dbo.customers(customer_id)
                )
            END
        """)

        connection.commit()

        print("Notifications table is ready.")

    finally:
        connection.close()


        
if __name__ == "__main__":
    create_database()
    create_base_tables()
    create_purchases_table()
    create_payments_table()
    create_allocations_table()
    create_notifications_table()