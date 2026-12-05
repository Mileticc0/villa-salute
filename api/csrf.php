<?php
declare(strict_types=1);
require __DIR__ . '/lib/boot.php';
json_out(['token' => csrf_token()]);
