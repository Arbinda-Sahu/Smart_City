from rest_framework import status, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from .services import AICategoryService, AIImageVerificationService, AIChatbotService, AIPriorityService


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def categorize_complaint(request):
    """AI-powered complaint categorization"""
    title = request.data.get('title', '')
    description = request.data.get('description', '')
    
    if not title or not description:
        return Response(
            {'error': 'Title and description are required'}, 
            status=status.HTTP_400_BAD_REQUEST
        )
    
    result = AICategoryService.categorize_complaint(title, description)
    return Response(result)


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def verify_image(request):
    """AI-powered image verification"""
    if 'image' not in request.FILES:
        return Response(
            {'error': 'Image file is required'}, 
            status=status.HTTP_400_BAD_REQUEST
        )
    
    image_file = request.FILES['image']
    # Save temporarily for analysis
    import tempfile
    import os
    
    with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(image_file.name)[1]) as tmp_file:
        for chunk in image_file.chunks():
            tmp_file.write(chunk)
        tmp_file_path = tmp_file.name
    
    try:
        result = AIImageVerificationService.verify_image(tmp_file_path)
        return Response(result)
    finally:
        # Clean up temporary file
        if os.path.exists(tmp_file_path):
            os.unlink(tmp_file_path)


@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def chatbot(request):
    """AI-powered chatbot"""
    message = request.data.get('message', '')
    context = request.data.get('context', {})
    
    if not message:
        return Response(
            {'error': 'Message is required'}, 
            status=status.HTTP_400_BAD_REQUEST
        )
    
    result = AIChatbotService.generate_response(message, context)
    return Response(result)


@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def translate_text(request):
    """AI-powered text translation"""
    text = request.data.get('text', '')
    target_language = request.data.get('target_language', 'en')
    
    if not text:
        return Response(
            {'error': 'Text is required'}, 
            status=status.HTTP_400_BAD_REQUEST
        )
    
    translated_text = AIChatbotService.translate_text(text, target_language)
    return Response({'translated_text': translated_text})


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def calculate_priority(request):
    """AI-powered priority calculation"""
    complaint_data = request.data
    
    priority_score = AIPriorityService.calculate_priority_score(complaint_data)
    
    return Response({
        'priority_score': priority_score,
        'priority_level': 'High' if priority_score > 0.7 else 'Medium' if priority_score > 0.4 else 'Low'
    })

