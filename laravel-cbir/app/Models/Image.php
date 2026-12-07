<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;

class Image extends Model
{
    // Kolom yang boleh diisi
    protected $fillable = [
        'name',
        'description',
        'image_path',
        'features',
    ];

    // Mengubah data JSON menjadi array PHP
    protected function casts(): array
    {
        return [
            'features' => 'array',
        ];
    }
}
