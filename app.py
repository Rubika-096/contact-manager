from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Temporary storage for contacts
contacts = []

# Home page - Display contacts
@app.route("/")
def home():
    search = request.args.get("search", "")

    if search:
        filtered_contacts = []

        for contact in contacts:
            if (search.lower() in contact["name"].lower()
                or search in contact["phone"]):
                filtered_contacts.append(contact)
    else:
        filtered_contacts = contacts

    return render_template(
        "index.html",
        contacts=filtered_contacts,
        search=search
    )


# Add a new contact
@app.route("/add", methods=["POST"])
def add_contact():
    name = request.form.get("name", "").strip()
    phone = request.form.get("phone", "").strip()
    email = request.form.get("email", "").strip()

    if name and phone:
        contact = {
            "id": len(contacts) + 1,
            "name": name,
            "phone": phone,
            "email": email
        }

        contacts.append(contact)

    return redirect(url_for("home"))


# Delete a contact
@app.route("/delete/<int:contact_id>")
def delete_contact(contact_id):
    global contacts

    contacts = [
        contact for contact in contacts
        if contact["id"] != contact_id
    ]

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)