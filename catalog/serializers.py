from rest_framework import serializers
from  .models import Category , Brand, Product , ProductImage

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name' ,'slug' , 'parent' ]


class BrandSerializer(serializers.ModelSerializer):
    class Meta:
        model = Brand
        fields = ['id', 'name' , 'logo' , 'slug' ]


class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ['id', 'image' , 'alt_text', 'product']



class ProductSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    brand = BrandSerializer(read_only=True)
    image = ProductImageSerializer(many=True , read_only=True)
    seller = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Product
        fields = [
            'id', 'name', 'slug', 'description', 'price', 'discount_price', 'stock',
            'category', 'brand', 'images', 'seller', 'created_at', 'updated_at'
        ]

class ProductCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['name', 'brand', 'description', 'price', 'discount_price', 'stock', ' category']

        def create(self, validated_data):
            user =self.context['request'].user
            validated_data['seller'] = user
            return super().create(validated_data)


