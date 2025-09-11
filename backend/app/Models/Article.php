<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;

class Article extends Model
{
    protected $fillable = [
        'title', 'link', 'points', 'hn_created_at', 'hn_id', 'is_deleted'
    ];

    protected $casts = [
        'hn_created_at' => 'datetime',
        'is_deleted' => 'boolean'
    ];
}
