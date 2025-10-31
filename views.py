from rest_framework import viewsets
from .models import ItensMercadoria, Tipo
from .serializers import ItensMercadoriaSerializer, TipoSerializer

class TipoViewSet(viewsets.ModelViewSet):
    queryset = Tipo.objects.all()
    serializer_class = TipoSerializer

class ItensMercadoriaViewSet(viewsets.ModelViewSet):
    queryset = ItensMercadoria.objects.all()
    serializer_class = ItensMercadoriaSerializer
