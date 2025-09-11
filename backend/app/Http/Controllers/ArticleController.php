<?php

namespace App\Http\Controllers;

use App\Http\Controllers\Controller;
use Illuminate\Http\Request;
use App\Models\Article;
use Illuminate\Support\Facades\DB;

class ArticleController extends Controller
{
    public function index(Request $request)
    {
        $perPage = $request->get('per_page', 10);
        $search = $request->get('search', '');
        $sortBy = $request->get('sort_by', 'points');
        $sortOrder = $request->get('sort_order', 'desc');

        $query = Article::where('is_deleted', false);

        // Search functionality
        if ($search) {
            $query->where(function($q) use ($search) {
                $q->where('title', 'ILIKE', "%{$search}%")
                  ->orWhere('link', 'ILIKE', "%{$search}%");
            });
        }

        // Sorting
        $allowedSorts = ['title', 'points', 'hn_created_at', 'created_at'];
        if (in_array($sortBy, $allowedSorts)) {
            $query->orderBy($sortBy, $sortOrder);
        }

        $articles = $query->paginate($perPage);

        return response()->json([
            'success' => true,
            'message' => 'Articles retrieved successfully',
            'data' => [
                'articles' => $articles->items(),
                'pagination' => [
                    'current_page' => $articles->currentPage(),
                    'last_page' => $articles->lastPage(),
                    'per_page' => $articles->perPage(),
                    'total' => $articles->total(),
                    'from' => $articles->firstItem(),
                    'to' => $articles->lastItem()
                ]
            ]
        ], 200);
    }

    public function show($id)
    {
        $article = Article::where('is_deleted', false)->find($id);

        if (!$article) {
            return response()->json([
                'success' => false,
                'message' => 'Article not found',
                'data' => null
            ], 404);
        }

        return response()->json([
            'success' => true,
            'message' => 'Article retrieved successfully',
            'data' => [
                'article' => $article
            ]
        ], 200);
    }

    public function destroy($id)
    {
        $article = Article::where('is_deleted', false)->find($id);

        if (!$article) {
            return response()->json([
                'success' => false,
                'message' => 'Article not found',
                'data' => null
            ], 404);
        }

        $article->update(['is_deleted' => true]);

        return response()->json([
            'success' => true,
            'message' => 'Article deleted successfully',
            'data' => [
                'deleted_article_id' => $id
            ]
        ], 200);
    }

    public function stats()
    {
        $totalArticles = Article::where('is_deleted', false)->count();
        $totalDeleted = Article::where('is_deleted', true)->count();
        $avgPoints = Article::where('is_deleted', false)->avg('points');
        $maxPoints = Article::where('is_deleted', false)->max('points');
        $latestScrape = Article::where('is_deleted', false)->latest('created_at')->first();

        // Top articles by points
        $topArticles = Article::where('is_deleted', false)
            ->orderBy('points', 'desc')
            ->limit(5)
            ->get(['id', 'title', 'points', 'link']);

        // Recent articles
        $recentArticles = Article::where('is_deleted', false)
            ->orderBy('created_at', 'desc')
            ->limit(5)
            ->get(['id', 'title', 'points', 'created_at']);

        return response()->json([
            'success' => true,
            'message' => 'Statistics retrieved successfully',
            'data' => [
                'stats' => [
                    'total_articles' => $totalArticles,
                    'total_deleted' => $totalDeleted,
                    'average_points' => round($avgPoints, 2),
                    'max_points' => $maxPoints,
                    'latest_scrape' => $latestScrape ? $latestScrape->created_at : null
                ],
                'top_articles' => $topArticles,
                'recent_articles' => $recentArticles
            ]
        ], 200);
    }

    public function bulkDelete(Request $request)
    {
        $request->validate([
            'article_ids' => 'required|array',
            'article_ids.*' => 'exists:articles,id'
        ]);

        $deletedCount = Article::whereIn('id', $request->article_ids)
            ->where('is_deleted', false)
            ->update(['is_deleted' => true]);

        return response()->json([
            'success' => true,
            'message' => "{$deletedCount} articles deleted successfully",
            'data' => [
                'deleted_count' => $deletedCount,
                'deleted_ids' => $request->article_ids
            ]
        ], 200);
    }

    public function byDateRange(Request $request)
    {
        $request->validate([
            'start_date' => 'required|date',
            'end_date' => 'required|date|after:start_date'
        ]);

        $articles = Article::where('is_deleted', false)
            ->whereBetween('hn_created_at', [$request->start_date, $request->end_date])
            ->orderBy('points', 'desc')
            ->get();

        return response()->json([
            'success' => true,
            'message' => 'Articles retrieved for date range',
            'data' => [
                'articles' => $articles,
                'count' => $articles->count(),
                'date_range' => [
                    'start' => $request->start_date,
                    'end' => $request->end_date
                ]
            ]
        ], 200);
    }
}
