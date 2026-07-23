# Flask MySQL Docker Compose

A Flask web app connected to a MySQL database, both running together using Docker Compose.

## 🧰 Tech Stack
- Python (Flask)
- MySQL 8.0
- Docker Compose

## 📁 Project Structure
```
flask-mysql-docker-compose/
├── app.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── .dockerignore
```

## 🔑 Local Database Credentials (for development only)
| Key | Value |
|---|---|
| Host | `db` (inside Docker network) / `localhost` (from host machine) |
| Port | `3306` |
| Username | `root` |
| Password | `mypassword123` |
| Database | `myappdb` |

> ⚠️ These are local development credentials only, defined in `docker-compose.yml`. Never use hardcoded credentials like this in a production setup — use environment variables or a secrets manager instead.

## 🚀 How to Run Locally

### 1. Clone the repo
```bash
git clone https://github.com/javeriadevops/flask-mysql-docker-compose.git
cd flask-mysql-docker-compose
```

### 2. Start both containers
```bash
docker-compose up --build
```

### 3. Open in browser
```
http://localhost:5000
```

### 4. Check the database connection
```
http://localhost:5000/db-check
```

### 5. Access the MySQL container directly (optional)
```bash
docker exec -it flask-mysql-docker-compose-db-1 mysql -u root -p
```
Enter password: `mypassword123`

```sql
SHOW DATABASES;
USE myappdb;
SHOW TABLES;
```

### 6. Stop the containers
```bash
docker-compose down
```

## 📚 What This Project Demonstrates
- Running multiple containers together with Docker Compose
- Container-to-container networking (service name as hostname)
- Handling startup timing issues with retry logic
- Using Docker Compose `healthcheck` to wait for service readiness
- Connecting a Flask app to a MySQL database

## 👩‍💻 Author
**Javeria Saeed (Jiuu)**
GitHub: [javeriadevops](https://github.com/javeriadevops)
