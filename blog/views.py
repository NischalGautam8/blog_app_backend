import jwt
from .utils import jwt_required
import datetime
import json
from django.http import JsonResponse, HttpResponseBadRequest
from .models import User, Post  # Import your custom User model
from django.contrib.auth import authenticate
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings
@csrf_exempt
def signup(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        username = data.get('username')
        password = data.get('password')
        if not username or not password:
            return HttpResponseBadRequest("Username and password required")

        if User.objects.filter(username=username).exists():
            return JsonResponse({"error": "User already exists"}, status=400)

        user = User.objects.create_user(username=username, password=password)
        return JsonResponse({"message": "User created successfully"})

@csrf_exempt
def login_view(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        username = data.get('username')
        password = data.get('password')
        user = authenticate(username=username, password=password)

        if user is None:
            return JsonResponse({'error': 'Invalid credentials'}, status=401)

        payload = {
            'user_id': user.id,
            'exp': datetime.datetime.utcnow() + datetime.timedelta(seconds=settings.JWT_EXP_DELTA_SECONDS)
        }

        token = jwt.encode(payload, settings.JWT_SECRET, algorithm=settings.JWT_ALGORITHM)
        return JsonResponse({'token': token})
@csrf_exempt 
def list_blogs(request):
    blogs = Post.objects.all().order_by('-created_at')
    data = [blog.to_dict() for blog in blogs]
    return JsonResponse(data, safe=False)
@csrf_exempt 
def get_blog_by_id(request, blog_id):
    try:
        blog = Post.objects.get(id=blog_id)
        return JsonResponse(blog.to_dict())
    except Post.DoesNotExist:
        return JsonResponse({"error": "Blog not found."}, status=404)
@csrf_exempt
@jwt_required
def update_blog(request, blog_id):
    if request.method == "PUT":
        try:
            blog = Post.objects.get(id=blog_id)
            body = json.loads(request.body)
            title = body.get("title")
            content = body.get("content")
            if not title or not content:
                return HttpResponseBadRequest("Missing title or content.")
            blog.title = title
            blog.content = content
            blog.save()
            return JsonResponse(blog.to_dict())
        except Post.DoesNotExist:
            return JsonResponse({"error": "Blog not found."}, status=404)
@csrf_exempt
@jwt_required
def delete_blog(request, blog_id):
    if request.method == "DELETE":
        try:
            blog = Post.objects.get(id=blog_id)
            blog.delete()
            return JsonResponse({"message": "Blog deleted."})
        except Post.DoesNotExist:
            return JsonResponse({"error": "Blog not found."}, status=404)
@csrf_exempt 
@jwt_required
def create_blog(request):
    if request.method == "POST":
        print("create blog called")
        try:
            body = json.loads(request.body)
            title = body.get("title")
            content = body.get("content")
            if not title or not content:
                return HttpResponseBadRequest("Missing title or content.")
            blog = Post.objects.create(title=title, content=content)
            return JsonResponse(blog.to_dict(), status=201)
        except json.JSONDecodeError:
            return HttpResponseBadRequest("Invalid JSON")
    return HttpResponseBadRequest("Only POST allowed.")
