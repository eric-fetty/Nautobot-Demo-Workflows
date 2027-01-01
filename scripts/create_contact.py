"""Create a contact chosen with Create New Contact. Runs only inside the Apply changes block."""

PARAMETERS = {
    "name": {"type": "string", "required": True},
    "email": {"type": "string", "required": False},
}


def run(params):
    """Create the contact, or reuse one that already has this name."""
    from nautobot.extras.models import Contact

    from scripts.lib.params import as_text

    name = as_text(params.get("name"))
    email = as_text(params.get("email"))
    if not name:
        raise ValueError("A new contact needs a name.")
    contact = Contact.objects.filter(name=name).first()
    if contact is None:
        contact = Contact.objects.create(name=name, email=email)
        print(f"Created contact {contact.name}.")
        created = True
    else:
        print(f"Contact {contact.name} already exists. Reusing it.")
        created = False
    return {"id": str(contact.pk), "name": contact.name, "created": created}
