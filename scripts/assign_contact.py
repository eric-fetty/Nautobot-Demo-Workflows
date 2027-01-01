"""Record a device's point of contact as a note on the device. Runs only inside the Apply changes block."""

PARAMETERS = {
    "device": {"type": "object", "model": "dcim.Device", "required": True},
    "contact": {"type": "object", "model": "extras.Contact", "required": True},
}


def run(params):
    """Add a note on the device naming its point of contact."""
    from nautobot.dcim.models import Device
    from nautobot.extras.models import Contact, Note

    device = Device.objects.get(pk=params["device"])
    contact = Contact.objects.get(pk=params["contact"])
    message = f"Point of contact: {contact.name}" + (f" <{contact.email}>" if contact.email else "")
    Note.objects.create(assigned_object=device, note=message)
    print(f"Added a note on {device.name}: {message}")
    return {"device": device.name, "contact": contact.name, "note": message}
