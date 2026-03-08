# System Rest: Interactive Art Space Generator

A streamlined Python generator that builds a localized, containerized React environment for an interactive digital art piece.

## Overview
This project centers around a single generator script (`fib.py`). When executed, it dynamically constructs a complete React application architecture alongside the necessary Docker configuration files to run it cleanly on any system. 

The resulting frontend application, "System Rest," is a reactive canvas that fluidly shifts background colors based on user mouse coordinates.

## Tech Stack
* **Python:** For dynamic environment generation and templating.
* **Docker:** For isolated, reliable deployment and dependency management.
* **React / Node.js:** For rendering the interactive frontend canvas.

## Prerequisites
Ensure the following tools are installed on your host machine:
* Python 3.x
* Docker

## Quick Start

**1. Generate the environment**
Run the generator script to build out the project files:
```bash
python3 fib.py
```
*This creates a new directory named `interactive_art_space`.*

**2. Build the Docker image**
Navigate into the newly generated folder and build the container:
```bash
cd interactive_art_space
sudo docker build -t art-app .
```

**3. Launch the container**
Start the application and map the internal server to your local machine:
```bash
sudo docker run -it -p 3000:3000 art-app
```

**4. View the art piece**
Open your web browser and navigate to:
**`http://localhost:3000`**

## Generated Project Structure
Executing `fib.py` produces the following directory tree:
```text
interactive_art_space/
├── .dockerignore
├── Dockerfile
├── package.json
├── public/
│   └── index.html
└── src/
    ├── App.js
