from rest_framework import serializers

from .models import App_tb


class App_Serializer(serializers.ModelSerializer):

    class Meta:

        model = App_tb

        fields = '__all__'  