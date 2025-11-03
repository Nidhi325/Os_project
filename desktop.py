import threading
from app import app, init_files
import webview


def start_server():
    init_files()
    # Bind to localhost only
    app.run(host='127.0.0.1', port=5000, debug=False, use_reloader=False)


if __name__ == '__main__':
    t = threading.Thread(target=start_server, daemon=True)
    t.start()
    webview.create_window('Todo App', 'http://127.0.0.1:5000', width=1100, height=750)
    webview.start()
