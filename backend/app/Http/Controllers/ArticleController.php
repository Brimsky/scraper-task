<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use App\Models\Article;

class ArticleController extends Controller
{
    public function index(Request $request)
    {
        $articles = Article::where('is_deleted', false)
            ->orderBy('points', 'desc')
            ->paginate(10);

        return response()->json($articles);
    }

    public function destroy(Article $article)
    {
        $article->update(['is_deleted' => true]);
        return response()->json(['message' => 'Article deleted successfully']);
    }
}
