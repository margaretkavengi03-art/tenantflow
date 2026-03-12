from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from .models import Property, Unit, TenantProfile
from .forms import PropertyForm, UnitForm, TenantAssignForm

def is_landlord(user):
    return user.is_authenticated and user.is_landlord

@user_passes_test(is_landlord)
def property_list(request):
    properties = Property.objects.filter(landlord=request.user)
    return render(request, 'properties/property_list.html', {'properties': properties})

@user_passes_test(is_landlord)
def property_create(request):
    if request.method == 'POST':
        form = PropertyForm(request.POST)
        if form.is_valid():
            property = form.save(commit=False)
            property.landlord = request.user
            property.save()
            messages.success(request, 'Property created successfully.')
            return redirect('property_list')
    else:
        form = PropertyForm()
    return render(request, 'properties/property_form.html', {'form': form})

@user_passes_test(is_landlord)
def unit_list(request):
    units = Unit.objects.filter(property__landlord=request.user)
    return render(request, 'properties/unit_list.html', {'units': units})

@user_passes_test(is_landlord)
def unit_create(request):
    if request.method == 'POST':
        form = UnitForm(request.user, request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Unit added successfully.')
            return redirect('unit_list')
    else:
        form = UnitForm(request.user)
    return render(request, 'properties/unit_form.html', {'form': form})

@user_passes_test(is_landlord)
def tenant_list(request):
    properties = Property.objects.filter(landlord=request.user)
    tenants = TenantProfile.objects.filter(assigned_unit__property__in=properties)
    # Also show unassigned tenants so a landlord can assign them to their unit if they know them
    # For MVP, maybe list all tenants or just searching them.
    from users.models import User
    all_tenants = User.objects.filter(role=User.Role.TENANT)
    
    return render(request, 'properties/tenant_list.html', {'tenants': tenants, 'all_tenants': all_tenants})

@user_passes_test(is_landlord)
def tenant_assign(request, tenant_id):
    from users.models import User
    tenant_user = get_object_or_404(User, id=tenant_id, role=User.Role.TENANT)
    
    try:
        profile = tenant_user.tenant_profile
    except TenantProfile.DoesNotExist:
        profile = TenantProfile.objects.create(user=tenant_user)

    if request.method == 'POST':
        form = TenantAssignForm(request.user, request.POST, instance=profile)
        if form.is_valid():
            assigned_unit = form.cleaned_data['assigned_unit']
            if assigned_unit:
                assigned_unit.is_occupied = True
                assigned_unit.save()
            form.save()
            messages.success(request, f'Tenant {tenant_user.username} assigned successfully.')
            return redirect('tenant_list')
    else:
        form = TenantAssignForm(request.user, instance=profile)
    return render(request, 'properties/tenant_assign.html', {'form': form, 'tenant_user': tenant_user})
