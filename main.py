from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

app = FastAPI()

@app.get("/")
def home():
    logger.info("START: home() function called")
    result = {"message": "Hi! Welcome to FastAPI"}
    logger.info("END: home() function completed")
    return result

@app.get("/hello/{name}")
def hello(name: str):
    logger.info(f"START: hello() function called with name={name}")
    result = {"message": f"Hello, {name}!"}
    logger.info(f"END: hello() function completed for name={name}")
    return result

@app.get("/web")
def web_page():
    logger.info("START: web_page() function called")
    html_content = """
    <html>
        <head><title>FastAPI Demo</title></head>
        <body>
            <h1>Hi from FastAPI! 👋</h1>
            <img src="https://fastapi.tiangolo.com/img/logo-margin/logo-teal.png" width="300">
            <p>This is a simple FastAPI application</p>
        </body>
    </html>
    """
    logger.info("END: web_page() function completed")
    return HTMLResponse(content=html_content)

@app.get("/info")
def info():
    logger.info("START: info() function called")
    result = {
        "app": "FastAPI Demo",
        "version": "1.0",
        "status": "running"
    }
    logger.info("END: info() function completed")
    return result
