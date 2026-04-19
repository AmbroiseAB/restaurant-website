from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.utils import timezone
from .models import MenuItem, Category, Workspace, ContactMessage, Booking

def home(request):
    featured_items = MenuItem.objects.filter(is_available=True)[:3]
    return render(request, 'core/home.html', {'featured_items': featured_items})

def menu(request):
    categories = Category.objects.prefetch_related('items').all()
    return render(request, 'core/menu.html', {'categories': categories})

def workspace(request):
    workspaces = Workspace.objects.all()
    return render(request, 'core/workspace.html', {'workspaces': workspaces})

def contact(request):
    workspaces = Workspace.objects.all()
    selected_ws_id = request.GET.get('workspace')
    
    if request.method == 'POST':
        action = request.POST.get('action')
        
        if action == 'message':
            name = request.POST.get('name')
            email = request.POST.get('email')
            subject = request.POST.get('subject')
            message = request.POST.get('message')
            if name and email and subject and message:
                ContactMessage.objects.create(name=name, email=email, subject=subject, message=message)
                messages.success(request, 'Thank you! Your message has been sent.')
                return redirect('core:contact')
                
        elif action == 'book':
            name = request.POST.get('name')
            email = request.POST.get('email')
            phone = request.POST.get('phone')
            workspace_id = request.POST.get('workspace_id')
            date = request.POST.get('date')
            guests = request.POST.get('guests')
            
            if name and email and workspace_id and date and guests:
                ws = get_object_or_404(Workspace, id=workspace_id)
                Booking.objects.create(
                    name=name, email=email, phone=phone, workspace=ws, 
                    date=date, guests=guests
                )
                messages.success(request, f'Booking request for {ws.name} submitted successfully. We will contact you soon to confirm.')
                return redirect('core:contact')
    
    return render(request, 'core/contact.html', {
        'workspaces': workspaces,
        'selected_ws_id': selected_ws_id and int(selected_ws_id)
    })

@staff_member_required
def dashboard(request):
    today = timezone.now().date()
    
    if request.method == 'POST':
        booking_id = request.POST.get('booking_id')
        new_status = request.POST.get('status')
        if booking_id and new_status:
            b = get_object_or_404(Booking, id=booking_id)
            b.status = new_status
            b.save()
            messages.success(request, f"Booking {b.id} status updated to {new_status}.")
            return redirect('core:dashboard')

    total_bookings = Booking.objects.count()
    pending_bookings = Booking.objects.filter(status='pending').count()
    today_bookings = Booking.objects.filter(date=today).count()
    
    # Fetch recent bookings with select_related to optimize workspace lookup
    recent_bookings = Booking.objects.select_related('workspace').order_by('-created_at')[:20]
    
    return render(request, 'core/dashboard.html', {
        'total_bookings': total_bookings,
        'pending_bookings': pending_bookings,
        'today_bookings': today_bookings,
        'recent_bookings': recent_bookings,
    })
