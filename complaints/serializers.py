from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Category, Complaint, ComplaintImage, ComplaintUpdate, ComplaintRating

User = get_user_model()


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'


class ComplaintImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ComplaintImage
        fields = '__all__'
        read_only_fields = ('uploaded_at', 'ai_verification_score', 'ai_description')


class ComplaintUpdateSerializer(serializers.ModelSerializer):
    updated_by = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = ComplaintUpdate
        fields = '__all__'
        read_only_fields = ('created_at',)


class ComplaintRatingSerializer(serializers.ModelSerializer):
    citizen = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = ComplaintRating
        fields = '__all__'
        read_only_fields = ('created_at',)


class ComplaintSerializer(serializers.ModelSerializer):
    citizen = serializers.StringRelatedField(read_only=True)
    assigned_official = serializers.StringRelatedField(read_only=True)
    category_name = serializers.CharField(source='category.name', read_only=True)
    images = ComplaintImageSerializer(many=True, read_only=True)
    updates = ComplaintUpdateSerializer(many=True, read_only=True)
    rating = ComplaintRatingSerializer(read_only=True)
    
    class Meta:
        model = Complaint
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at', 'resolved_at', 'priority_score')
    
    def create(self, validated_data):
        # Set the citizen to the current user
        validated_data['citizen'] = self.context['request'].user
        return super().create(validated_data)


class ComplaintCreateSerializer(serializers.ModelSerializer):
    images = serializers.ListField(
        child=serializers.ImageField(),
        write_only=True,
        required=False
    )
    
    class Meta:
        model = Complaint
        fields = ('title', 'description', 'category', 'urgency', 'latitude', 'longitude', 'address', 'images')
    
    def create(self, validated_data):
        images_data = validated_data.pop('images', [])
        complaint = Complaint.objects.create(**validated_data)
        
        for image_data in images_data:
            ComplaintImage.objects.create(complaint=complaint, image=image_data)
        
        return complaint


class ComplaintListSerializer(serializers.ModelSerializer):
    citizen_name = serializers.CharField(source='citizen.get_full_name', read_only=True)
    category_name = serializers.CharField(source='category.name', read_only=True)
    assigned_official_name = serializers.CharField(source='assigned_official.get_full_name', read_only=True)
    image_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Complaint
        fields = ('id', 'title', 'citizen_name', 'category_name', 'urgency', 'status', 
                 'assigned_official_name', 'created_at', 'priority_score', 'image_count')
    
    def get_image_count(self, obj):
        return obj.images.count()
