# Stage 1: Build stage to install dependencies
FROM python:3.13-slim as builder

# Install uv, the Python package installer
RUN pip install uv

# Create and set the working directory
WORKDIR /app

# Copy the project definition file
COPY pyproject.toml ./

# Install dependencies into a virtual environment using pyproject.toml
# This caches the dependencies in a separate layer
RUN uv venv && \
    . .venv/bin/activate && \
    uv pip sync pyproject.toml

# Stage 2: Final application stage
FROM python:3.13-slim

# Set the working directory
WORKDIR /app

# Copy the virtual environment with dependencies from the builder stage
COPY --from=builder /app/.venv ./.venv

# Set the PATH to include the virtual environment's bin directory
ENV PATH="/app/.venv/bin:$PATH"

# Copy the application source code
COPY ./src ./src
COPY ./config ./config

# Set the command to run the main application
CMD ["python", "src/main.py"]