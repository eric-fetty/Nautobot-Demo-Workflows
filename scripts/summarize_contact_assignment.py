"""Summarize a point-of-contact run. Always runs at the end and never writes to Nautobot."""

PARAMETERS = {
    "device": {"type": "object", "model": "dcim.Device", "required": True},
    "planned": {"type": "string", "required": False, "help": "Contact name from the plan step."},
    "applied": {"type": "boolean", "required": False, "default": False},
}


def run(params):
    """Print whether the assignment was planned only or recorded."""
    from nautobot.dcim.models import Device

    from scripts.lib.params import as_bool, as_text

    device = Device.objects.get(pk=params["device"])
    planned = as_text(params.get("planned")) or "(no plan)"
    if as_bool(params.get("applied")):
        summary = f"{device.name}: point of contact {planned} was recorded."
    else:
        summary = f"{device.name}: point of contact {planned} was planned only. Nothing was written."
    print(summary)
    return {"device": device.name, "summary": summary}
