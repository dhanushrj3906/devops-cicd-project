from flask import Flask
app = Flask(__name__)
@app.route("/")
def home():
    return """
    <center>
    <h1>Welcome to DevOps CI/CD Project!</h1>
    <h3>This application demonstrates the successful integration of Git, GitHub, Jenkins, and Docker to automate 
the software development, testing, and deployment process, ensuring faster delivery, 
improved reliability, and efficient application management.</h3>
    <h4>Application deployed successfully.</h4>
    </center>
     """
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
