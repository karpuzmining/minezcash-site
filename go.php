<?php
declare(strict_types=1);

// Outbound click tracker. Destinations are hard-coded; unknown slugs go home.
// Log path sits outside the web root. No IP or user-agent is recorded.

const DESTINATIONS = [
    'blockops' => 'https://blockopsmining.com/?utm_source=minezcash&utm_medium=referral&utm_campaign=hosting',
    // Affiliate landing (tinyurl.com/terrahosting resolves here). HTTPS, keeps ref=karpuzmining.
    'terra' => 'https://terrahashes.com/?ref=karpuzmining',
];

function redirect_to(string $url): void
{
    header('Cache-Control: no-store, no-cache, must-revalidate');
    header('Location: ' . $url, true, 302);
    exit;
}

$slug = (isset($_GET['to']) && is_string($_GET['to'])) ? $_GET['to'] : '';
if (!isset(DESTINATIONS[$slug])) {
    redirect_to('/');
}

$docRoot = isset($_SERVER['DOCUMENT_ROOT']) && is_string($_SERVER['DOCUMENT_ROOT'])
    ? $_SERVER['DOCUMENT_ROOT']
    : '';
$logDir = dirname($docRoot) . '/minezcash-clicks';
if ($docRoot !== '' && $docRoot !== '/' && !is_dir($logDir)) {
    mkdir($logDir, 0700, true);
}

$referrerPage = '';
if (!empty($_SERVER['HTTP_REFERER']) && is_string($_SERVER['HTTP_REFERER'])) {
    $path = parse_url($_SERVER['HTTP_REFERER'], PHP_URL_PATH);
    if (is_string($path) && $path !== '') {
        $referrerPage = $path;
    }
}

if (is_dir($logDir)) {
    $logFile = $logDir . '/clicks.csv';
    $fh = fopen($logFile, 'ab');
    if ($fh !== false) {
        if (flock($fh, LOCK_EX)) {
            fputcsv($fh, [
                gmdate('Y-m-d\TH:i:s\Z'),
                $slug,
                $referrerPage,
            ]);
            flock($fh, LOCK_UN);
        }
        fclose($fh);
        @chmod($logFile, 0600);
    }
}

redirect_to(DESTINATIONS[$slug]);
