from django.shortcuts import render, redirect, get_object_or_404
from .models import Donor, BloodStock, BloodRequest
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

# Home page
def home(request):
    stock = BloodStock.objects.all()
    return render(request, 'home.html', {'stock': stock})

# Donor registration
def donor_register(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        age = request.POST.get('age')
        blood_group = request.POST.get('blood_group')
        phone = request.POST.get('phone')
        address = request.POST.get('address')

        if not username or not password:
            messages.error(request, "Username and password are required.")
            return redirect('donor_register')

        # Check if username already exists
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken. Choose another one.")
            return redirect('donor_register')

        # Create user
        user = User.objects.create_user(username=username, password=password)

        # Create Donor linked to user
        donor = Donor.objects.create(
            user=user,
            age=age,
            blood_group=blood_group,
            phone=phone,
            address=address
        )

        messages.success(request, "Registration successful! You can now log in.")
        return redirect('donor_login')

    return render(request, 'donor_register.html')

# Donor login
def donor_login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            messages.success(request, f"Welcome, {user.username}!")
            return redirect('home')
        else:
            messages.error(request, "Invalid credentials")
            return redirect('donor_login')

    return render(request, 'donor_login.html')

# Donor logout
@login_required
def donor_logout(request):
    logout(request)
    messages.success(request, "Logged out successfully")
    return redirect('donor_login')

# Blood request page
@login_required
def request_blood(request):
    if request.method == "POST":
        patient_name = request.POST.get('patient_name')
        blood_group = request.POST.get('blood_group')
        units = request.POST.get('units')

        if not patient_name or not blood_group or not units:
            messages.error(request, "All fields are required")
            return redirect('request_blood')

        BloodRequest.objects.create(
            patient_name=patient_name,
            blood_group=blood_group,
            units=units
        )
        messages.success(request, "Blood request submitted successfully")
        return redirect('home')

    return render(request, 'request_blood.html')

# Update blood stock (admin only)
@login_required
def update_stock(request, stock_id):
    if not request.user.is_staff:
        messages.error(request, "You are not authorized to update stock")
        return redirect('home')

    stock = get_object_or_404(BloodStock, id=stock_id)

    if request.method == "POST":
        units = request.POST.get('units')
        if units is not None and units.isdigit():
            stock.units = int(units)
            stock.save()
            messages.success(request, "Blood stock updated successfully")
            return redirect('home')
        else:
            messages.error(request, "Invalid units value")
            return redirect('update_stock', stock_id=stock_id)

    return render(request, 'update_stock.html', {'stock': stock})
