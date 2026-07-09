import subprocess

def open_app(app):

    subprocess.run(["open", "-a", app])
    