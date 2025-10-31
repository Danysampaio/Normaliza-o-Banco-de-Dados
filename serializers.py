from rest_framework import serializers
from .models import ItensMercadoria, Tipo

class TipoSerializer(serializers.ModelSerializer):
    class Meta: 
        model = Tipo
        fields = ('id', 'descricao')

class ItensMercadoriaSerializer(serializers.ModelSerializer):
    tipo = TipoSerializer(read_only=True)  # Mostra os dados do tipo
    tipo_id = serializers.PrimaryKeyRelatedField(
        queryset=Tipo.objects.all(), source='tipo', write_only=True
    )
    class Meta:
        model = ItensMercadoria
        fields = ('preco', 'tipo', 'produto', 'codigo', 'tipo_id')