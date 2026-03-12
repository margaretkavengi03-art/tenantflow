from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from .models import Complaint
from properties.models import Property, TenantProfile
from .forms import ComplaintForm, LandlordComplaintUpdateForm
from users.models import Notification

def is_tenant(user):
    return user.is_authenticated and user.is_tenant

def is_landlord(user):
    return user.is_authenticated and user.is_landlord

@user_passes_test(is_tenant)
def tenant_complaint_list(request):
    complaints = Complaint.objects.filter(tenant=request.user).order_by('-created_at')
    return render(request, 'complaints/tenant_complaint_list.html', {'complaints': complaints})

@user_passes_test(is_tenant)
def tenant_complaint_create(request):
    try:
        profile = request.user.tenant_profile
        unit = profile.assigned_unit
        if not unit:
            messages.error(request, "You must be assigned to a unit to submit a complaint.")
            return redirect('dashboard')
    except TenantProfile.DoesNotExist:
        messages.error(request, "Tenant profile missing.")
        return redirect('dashboard')

    if request.method == 'POST':
        form = ComplaintForm(request.POST)
        if form.is_valid():
            complaint = form.save(commit=False)
            complaint.tenant = request.user
            complaint.property = unit.property
            complaint.save()

            # Notify Landlord
            Notification.objects.create(
                user=unit.property.landlord,
                message=f"New complaint from {request.user.username} regarding {unit.property.property_name} Unit {unit.unit_number}"
            )
            
            messages.success(request, 'Complaint submitted successfully.')
            return redirect('tenant_complaint_list')
    else:
        form = ComplaintForm()
    return render(request, 'complaints/tenant_complaint_form.html', {'form': form})

@user_passes_test(is_landlord)
def landlord_complaint_list(request):
    properties = request.user.properties.all()
    complaints = Complaint.objects.filter(property__in=properties).order_by('-created_at')
    return render(request, 'complaints/landlord_complaint_list.html', {'complaints': complaints})

@user_passes_test(is_landlord)
def landlord_complaint_detail(request, complaint_id):
    properties = request.user.properties.all()
    complaint = get_object_or_404(Complaint, id=complaint_id, property__in=properties)

    if request.method == 'POST':
        form = LandlordComplaintUpdateForm(request.POST, instance=complaint)
        if form.is_valid():
            form.save()
            
            # Notify Tenant
            Notification.objects.create(
                user=complaint.tenant,
                message=f"Your complaint '{complaint.title}' has been updated to {complaint.get_status_display()}."
            )

            messages.success(request, 'Complaint updated successfully.')
            return redirect('landlord_complaint_detail', complaint_id=complaint.id)
    else:
        form = LandlordComplaintUpdateForm(instance=complaint)
        
    return render(request, 'complaints/landlord_complaint_detail.html', {'complaint': complaint, 'form': form})
