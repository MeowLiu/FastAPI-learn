"""
FastAPI Learning Application

This is a simple FastAPI application that demonstrates basic API functionality.
It includes examples of path parameters, query parameters, request/response models,
and enum usage to help beginners understand FastAPI concepts.
"""

from pydantic import BaseModel, Field
from enum import Enum
from fastapi import FastAPI, Path, Query, Request, Depends
from fastapi.responses import FileResponse, Response
from typing import Callable, Awaitable

import uvicorn

# Create a FastAPI application instance
# This is the main entry point for our API
app = FastAPI()


@app.middleware("http")
async def add_middleware(
    request: Request, call_next: Callable[[Request], Awaitable[Response]]
) -> Response:
    """
    HTTP Middleware for Request Processing

    This middleware intercepts all HTTP requests and responses to perform
    pre-processing and post-processing operations. It demonstrates the
    fundamental functionality of FastAPI middleware.

    Middleware is a function that processes requests before they reach
    the actual route handlers and processes responses after the route
    handlers have completed. It allows for cross-cutting concerns such as:

    - Authentication and authorization checks
    - Logging and monitoring
    - Request/response modification
    - Error handling
    - Performance measurement
    - Adding custom headers

    Args:
        request (Request): The incoming HTTP request object that contains
                          information about the client request including
                          headers, path, query parameters, etc.
        call_next (Callable[[Request], Awaitable[Response]]): A function
                          that calls the next middleware in the chain or
                          the route handler if no more middleware exists.
                          This allows the middleware to control when and
                          how the request is processed.

    Returns:
        Response: The HTTP response object that will be sent back to the client.
                 The middleware can modify this response before returning it.

    Example Usage:
        This middleware currently logs messages before and after the request
        processing to demonstrate the middleware execution flow.
    """
    print("Middleware executed before request")
    response = await call_next(request)
    print("Middleware executed after request")

    return response


class Gender(Enum):
    """
    Gender Enum Class

    This class defines possible gender values that can be used in the User model.
    Enums help ensure that only valid values are accepted for a field.

    Attributes:
        MALE: Represents male gender with value "male"
        FEMALE: Represents female gender with value "female"
        UNKNOWN: Represents unknown or prefer not to say with value "unknown"
    """

    MALE = "male"
    FEMALE = "female"
    UNKNOWN = "unknown"


class User(BaseModel):
    """
    User Model Class

    This Pydantic model defines the structure and validation rules for a User object.
    It is used for both request bodies (when creating/updating users) and response
    bodies (when returning user data from the API).

    Pydantic models provide automatic validation, serialization, and documentation
    for API requests and responses.

    Attributes:
        uuid (int): Unique identifier for the user. Must be greater than -1.
                   Default value is 0.
        name (str): Name of the user. Default value is "Joans".
        gender (Gender): Gender of the user, using the Gender enum.
                        Default value is Gender.UNKNOWN.
    """

    uuid: int = Field(
        default=0, gt=-1
    )  # gt=-1 means "greater than -1", so valid values are 0, 1, 2, etc.
    name: str = Field(default="Joans")  # Default name if not provided
    gender: Gender = Field(default=Gender.UNKNOWN)  # Default gender if not provided


async def commom_logic() -> None:
    """
    Common Logic Dependency Function

    This function implements shared logic that can be injected into multiple
    endpoints using FastAPI's dependency injection system. It demonstrates
    how to create reusable functionality that can be applied across different
    route handlers.

    Dependency injection allows for:
    - Code reuse across multiple endpoints
    - Separation of concerns
    - Easier testing of individual components
    - Centralized common operations (e.g., authentication, logging)

    This specific dependency currently prints a message to demonstrate
    when the dependency is executed, but in a real application it could
    perform operations like authentication checks, database connections,
    or logging.

    Returns:
        None: This dependency doesn't return a value, it just performs
              side effects (like printing to console).
    """
    print("This is common logic for multiple endpoints")


@app.get("/file", response_class=FileResponse)
async def get_file(common_logic: None = Depends(commom_logic)) -> FileResponse:
    """
    Retrieve a file (GET endpoint)

    This endpoint demonstrates how to return a file response in FastAPI.
    It returns a static file named 'file.txt' from the application root directory.

    Dependencies:
        common_logic: A dependency that executes common logic before the endpoint
                     runs, demonstrating FastAPI's dependency injection system.

    Important Note:
        This route is placed before the '/{id}' route to ensure proper routing.
        In FastAPI, route order matters - more specific routes should be defined
        before more general ones. If this route was placed after '/{id}',
        requests to '/file' would be incorrectly handled by the '/{id}' route
        since 'file' would be interpreted as the 'id' path parameter.

    Returns:
        FileResponse: A file response containing the contents of 'file.txt'

    Example Usage:
        GET /file
        Would return the contents of 'file.txt' with appropriate file headers

    FileResponse:
        FileResponse is a FastAPI class that handles file delivery with
        appropriate headers (Content-Type, Content-Length, etc.) and supports
        range requests for large files.
    """

    return FileResponse("file.txt")


@app.get("/{id}", response_model=User)
async def get_user(
    id: int = Path(gt=2),
    limit: int = Query(gt=2),
    common_logic: None = Depends(commom_logic),
) -> User:
    """
    Retrieve a user by ID (GET endpoint)

    This endpoint demonstrates how to define path parameters and query parameters
    in FastAPI. It returns a User object based on the provided ID.

    Dependencies:
        common_logic: A dependency that executes common logic before the endpoint
                     runs, demonstrating FastAPI's dependency injection system.

    Path Parameters:
        id (int): The user ID provided in the URL path. Must be greater than 2
                 due to the validation constraint (gt=2).

    Query Parameters:
        limit (int): A query parameter that limits the number of results.
                    Must be greater than 2 due to the validation constraint (gt=2).
                    Example: /5?limit=5

    Returns:
        User: A User object with predefined values (uuid=1, name="jonas")

    Example Usage:
        GET /5?limit=10
        Would call this function with id=5 and limit=10

    Note: This is a mock endpoint that returns hardcoded values for demonstration.
    In a real application, this would typically fetch data from a database.
    """
    return User(uuid=1, name="jonas")


@app.post("/", response_model=User)
async def post_user(user: User):
    """
    Create a new user (POST endpoint)

    This endpoint demonstrates how to accept a request body using a Pydantic model.
    It receives a User object in the request body, validates it against the User model,
    and returns the same User object in the response.

    Request Body:
        user (User): A JSON object representing the user to be created.
                    Must conform to the User model structure and validation rules.
                    Example: {"uuid": 1, "name": "John Doe", "gender": "male"}

    Returns:
        User: The same User object that was sent in the request body

    Example Usage:
        POST /
        Request Body: {"uuid": 5, "name": "Jane Smith", "gender": "female"}
        Response: {"uuid": 5, "name": "Jane Smith", "gender": "female"}

    Validation:
        - uuid must be greater than -1 (as defined in the User model)
        - gender must be one of the valid values from the Gender enum
        - All required fields must be provided (unless they have defaults)
    """
    return user


if __name__ == "__main__":
    """
    Application Entry Point

    This block runs when the script is executed directly (not imported as a module).
    It starts the Uvicorn ASGI server to serve the FastAPI application.

    Parameters:
        app="main:app": Specifies the application to run (the 'app' variable in 'main.py')
        reload=True: Enables auto-reload when code changes are detected (useful for development)
    """
    uvicorn.run(app="main:app", reload=True)
