# 📚 Library CRUD API

A comprehensive CRUD API for managing a library system built with **FastAPI**, **MongoDB**, and a clean **layered architecture** with separate repositories.

---

## 🏗️ Project Architecture

The project follows a multi-layered architecture pattern:

```
app/
├── main.py                    # FastAPI application entry point
├── client_layer/              # Frontend (HTML/CSS/JS)
│   └── index.html
├── controller_layer/          # API endpoints (routers)
│   ├── book_controller.py
│   ├── author_controller.py
│   └── member_controller.py
├── services_layer/            # Business logic
│   ├── book_service.py
│   ├── author_service.py
│   ├── member_service.py
│   └── commands/              # Command objects (DTOs)
│       ├── book_commands.py
│       ├── author_commands.py
│       └── member_commands.py
└── repository_layer/          # Data access layer
    └── mongo_repo/
        ├── book_repo.py
        ├── author_repo.py
        └── member_repo.py
```

### Architecture Benefits:
- **Separation of Concerns**: Each layer has a single responsibility
- **Reusability**: Services can be used by multiple controllers
- **Testability**: Each layer can be tested independently
- **Maintainability**: Easy to modify and extend
- **Database Independence**: Repository pattern isolates data access logic

---

## 🚀 Features

### Book Management
- ✅ Create new books
- ✅ Read book details
- ✅ Update book information
- ✅ Delete books
- ✅ List all books

### Author Management
- ✅ Create new authors
- ✅ Read author details
- ✅ Update author information
- ✅ Delete authors
- ✅ List all authors

### Member Management
- ✅ Create new members
- ✅ Read member details
- ✅ Update member information
- ✅ Delete members
- ✅ List all members

---

## 📋 Prerequisites

- Python 3.12+
- MongoDB 4.0+ (running on `mongodb://localhost:27017/`)
- pip or conda package manager

---

## 🔧 Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd 1.1_CURD_library_Project
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -e .
   ```

   Or manually:
   ```bash
   pip install fastapi uvicorn pymongo pydantic
   ```

4. **Ensure MongoDB is running**:
   ```bash
   # On Linux/Mac
   mongod
   
   # Or use Docker
   docker run -d -p 27017:27017 --name mongodb mongo
   ```

---

## 🎯 Running the Application

From the project root directory:

```bash
cd app
uvicorn main:app --reload
```

The API will be available at: `http://localhost:8000`

### API Documentation:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

---

## 📡 API Endpoints

### Books
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/books/` | Create a new book |
| GET | `/books/` | List all books |
| GET | `/books/{book_id}` | Get book details |
| PUT | `/books/{book_id}` | Update a book |
| DELETE | `/books/{book_id}` | Delete a book |

### Authors
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/authors/` | Create a new author |
| GET | `/authors/` | List all authors |
| GET | `/authors/{author_id}` | Get author details |
| PUT | `/authors/{author_id}` | Update an author |
| DELETE | `/authors/{author_id}` | Delete an author |

### Members
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/members/` | Create a new member |
| GET | `/members/` | List all members |
| GET | `/members/{member_id}` | Get member details |
| PUT | `/members/{member_id}` | Update a member |
| DELETE | `/members/{member_id}` | Delete a member |

---

## 📚 Example Requests

### Create a Book
```bash
curl -X POST "http://localhost:8000/books/" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Python Programming",
    "author": "Ahmed Ali",
    "isbn": "978-3-16-148410-0"
  }'
```

### Get All Books
```bash
curl "http://localhost:8000/books/"
```

### Update a Book
```bash
curl -X PUT "http://localhost:8000/books/{book_id}" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Advanced Python",
    "author": "Updated Author",
    "isbn": "978-3-16-148410-1"
  }'
```

### Delete a Book
```bash
curl -X DELETE "http://localhost:8000/books/{book_id}"
```

---

## 🗄️ Database Schema

### Books Collection
```json
{
  "_id": "ObjectId",
  "title": "string",
  "author": "string",
  "isbn": "string"
}
```

### Authors Collection
```json
{
  "_id": "ObjectId",
  "name": "string"
}
```

### Members Collection
```json
{
  "_id": "ObjectId",
  "name": "string"
}
```

---

## 🛠️ Project Structure Explanation

### Controller Layer (`controller_layer/`)
- Handles HTTP requests and responses
- Validates input using Pydantic models
- Routes requests to appropriate services
- Returns JSON responses

### Services Layer (`services_layer/`)
- Contains business logic
- Validates business rules
- Coordinates between controllers and repositories
- Uses Command objects (DTOs) for input validation

### Repository Layer (`repository_layer/mongo_repo/`)
- Handles all database operations
- Converts between domain objects and database objects
- Manages MongoDB ObjectId conversion
- Provides CRUD operations

---

## 📝 Error Handling

The API returns appropriate HTTP status codes:
- **400 Bad Request**: Invalid input data
- **404 Not Found**: Resource not found
- **500 Internal Server Error**: Server-side errors

Error responses include descriptive messages:
```json
{
  "detail": "Book not found!"
}
```

---

## 🔐 Future Enhancements

- [ ] Add JWT authentication
- [ ] Implement authorization roles
- [ ] Add logging system
- [ ] Create unit and integration tests
- [ ] Add API versioning
- [ ] Implement caching
- [ ] Add data validation and sanitization
- [ ] Create frontend dashboard
- [ ] Add database migration support
- [ ] Implement pagination for list endpoints

---

## 📄 Dependencies

```toml
fastapi>=0.104.0     # Web framework
uvicorn>=0.24.0      # ASGI server
pymongo>=4.6.0       # MongoDB driver
pydantic>=2.5.0      # Data validation
```

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📞 Support

For issues and questions, please open an issue on the repository.

---

## 📜 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

**Happy Coding! 🎉**
