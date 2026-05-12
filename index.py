from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template("home.html")

@app.route("/about")
def nosotros():
    return render_template("about.html")

@app.route("/services")
def servicios():
    return render_template("services.html")

@app.route("/contact")
def contacto():
    return render_template("contact.html")

if __name__ == '__main__':
    app.run(debug=True) 
    