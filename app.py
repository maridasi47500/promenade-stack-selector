from flask import Flask, render_template, request
from yourappdb import query_db, get_db
from flask import g

app = Flask(__name__)
def init_db():
    with app.app_context():
        db = get_db()
        with app.open_resource('schema.sql', mode='r') as f:
            db.cursor().executescript(f.read())
        db.commit()
init_db()

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

@app.route("/")
def hello_world():
    user = query_db('select * from contacts')
    the_username = "anonyme"
    one_user = query_db('select * from contacts where first_name = ?',
                [the_username], one=True)
    return render_template("hey.html", users=user, one_user=one_user, the_title="my title")
@app.route("/add_one_frontend", methods=["GET","POST"])
def add_one_frontend():

    if request.method == 'POST':

        the_username = "anonyme"
        one_user = query_db("insert into frontend (name) values (:name)",request.form)
        user = query_db('select * from frontend')
        return render_template("frontendform.html", frontends=user, one_user=one_user, the_title="add new frontend")
    user = query_db('select * from frontend')
    one_user = query_db("select * from frontend limit 1", one=True)
    return render_template("frontendform.html", frontends=user, one_user=one_user, the_title="add new frontend")

@app.route("/add_one_backend", methods=["GET","POST"])
def add_one_backend():

    if request.method == 'POST':

        the_username = "anonyme"
        one_user = query_db("insert into backend (name) values (:name)",request.form)
        user = query_db('select * from backend')
        return render_template("backendform.html", backends=user, one_user=one_user, the_title="add new backend")
    user = query_db('select * from backend')
    one_user = query_db("select * from backend limit 1", one=True)
    return render_template("backendform.html", backends=user, one_user=one_user, the_title="add new backend")

@app.route("/add_one_base", methods=["GET","POST"])
def add_one_base():

    if request.method == 'POST':

        the_username = "anonyme"
        one_user = query_db("insert into base (name) values (:name)",request.form)
        user = query_db('select * from base')
        return render_template("baseform.html", bases=user, one_user=one_user, the_title="add new base")
    user = query_db('select * from base')
    one_user = query_db("select * from base limit 1", one=True)
    return render_template("baseform.html", bases=user, one_user=one_user, the_title="add new base")

@app.route("/add_one_stack", methods=["GET","POST"])
def add_one_stack():

    if request.method == 'POST':

        the_username = "anonyme"
        one_user = query_db("insert into stack (backend_id,frontend_id,base_id) values (:backend_id,:frontend_id,:base_id)",request.form)
        user = query_db('select * from stack')
        return render_template("stackform.html", stacks=user, one_user=one_user, the_title="add new stack")
    user = query_db('select * from stack')
    one_user = query_db("select * from stack limit 1", one=True)
    return render_template("stackform.html", stacks=user, one_user=one_user, the_title="add new stack")

@app.route("/add_one_session", methods=["GET","POST"])
def add_one_session():

    if request.method == 'POST':

        the_username = "anonyme"
        one_user = query_db("insert into session (name,stack_id,environnement_id,duree) values (:name,:stack_id,:environnement_id,:duree)",request.form)
        user = query_db('select * from session')
        return render_template("sessionform.html", sessions=user, one_user=one_user, the_title="add new session")
    user = query_db('select * from session')
    one_user = query_db("select * from session limit 1", one=True)
    return render_template("sessionform.html", sessions=user, one_user=one_user, the_title="add new session")

@app.route("/add_one_user", methods=["GET","POST"])
def add_one_user():

    if request.method == 'POST':

        the_username = "anonyme"
        one_user = query_db("insert into user (username,phone,country_id,email) values (:username,:phone,:country_id,:email)",request.form)
        user = query_db('select * from user')
        return render_template("userform.html", users=user, one_user=one_user, the_title="add new user")
    user = query_db('select * from user')
    one_user = query_db("select * from user limit 1", one=True)
    return render_template("userform.html", users=user, one_user=one_user, the_title="add new user")

@app.route("/add_one_post", methods=["GET","POST"])
def add_one_post():

    if request.method == 'POST':

        the_username = "anonyme"
        one_user = query_db("insert into post (title,content,user_id,session_id) values (:title,:content,:user_id,:session_id)",request.form)
        user = query_db('select * from post')
        return render_template("postform.html", posts=user, one_user=one_user, the_title="add new post")
    user = query_db('select * from post')
    one_user = query_db("select * from post limit 1", one=True)
    return render_template("postform.html", posts=user, one_user=one_user, the_title="add new post")

