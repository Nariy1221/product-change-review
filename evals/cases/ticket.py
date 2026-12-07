def send(ticket, provider):
    ticket["job"] = provider.enqueue(ticket["id"])
    ticket["status"] = "Delivered"


def receipt(ticket, event):
    if event["kind"] == "delivered":
        ticket["analytics"].append(event["id"])


def list_label(ticket):
    return ticket["status"]
