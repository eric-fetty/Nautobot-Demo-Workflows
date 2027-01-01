"""Plan a device's point of contact. Never writes to Nautobot."""

CREATE_NEW = "__create__"

PARAMETERS = {
    "device": {"type": "object", "model": "dcim.Device", "required": True},
    "contact": {"type": "string", "required": True, "help": "Contact ID, or __create__ for a new contact."},
    "new_contact_name": {"type": "string", "required": False},
    "new_contact_email": {"type": "string", "required": False},
}


def run(params):
    """Return who the point of contact would be, existing or new."""
    from nautobot.dcim.models import Device
    from nautobot.extras.models import Contact

    from scripts.lib.params import as_text

    device = Device.objects.get(pk=params["device"])
    choice = as_text(params.get("contact"))
    if choice == CREATE_NEW:
        name = as_text(params.get("new_contact_name"))
        email = as_text(params.get("new_contact_email"))
        if not name:
            raise ValueError("A new contact needs a name.")
        contact, created = name, True
        print(f"Plan: create contact {name}{f' <{email}>' if email else ''} and make it the point of contact for {device.name}.")
    else:
        existing = Contact.objects.get(pk=choice)
        contact, created, email = existing.name, False, existing.email
        print(f"Plan: make {existing.name} the point of contact for {device.name}.")
    print("This step only plans. Nothing was written.")
    return {"device": device.name, "contact": contact, "email": email, "new_contact": created}
