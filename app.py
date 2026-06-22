from flask import Flask, render_template, request,redirect
import sqlite3

app = Flask(__name__)
conn = sqlite3.connect("jobportal.db", check_same_thread=False)

cursor = conn.cursor()

print("Database Connected")

cursor.execute("""
CREATE TABLE IF NOT EXISTS workers(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    password TEXT
)
""")

conn.commit()

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/company_register", methods=["GET", "POST"])
def company_register():

    if request.method == "POST":

        company_name = request.form["company_name"]
        email = request.form["email"]
        password = request.form["password"]

        print(company_name)

        return redirect("/company_login")

    return render_template("company_register.html")


@app.route("/company_login", methods=["GET", "POST"])
def company_login():

    if request.method == "POST":

        print("Button Clicked")

        email = request.form["email"]
        password = request.form["password"]

        return redirect("/company_portal")

    return render_template("company_login.html")

@app.route("/profile")
def profile():
    return render_template("profile.html")

@app.route("/edit_profile")
def edit_profile():
    return render_template("edit_profile.html")

@app.route("/login")
def login():
    return render_template("login.html")
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO users(name,email,password)
        VALUES(?,?,?)
        """, (name, email, password))

        conn.commit()
        conn.close()

        return redirect("/login")

    return render_template("register.html")

@app.route("/dashboard")
def dashboard():

    return render_template("dashboard.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")

@app.route("/upload_resume")
def upload_resume():
    return render_template("upload_resume.html")

@app.route("/upload_document")
def upload_document():
    return render_template("upload_document.html")

@app.route("/worker_details")
def worker_details():
    return render_template("worker_details.html")


@app.route("/company_portal")
def company_portal():
    return render_template("company_portal.html")

@app.route("/company_dashboard")
def company_dashboard():

    return render_template("company_dashboard.html")

@app.route("/admin_login", methods=["GET", "POST"])
def admin_login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        print("Admin Login Successful")

        return redirect("/admin_dashboard")

    return render_template("admin_login.html")



@app.route("/company_profile")
def company_profile():
    return render_template("company_profile.html")

@app.route("/company_jobs")
def company_jobs():
    return render_template("company_jobs.html")

@app.route("/edit_job", methods=["GET", "POST"])
def edit_job():

    if request.method == "POST":

        print("Edit Job Button Clicked")

        return "Job Updated Successfully"

    return render_template("edit_job.html")

@app.route("/upload_documents", methods=["GET", "POST"])
def upload_documents():

    if request.method == "POST":

        document = request.files["document"]

        print("Document Uploaded Successfully")

        return redirect("/dashboard")

    return render_template("upload_documents.html")


@app.route("/delete_job")
def delete_job():
    return render_template("delete_job.html")

@app.route("/city_filter", methods=["GET", "POST"])
def city_filter():

    if request.method == "POST":

        city = request.form["city"]

        print(city)

        return "City Filter Applied"

    return render_template("city_filter.html")
@app.route("/worker_login", methods=["GET", "POST"])
def worker_login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        print("Worker Login Successful")

        return redirect("/dashboard")

    return render_template("worker_login.html")

@app.route("/salary_filter")
def salary_filter():
    return render_template("salary_filter.html")

@app.route("/category_filter")
def category_filter():
    return render_template("category_filter.html")

@app.route("/search_jobs")
def search_jobs():
    return render_template("search_jobs.html")

@app.route("/cleaning_jobs")
def cleaning_jobs():
    return render_template("cleaning_jobs.html")

@app.route("/cooking_jobs")
def cooking_jobs():
    return render_template("cooking_jobs.html")

@app.route("/eldercare_jobs")
def eldercare_jobs():
    return render_template("eldercare_jobs.html")

@app.route("/driver_jobs")
def driver_jobs():
    return render_template("driver_jobs.html")

@app.route("/laundry_jobs")
def laundry_jobs():
    return render_template("laundry_jobs.html")

@app.route("/notifications")
def notifications():
    return render_template("notifications.html")

@app.route("/messages")
def messages():
    return render_template("messages.html")

@app.route("/admin_dashboard")
def admin_dashboard():
    return render_template("admin_dashboard.html")

@app.route("/admin_workers")
def admin_workers():
    workers = [
        {"name": "Ravi Kumar", "skill": "Driver", "city": "Delhi"},
        {"name": "Sita Devi", "skill": "Cooking", "city": "Bhopal"},
        {"name": "Aman Singh", "skill": "Cleaning", "city": "Indore"}
    ]
    return render_template("admin_workers.html", workers=workers)

@app.route("/image_companies")
def image_companies():
    companies = [
        {"name": "ABC Services", "image": "abc.png"},
        {"name": "HomeCare Pvt Ltd", "image": "homecare.png"},
        {"name": "Urban Helpers", "image": "urban.png"}
    ]
    return render_template("image_companies.html", companies=companies)

@app.route("/explore_jobs")
def explore_jobs():

    return render_template("explore_jobs.html")

@app.route("/cleaning_job")
def cleaning_job():

    return "<h1>Cleaning Job Page</h1>"


@app.route("/cooking_job")
def cooking_job():

    return "<h1>Cooking Job Page</h1>"


@app.route("/driver_job")
def driver_job():

    return "<h1>Driver Job Page</h1>"


@app.route("/eldercare_job")
def eldercare_job():

    return "<h1>Elder Care Job Page</h1>"

@app.route("/apply_job", methods=["GET", "POST"])
def apply_job():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        job = request.form["job"]

        print("Job Applied Successfully")

        return redirect("/dashboard")

    return render_template("apply_job.html")

@app.route("/admin_jobs")
def admin_jobs():
    jobs = [
        {"title": "House Cleaning", "city": "Bhopal", "salary": "12000"},
        {"title": "Cook", "city": "Indore", "salary": "15000"},
        {"title": "Driver", "city": "Delhi", "salary": "18000"}
    ]
    return render_template("admin_jobs.html", jobs=jobs)

@app.route("/logout")
def logout():
    return render_template("logout.html")



if __name__ == "__main__":
    app.run(debug=True)