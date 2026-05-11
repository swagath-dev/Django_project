from django.shortcuts import render, redirect

from django.contrib.auth.decorators import login_required

from .forms import AppointmentForm
from .models import App_tb
from doctors.models import DoctorProfile
 

from rest_framework.views import APIView

from rest_framework.response import Response

from .serializers import App_Serializer

@login_required
def book_appointment_view(request):

    if request.method == 'POST':

        form = AppointmentForm(request.POST)

        if form.is_valid():

            appointment = form.save(commit=False)

            appointment.patient = request.user

            appointment.save()

            return redirect('/dashboard/')

    else:

        form = AppointmentForm()

    return render(
        request,
        'appointments/book_appointment.html',
        {'form': form}
    )

@login_required
def doctor_appointments_view(request):

    try:

        doctor_profile = DoctorProfile.objects.get(
            user=request.user
        )

    except DoctorProfile.DoesNotExist:

        return redirect('/dashboard/')

    appointments = App_tb.objects.filter(
        doctor=doctor_profile
    ).order_by('-appointment_date')

    return render(
        request,
        'appointments/doctor_appointments.html',
        {'appointments': appointments}
    )


class App_ListAPIView(APIView):

    def get(self, request):

        appointments = App_tb.objects.all()

        serializer = App_Serializer(
            appointments,
            many=True
        )

        return Response(serializer.data)

    def post(self, request):

        serializer = App_Serializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data,
                status=201
            )

        return Response(
            serializer.errors,
            status=400
        )