from flask_app import app
from flask import render_template, session
from datetime import datetime

with app.test_request_context('/'):
    session['user_id'] = 1
    try:
        print('Rendering my_complaints.html...')
        html = render_template('my_complaints.html', complaints=[], now=datetime.now())
        print('Rendered OK, length=', len(html))
    except Exception as e:
        import traceback
        traceback.print_exc()
