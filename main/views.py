from django.shortcuts import render

from .models import Parcel

def home(request):
    return render(request, 'main/home.html')

def parcel_list(request):
    parcels = Parcel.objects.all().order_by('id')
    return render(request, 'main/parcel_list.html', {'parcels': parcels})

def parcel_detail(request, parcel_id):
    parcel = Parcel.objects.filter(pk=parcel_id).first()
    return render(request, 'main/parcel_detail.html', {'parcel': parcel})

def parcel_search(request, parcel_number=None):
    parcel_number = (
        parcel_number or request.GET.get('parcel_number', '')
    ).strip().upper()
    parcel = Parcel.objects.filter(parcel_number=parcel_number).first()
    return render(request, 'main/parcel_search.html', {
        'parcel': parcel,
        'parcel_number': parcel_number,
    })
