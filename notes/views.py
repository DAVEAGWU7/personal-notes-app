from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Note, Tag

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def list_notes(request):
    notes = Note.objects.filter(user=request.user)
    data = [{"id": n.id, "title": n.title, "content": n.content, "is_pinned": n.is_pinned} for n in notes]
    return Response(data)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_note(request):
    title = request.data.get('title')
    content = request.data.get('content')
    note = Note.objects.create(user=request.user, title=title, content=content)
    return Response({"id": note.id, "title": note.title, "content": note.content})
