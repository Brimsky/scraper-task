<?php

use Illuminate\Http\Request;
use Illuminate\Support\Facades\Route;
use App\Http\Controllers\AuthController;
use App\Http\Controllers\ArticleController;

Route::prefix('auth')->group(function () {
    Route::post('/login', [AuthController::class, 'login']);

    Route::middleware('auth:sanctum')->group(function () {
        Route::post('/logout', [AuthController::class, 'logout']);
        Route::get('/user', [AuthController::class, 'user']);
        Route::get('/verify', [AuthController::class, 'verifyToken']);
    });
});

Route::middleware('auth:sanctum')->group(function () {

    Route::prefix('articles')->group(function () {
        Route::get('/', [ArticleController::class, 'index']);
        Route::get('/stats', [ArticleController::class, 'stats']);
        Route::get('/date-range', [ArticleController::class, 'byDateRange']);
        Route::get('/{id}', [ArticleController::class, 'show']);
        Route::delete('/{id}', [ArticleController::class, 'destroy']);
        Route::post('/bulk-delete', [ArticleController::class, 'bulkDelete']);
    });
});
