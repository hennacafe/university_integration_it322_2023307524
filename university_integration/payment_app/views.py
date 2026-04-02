from rest_framework import viewsets
from .models import PaymentRecord
from .serializers import PaymentRecordSerializer

class PaymentRecordViewSet(viewsets.ModelViewSet):
    queryset = PaymentRecord.objects.all()
    serializer_class = PaymentRecordSerializer