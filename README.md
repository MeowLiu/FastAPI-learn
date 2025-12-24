# FastAPI Learning Application

This is a comprehensive example of a FastAPI application that demonstrates fundamental API concepts including path parameters, query parameters, request/response models, and enum usage. The application is designed to help beginners understand FastAPI development patterns and best practices.

## Features

- **HTTP Middleware**: Demonstrates request/response processing with logging capabilities
- **Path Parameters**: Accepts dynamic values in URL paths with validation
- **Query Parameters**: Processes additional parameters passed in the URL
- **Request/Response Models**: Uses Pydantic models for data validation and serialization
- **Enum Usage**: Implements enum-based field validation
- **Dependency Injection**: Shows how to reuse common logic across endpoints
- **File Serving**: Demonstrates how to return static files as responses

## Project Structure

```text
FastAPI-learn/
├── main.py          # Main FastAPI application
├── file.txt         # Sample file for file serving example
├── README.md        # This file
├── pyproject.toml   # Project dependencies
└── uv.lock          # Lock file for dependencies
```

## Setup and Installation

1. Ensure you have Python and uv installed on your system
2. Install the required dependencies:
   ```bash
   uv add fastapi uvicorn pydantic
   ```
   Or, if dependencies are defined in pyproject.toml:
   ```bash
   uv sync
   ```
3. Run the application:
   ```bash
   uv run python main.py
   ```
   Or using the module flag:
   ```bash
   uv run -m main
   ```
4. The application will start at `http://127.0.0.1:8000`

## Application Components

### Middleware

The application includes HTTP middleware that intercepts all requests and responses. This middleware:

- Logs messages before and after request processing
- Demonstrates the execution flow of middleware
- Shows how to implement cross-cutting concerns such as logging, authentication, and response modification

### Enum Definition

The `Gender` enum defines possible gender values:
- `MALE`: Represents male gender with value "male"
- `FEMALE`: Represents female gender with value "female"
- `UNKNOWN`: Represents unknown or prefer not to say with value "unknown"

### Data Model

The `User` model defines the structure for user data:

```python
class User(BaseModel):
    uuid: int = Field(default=0, gt=-1)  # Unique identifier (must be > -1)
    name: str = Field(default="Joans")   # Name with default value
    gender: Gender = Field(default=Gender.UNKNOWN)  # Gender using enum
```

### Common Logic Dependency

The `commom_logic()` function demonstrates FastAPI's dependency injection system by providing reusable functionality that can be shared across multiple endpoints.

## API Endpoints

### GET /file

Returns a static file response containing the contents of `file.txt`.

```bash
curl http://127.0.0.1:8000/file
```

**Important**: This route is defined before the dynamic route to ensure proper routing precedence.

### GET /{id}

Retrieves a user by ID with path and query parameter validation:

- **Path Parameter**: `id` (integer) - Must be greater than 2
- **Query Parameter**: `limit` (integer) - Must be greater than 2

```bash
curl "http://127.0.0.1:8000/5?limit=10"
```

### POST /

Creates a new user by accepting a JSON payload in the request body:

```bash
curl -X POST http://127.0.0.1:8000/ \
  -H "Content-Type: application/json" \
  -d '{"uuid": 5, "name": "Jane Smith", "gender": "female"}'
```

## Key FastAPI Concepts Demonstrated

### Path Parameters

Path parameters are defined using type hints and validation constraints:

```python
id: int = Path(gt=2)  # Path parameter with validation
```

### Query Parameters

Query parameters are defined similarly with validation:

```python
limit: int = Query(gt=2)  # Query parameter with validation
```

### Request/Response Models

Pydantic models provide automatic validation and serialization:

```python
response_model=User  # Specifies the expected response model
```

### Dependency Injection

Dependencies are injected using the `Depends()` function:

```python
common_logic: None = Depends(commom_logic)
```

### File Responses

The `FileResponse` class handles file delivery with appropriate headers:

```python
response_class=FileResponse
```

## Validation

The application implements several validation rules:

- `uuid` must be greater than -1
- `id` path parameter must be greater than 2
- `limit` query parameter must be greater than 2
- `gender` must be one of the allowed enum values

## Testing the API

You can test the API endpoints using curl or any HTTP client:

1. **Get user by ID**: `GET /5?limit=5`
2. **Create new user**: `POST /` with JSON body
3. **Get file**: `GET /file`

## File Serving

The application demonstrates how to serve static files using FastAPI's `FileResponse`. The `/file` endpoint returns the contents of `file.txt` with appropriate HTTP headers.

## Development Features

When running with `uvicorn.run(reload=True)`, the application automatically reloads when code changes are detected, making development more efficient.

## Best Practices Demonstrated

- Proper use of Pydantic models for data validation
- Middleware implementation for cross-cutting concerns
- Dependency injection for reusable logic
- Proper error handling and validation
- Clean, documented code structure
- Type hints for better code maintainability
- Proper separation of concerns

## Learning Outcomes

By studying this application, developers will learn:

- How to create FastAPI applications with multiple endpoints
- How to use path and query parameters with validation
- How to implement and use middleware
- How to create and use Pydantic models for request/response validation
- How to implement dependency injection
- How to serve static files
- How to structure a FastAPI application for maintainability
- How to implement proper validation and error handling

## Additional Resources

For more information about FastAPI, visit the [official documentation](https://fastapi.tiangolo.com/).
