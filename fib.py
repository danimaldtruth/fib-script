import os

def build_art_environment():
    project_name = "interactive_art_space"
    
    os.makedirs(f"{project_name}/public", exist_ok=True)
    os.makedirs(f"{project_name}/src", exist_ok=True)
    
    dockerfile_content = """
FROM node:18-alpine
WORKDIR /app
COPY package.json ./
RUN npm install
COPY . .
EXPOSE 3000
CMD ["npm", "start"]
    """
    with open(f"{project_name}/Dockerfile", "w") as f:
        f.write(dockerfile_content.strip())

    dockerignore_content = """
node_modules
npm-debug.log
    """
    with open(f"{project_name}/.dockerignore", "w") as f:
        f.write(dockerignore_content.strip())
        
    package_json = """
{
  "name": "art-space",
  "version": "1.0.0",
  "private": true,
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "react-scripts": "5.0.1"
  },
  "scripts": {
    "start": "react-scripts start"
  },
  "browserslist": {
    "development": [
      "last 1 chrome version",
      "last 1 firefox version",
      "last 1 safari version"
    ]
  }
}
    """
    with open(f"{project_name}/package.json", "w") as f:
        f.write(package_json.strip())

    index_html_content = """
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>System Rest Art</title>
    <style>
      body { margin: 0; padding: 0; overflow: hidden; background-color: #222; }
    </style>
  </head>
  <body>
    <noscript>You need to enable JavaScript to run this app.</noscript>
    <div id="root"></div>
  </body>
</html>
    """
    with open(f"{project_name}/public/index.html", "w") as f:
        f.write(index_html_content.strip())

    app_js_content = """
import React, { useState } from 'react';

function App() {
  const [position, setPosition] = useState({ x: 0, y: 0 });

  const handleMouseMove = (e) => {
    setPosition({ x: e.clientX, y: e.clientY });
  };

  return (
    <div  
      onMouseMove={handleMouseMove}
      style={{
        backgroundColor: `rgb(${position.x % 255}, ${position.y % 255}, 150)`,
        height: '100vh',
        width: '100vw',
        display: 'flex',
        justifyContent: 'center',
        alignItems: 'center',
        transition: 'background-color 0.2s ease',
        cursor: 'crosshair'
      }}
    >
      <h1 style={{ color: 'white', fontWeight: 'lighter', letterSpacing: '4px', pointerEvents: 'none' }}>
        System Rest
      </h1>
      <div  
        style={{
          position: 'absolute',
          left: position.x - 25,
          top: position.y - 25,
          width: '50px',
          height: '50px',
          borderRadius: '50%',
          backgroundColor: 'rgba(255, 255, 255, 0.5)',
          pointerEvents: 'none'
        }}
      />
    </div>
  );
}

export default App;
    """
    with open(f"{project_name}/src/App.js", "w") as f:
        f.write(app_js_content.strip())

    index_js_content = """
import React from 'react';
import ReactDOM from 'react-dom/client';
import App from './App';

const root = ReactDOM.createRoot(document.getElementById('root'));
root.render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
);
    """
    with open(f"{project_name}/src/index.js", "w") as f:
        f.write(index_js_content.strip())
        
    print(f"Success. The '{project_name}' structure has been generated.")

if __name__ == "__main__":
    build_art_environment()
