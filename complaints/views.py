from rest_framework import generics, status, permissions, filters
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q, Count, Avg
from django.contrib.auth import get_user_model, authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib import messages
from django.views.decorators.csrf import csrf_protect
from django.views.decorators.http import require_http_methods
from datetime import timedelta
from .models import Category, Complaint, ComplaintImage, ComplaintUpdate, ComplaintRating

User = get_user_model()
from .serializers import (
    CategorySerializer, ComplaintSerializer, ComplaintCreateSerializer, 
    ComplaintListSerializer, ComplaintUpdateSerializer, ComplaintRatingSerializer
)


class CategoryListView(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.AllowAny]


class ComplaintCreateView(generics.CreateAPIView):
    queryset = Complaint.objects.all()
    serializer_class = ComplaintCreateSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def perform_create(self, serializer):
        serializer.save(citizen=self.request.user)


class ComplaintListView(generics.ListAPIView):
    serializer_class = ComplaintListSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'urgency', 'category', 'is_public']
    search_fields = ['title', 'description', 'address']
    ordering_fields = ['created_at', 'priority_score', 'urgency']
    ordering = ['-created_at']
    
    def get_queryset(self):
        user = self.request.user
        if user.is_official:
            return Complaint.objects.all()
        else:
            return Complaint.objects.filter(citizen=user)


class ComplaintDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ComplaintSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.is_official:
            return Complaint.objects.all()
        else:
            return Complaint.objects.filter(citizen=user)


class ComplaintUpdateView(generics.CreateAPIView):
    serializer_class = ComplaintUpdateSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def perform_create(self, serializer):
        complaint_id = self.kwargs['complaint_id']
        complaint = Complaint.objects.get(id=complaint_id)
        serializer.save(complaint=complaint, updated_by=self.request.user)


class ComplaintRatingView(generics.CreateAPIView):
    serializer_class = ComplaintRatingSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def perform_create(self, serializer):
        complaint_id = self.kwargs['complaint_id']
        complaint = Complaint.objects.get(id=complaint_id)
        serializer.save(complaint=complaint, citizen=self.request.user)


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def assign_complaint(request, complaint_id):
    if not request.user.is_official:
        return Response({'error': 'Only officials can assign complaints'}, 
                       status=status.HTTP_403_FORBIDDEN)
    
    try:
        complaint = Complaint.objects.get(id=complaint_id)
        official_id = request.data.get('official_id')
        
        if official_id:
            official = User.objects.get(id=official_id, role='official')
            complaint.assigned_official = official
        else:
            complaint.assigned_official = None
            
        complaint.save()
        
        # Create update record
        ComplaintUpdate.objects.create(
            complaint=complaint,
            updated_by=request.user,
            status=complaint.status,
            comment=f"Complaint assigned to {complaint.assigned_official.get_full_name() if complaint.assigned_official else 'Unassigned'}"
        )
        
        return Response({'message': 'Complaint assignment updated'})
    except Complaint.DoesNotExist:
        return Response({'error': 'Complaint not found'}, status=status.HTTP_404_NOT_FOUND)
    except User.DoesNotExist:
        return Response({'error': 'Official not found'}, status=status.HTTP_404_NOT_FOUND)


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def update_complaint_status(request, complaint_id):
    if not request.user.is_official:
        return Response({'error': 'Only officials can update complaint status'}, 
                       status=status.HTTP_403_FORBIDDEN)
    
    try:
        complaint = Complaint.objects.get(id=complaint_id)
        new_status = request.data.get('status')
        comment = request.data.get('comment', '')
        
        if new_status not in dict(Complaint.STATUS_CHOICES):
            return Response({'error': 'Invalid status'}, status=status.HTTP_400_BAD_REQUEST)
        
        old_status = complaint.status
        complaint.status = new_status
        
        if new_status == 'resolved':
            from django.utils import timezone
            complaint.resolved_at = timezone.now()
        
        complaint.save()
        
        # Create update record
        ComplaintUpdate.objects.create(
            complaint=complaint,
            updated_by=request.user,
            status=new_status,
            comment=f"Status changed from {old_status} to {new_status}. {comment}"
        )
        
        return Response({'message': 'Complaint status updated'})
    except Complaint.DoesNotExist:
        return Response({'error': 'Complaint not found'}, status=status.HTTP_404_NOT_FOUND)


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def complaint_analytics(request):
    if not request.user.is_official:
        return Response({'error': 'Only officials can view analytics'}, 
                       status=status.HTTP_403_FORBIDDEN)
    
    # Basic analytics
    total_complaints = Complaint.objects.count()
    resolved_complaints = Complaint.objects.filter(status='resolved').count()
    pending_complaints = Complaint.objects.filter(status__in=['submitted', 'under_review', 'in_progress']).count()
    
    # Status distribution
    status_distribution = Complaint.objects.values('status').annotate(count=Count('id'))
    
    # Category distribution
    category_distribution = Complaint.objects.values('category__name').annotate(count=Count('id'))
    
    # Urgency distribution
    urgency_distribution = Complaint.objects.values('urgency').annotate(count=Count('id'))
    
    # Average resolution time
    resolved_complaints_with_time = Complaint.objects.filter(
        status='resolved', 
        resolved_at__isnull=False
    )
    
    avg_resolution_time = None
    if resolved_complaints_with_time.exists():
        from django.db.models import F, ExpressionWrapper, DurationField
        resolution_times = resolved_complaints_with_time.annotate(
            resolution_time=ExpressionWrapper(
                F('resolved_at') - F('created_at'),
                output_field=DurationField()
            )
        ).values_list('resolution_time', flat=True)
        
        if resolution_times:
            avg_resolution_time = sum(resolution_times, timedelta()) / len(resolution_times)
    
    # Rating statistics
    rating_stats = ComplaintRating.objects.aggregate(
        avg_rating=Avg('rating'),
        total_ratings=Count('id')
    )
    
    return Response({
        'total_complaints': total_complaints,
        'resolved_complaints': resolved_complaints,
        'pending_complaints': pending_complaints,
        'resolution_rate': (resolved_complaints / total_complaints * 100) if total_complaints > 0 else 0,
        'status_distribution': list(status_distribution),
        'category_distribution': list(category_distribution),
        'urgency_distribution': list(urgency_distribution),
        'avg_resolution_time_days': avg_resolution_time.days if avg_resolution_time else None,
        'rating_stats': rating_stats
    })


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def my_complaints(request):
    """Get complaints for the current user"""
    if request.user.is_official:
        # Officials see complaints assigned to them
        complaints = Complaint.objects.filter(assigned_official=request.user)
    else:
        # Citizens see their own complaints
        complaints = Complaint.objects.filter(citizen=request.user)
    
    serializer = ComplaintListSerializer(complaints, many=True)
    return Response(serializer.data)


# Frontend Views
@csrf_protect
@require_http_methods(["GET", "POST"])
def custom_login(request):
    """Custom login view"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        if username and password:
            user = authenticate(request, username=username, password=password)
            if user is not None:
                if user.is_active:
                    login(request, user)
                    messages.success(request, f'Welcome back, {user.username}!')
                    next_url = request.GET.get('next', '/dashboard/')
                    return redirect(next_url)
                else:
                    messages.error(request, 'Your account is disabled.')
            else:
                messages.error(request, 'Invalid username or password.')
        else:
            messages.error(request, 'Please fill in both username and password.')
    
    return render(request, 'registration/login.html')


@login_required
def custom_logout(request):
    """Custom logout view"""
    logout(request)
    messages.info(request, 'You have been logged out successfully.')
    return redirect('home')


@csrf_protect
@require_http_methods(["GET", "POST"])
def custom_register(request):
    """Custom registration view"""
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password_confirm = request.POST.get('password_confirm')
        role = request.POST.get('role', 'citizen')
        first_name = request.POST.get('first_name', '')
        last_name = request.POST.get('last_name', '')
        phone_number = request.POST.get('phone_number', '')
        address = request.POST.get('address', '')
        
        # Basic validation
        if not username or not email or not password:
            messages.error(request, 'Please fill in all required fields.')
            return render(request, 'registration/register.html')
        
        if password != password_confirm:
            messages.error(request, 'Passwords do not match.')
            return render(request, 'registration/register.html')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return render(request, 'registration/register.html')
        
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists.')
            return render(request, 'registration/register.html')
        
        try:
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password,
                role=role,
                first_name=first_name,
                last_name=last_name,
                phone_number=phone_number,
                address=address
            )
            messages.success(request, 'Account created successfully! Please log in.')
            return redirect('login')
        except Exception as e:
            messages.error(request, f'Error creating account: {str(e)}')
    
    return render(request, 'registration/register.html')
