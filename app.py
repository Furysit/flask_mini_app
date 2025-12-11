from livereload import Server
from app import app

if __name__ == "__main__":
        app.debug = True  
        # server = Server(app.wsgi_app)
        # server.watch("app/templates/*.html")
        # server.watch("app/static/css/*.css")
        # server.serve(host="127.0.0.1", port=8888, liveport=None)
        app.run("127.0.0.1", 8888)