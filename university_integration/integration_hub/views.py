# integration_hub/views.py
import requests
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def get_unified_student_profile(request, student_id):
    base_url = "http://127.0.0.1:8000/api"


    student_req = requests.get(f"{base_url}/students/?student_id={student_id}")
    library_req = requests.get(f"{base_url}/library/?student_id={student_id}")
    payment_req = requests.get(f"{base_url}/payments/?student_id={student_id}")


    student_data = student_req.json()[0] if student_req.json() else {}
    library_data = library_req.json()[0] if library_req.json() else {}
    payment_data = payment_req.json()[0] if payment_req.json() else {}

    unified_profile = {
        "integration_status": "Success",
        "student_profile": {
            "id": student_data.get("student_id", student_id),
            "full_name": student_data.get("name", "Not Found"),
            "program": student_data.get("course", "Not Found")
        },
        "clearance_status": {
            "library_fines_active": library_data.get("has_fines", False),
            "library_amount_due": library_data.get("amount_due", "0.00")
        },
        "financial_status": {
            "latest_payment_amount": payment_data.get("amount_paid", "0.00"),
            "payment_date": payment_data.get("date_paid", "No records")
        }
    }

    return Response(unified_profile)