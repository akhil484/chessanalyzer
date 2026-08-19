# base/views.py — add this
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

from .analyzer import analyze_pgn
from .chess_com import get_pgn_from_url, get_pgn_by_username_and_id

def home(request):
    return render(request, "base/index.html")


@csrf_exempt
def analyze_game_view(request):
    if request.method != "POST":
        return JsonResponse({"error": "POST only"}, status=405)

    body = json.loads(request.body)
    game_url = body.get("game_url")
    pgn_text = body.get("pgn")  # allow pasting PGN directly too

    
    pgn_text = get_pgn_by_username_and_id('notoriousak', 2026, 6, '170167485144')

    if not pgn_text:
        return JsonResponse({"error": "Provide game_url or pgn"}, status=400)

    result = analyze_pgn(pgn_text)
    return JsonResponse({"analysis": result})