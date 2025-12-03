from rest_framework import serializers
from .models import Unidade, Sala, Status, Bem

class UnidadeSerializer (serializers.ModelSerializer):
class Meta:
    model = Unidade
    fields = "_all_"

    class SalaSerializer (serializers.ModelSerializer):
        class Meta:
            model = Sala
            fields = "_all_"

            class StatusSerializer (serializers.ModelSerializer):
                class Meta:
                    model = Status
                    fields = "_all"

                    class BemSerializers (serializers.ModelSerializer):
class Meta:
    model = Bem
    fields = "_all"