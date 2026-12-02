import requests
import xml.etree.ElementTree as ET
from config import ITEMS_URL, ORDERS_SOAP_URL

SOAP_XML_PAYLOAD = """<soapenv:Envelope
xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/"
xmlns:ser="http://localhost:5000/service">
    <soapenv:Header/>
    <soapenv:Body>
        <ser:list_orders/>
    </soapenv:Body>
</soapenv:Envelope>"""

def fetch_items():
    response = requests.get(ITEMS_URL, timeout=10)
    response.raise_for_status()
    return response.json()

def fetch_orders_soap():
    response = requests.post(
        ORDERS_SOAP_URL,
        headers={"Content-Type": "text/xml"},
        data=SOAP_XML_PAYLOAD,
        timeout=10
    )
    response.raise_for_status()
    root = ET.fromstring(response.content)
    orders = []

    for element in root.iter():
        if element.tag.split("}")[-1] == "OrderSchema":
            order = {
                child.tag.split("}")[-1]: child.text
                for child in element
            }
            orders.append(order)

    return orders
