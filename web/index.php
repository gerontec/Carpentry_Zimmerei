<?php
// books.heissa.de - bilingual reader for the Carpentry_Zimmerei repository.
// German: translations rendered by tools/build_web.py; English: page scans of the originals.
// Only ids from books.json are accepted, no user input reaches the file system otherwise.
declare(strict_types=1);

$manifest = json_decode(file_get_contents(__DIR__ . '/books.json'), true);
$works = [];
foreach ($manifest['works'] as $w) { $works[$w['id']] = $w; }

// language: ?lang= sets a cookie, else cookie, else browser
$lang = $_GET['lang'] ?? ($_COOKIE['lang'] ?? null);
if (!in_array($lang, ['de', 'en'], true)) {
    $lang = str_starts_with(strtolower($_SERVER['HTTP_ACCEPT_LANGUAGE'] ?? ''), 'de') ? 'de' : 'en';
}
if (isset($_GET['lang'])) {
    setcookie('lang', $lang, ['expires' => time() + 31536000, 'path' => '/', 'samesite' => 'Lax', 'secure' => true]);
}

$T = [
    'de' => [
        'site' => 'Altes Wissen', 'tag' => 'Bauen ohne Kran, Schneeunterkünfte, Wasser finden – gemeinfreie Handbücher bis 1969, ins Deutsche übersetzt.',
        'works' => 'Werke', 'chapters' => 'Kapitel', 'translation' => 'Deutsch', 'original' => 'Original (englisch)',
        'pdf' => 'PDF', 'full' => 'Gesamtes Buch als PDF', 'pdfonly' => 'PDF (Englisch und Deutsch)', 'archive' => 'Original bei archive.org', 'sources' => 'Quellen und Rechtsstatus',
        'prev' => 'zurück', 'next' => 'weiter', 'none' => 'Noch keine Übersetzung – nur das Original.',
        'page' => 'Seite', 'home' => 'Übersicht', 'notfound' => 'Nicht gefunden.',
        'note' => 'Nur Technik. Vor Anwendung heutige Regeln prüfen: Trinkwasser, Tragfähigkeit, Schneelast, Kohlenmonoxid. Übersetzungen CC0.',
        'scannote' => 'Seiten des englischen Originals (Scan).',
    ],
    'en' => [
        'site' => 'Old Knowledge', 'tag' => 'Building without cranes, snow shelters, finding water – public-domain manuals up to 1969, with German translations.',
        'works' => 'Works', 'chapters' => 'Chapters', 'translation' => 'German translation', 'original' => 'English original',
        'pdf' => 'PDF (German)', 'full' => 'Whole book as PDF (German)', 'pdfonly' => 'PDF (English and German)', 'archive' => 'Original at archive.org', 'sources' => 'Sources and legal status (German)',
        'prev' => 'previous', 'next' => 'next', 'none' => 'No translation yet – original only.',
        'page' => 'Page', 'home' => 'Overview', 'notfound' => 'Not found.',
        'note' => 'Technique only. Check current rules before use: drinking water, load capacity, snow load, carbon monoxide. Translations CC0.',
        'scannote' => 'Pages of the English original (scan).',
    ],
][$lang];

function h(string $s): string { return htmlspecialchars($s, ENT_QUOTES, 'UTF-8'); }
function url(array $q): string { return '?' . http_build_query($q); }

$wid = $_GET['w'] ?? null;
$cid = $_GET['c'] ?? null;
$page = $_GET['p'] ?? null;
$work = ($wid !== null && isset($works[$wid])) ? $works[$wid] : null;
$chapter = null; $ci = null;
if ($work && $cid !== null) {
    foreach ($work['chapters'] as $i => $c) { if ($c['file'] === $cid) { $chapter = $c; $ci = $i; } }
}
$view = $_GET['v'] ?? ($lang === 'de' ? 'text' : 'scan');
if (!in_array($view, ['text', 'scan'], true)) { $view = 'text'; }
$hasScan = $work && !empty($work['archive']);   // works written for the repo have no scan original
if (!$hasScan) { $view = 'text'; }

$title = $T['site'];
if ($work) { $title = $work['title'][$lang] . ' – ' . $title; }
if ($chapter) { $title = $chapter['title'][$lang] . ' – ' . $work['title'][$lang]; }
$here = array_filter(['w' => $wid, 'c' => $cid, 'p' => $page]);
?><!doctype html>
<html lang="<?= $lang ?>">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title><?= h($title) ?></title>
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
<script>
  // follow the system dark mode
  document.documentElement.setAttribute('data-bs-theme',
    matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
</script>
<style>
  body { font-size: 1.05rem; }
  article { max-width: 46rem; line-height: 1.6; }
  article h1 { font-size: 1.6rem; } article h2 { font-size: 1.35rem; margin-top: 2rem; } article h3 { font-size: 1.15rem; margin-top: 1.5rem; }
  article img { background: #fff; border-radius: .25rem; }
  [data-bs-theme=dark] .scan { filter: invert(.88) hue-rotate(180deg); }
  .scan { max-width: 46rem; width: 100%; background: #fff; }
  .chapter-list a { text-decoration: none; }
</style>
</head>
<body>
<nav class="navbar navbar-expand bg-body-tertiary border-bottom sticky-top">
  <div class="container-fluid">
    <a class="navbar-brand fw-semibold" href="?"><?= h($T['site']) ?></a>
    <div class="ms-auto btn-group btn-group-sm" role="group" aria-label="language">
      <a class="btn btn-outline-secondary<?= $lang === 'de' ? ' active' : '' ?>" href="<?= h(url($here + ['lang' => 'de'])) ?>">DE</a>
      <a class="btn btn-outline-secondary<?= $lang === 'en' ? ' active' : '' ?>" href="<?= h(url($here + ['lang' => 'en'])) ?>">EN</a>
    </div>
  </div>
</nav>
<main class="container py-3">
<?php if ($page === 'sources'): ?>
  <nav aria-label="breadcrumb"><ol class="breadcrumb"><li class="breadcrumb-item"><a href="?"><?= h($T['home']) ?></a></li><li class="breadcrumb-item active"><?= h($T['sources']) ?></li></ol></nav>
  <article><?= file_get_contents(__DIR__ . '/data/quellen.html') ?></article>

<?php elseif ($chapter): ?>
  <nav aria-label="breadcrumb"><ol class="breadcrumb">
    <li class="breadcrumb-item"><a href="?"><?= h($T['home']) ?></a></li>
    <li class="breadcrumb-item"><a href="<?= h(url(['w' => $wid])) ?>"><?= h($work['title'][$lang]) ?></a></li>
  </ol></nav>
  <h1 class="h4 mb-3"><?= h($chapter['title'][$lang]) ?></h1>
  <div class="d-flex flex-wrap gap-2 mb-3">
    <?php if ($hasScan): ?>
    <div class="btn-group btn-group-sm">
      <a class="btn btn-outline-primary<?= $view === 'text' ? ' active' : '' ?>" href="<?= h(url(['w' => $wid, 'c' => $cid, 'v' => 'text'])) ?>"><?= h($T['translation']) ?></a>
      <a class="btn btn-outline-primary<?= $view === 'scan' ? ' active' : '' ?>" href="<?= h(url(['w' => $wid, 'c' => $cid, 'v' => 'scan'])) ?>"><?= h($T['original']) ?></a>
    </div>
    <?php endif; ?>
    <?php if (is_file(__DIR__ . "/data/$wid/$cid.pdf")): ?>
      <a class="btn btn-sm btn-outline-secondary" href="data/<?= h($wid) ?>/<?= h($cid) ?>.pdf"><?= h($T['pdf']) ?></a>
    <?php endif; ?>
  </div>
  <?php if ($view === 'text'): ?>
    <article><?= file_get_contents(__DIR__ . "/data/$wid/$cid.html") ?></article>
  <?php else: ?>
    <p class="text-body-secondary small"><?= h($T['scannote']) ?>
      <a href="https://archive.org/details/<?= h($work['archive']) ?>"><?= h($T['archive']) ?></a></p>
    <?php foreach ($chapter['pages'] as $n): ?>
      <figure class="mb-4">
        <img class="scan border" loading="lazy" src="data/<?= h($wid) ?>/scan/<?= sprintf('%04d', $n) ?>.jpg" alt="<?= h($T['page']) ?> <?= $n ?>">
        <figcaption class="small text-body-secondary"><?= h($T['page']) ?> <?= $n ?> (scan)</figcaption>
      </figure>
    <?php endforeach; ?>
  <?php endif; ?>
  <nav class="d-flex justify-content-between my-4">
    <?php $prev = $work['chapters'][$ci - 1] ?? null; $next = $work['chapters'][$ci + 1] ?? null; ?>
    <?php if ($prev): ?><a class="btn btn-outline-secondary" href="<?= h(url(['w' => $wid, 'c' => $prev['file'], 'v' => $view])) ?>">← <?= h($T['prev']) ?></a><?php else: ?><span></span><?php endif; ?>
    <?php if ($next): ?><a class="btn btn-outline-secondary" href="<?= h(url(['w' => $wid, 'c' => $next['file'], 'v' => $view])) ?>"><?= h($T['next']) ?> →</a><?php endif; ?>
  </nav>

<?php elseif ($work): ?>
  <nav aria-label="breadcrumb"><ol class="breadcrumb"><li class="breadcrumb-item"><a href="?"><?= h($T['home']) ?></a></li></ol></nav>
  <h1 class="h3"><?= h($work['title'][$lang]) ?></h1>
  <p class="text-body-secondary"><?= h($work['orig']) ?> · <?= h($work['publisher']) ?> · <?= (int)$work['year'] ?><?php if ($hasScan): ?> ·
    <a href="https://archive.org/details/<?= h($work['archive']) ?>"><?= h($T['archive']) ?></a><?php endif; ?></p>
  <?php if (!$work['chapters'] && empty($work['pdf_only'])): ?><p><?= h($T['none']) ?></p><?php endif; ?>
  <?php if (is_file(__DIR__ . "/data/$wid/gesamt.pdf")): ?>
    <p><a class="btn btn-sm btn-primary" href="data/<?= h($wid) ?>/gesamt.pdf"><?= h(empty($work['pdf_only']) ? $T['full'] : $T['pdfonly']) ?></a></p>
  <?php endif; ?>
  <div class="list-group chapter-list">
    <?php foreach ($work['chapters'] as $c): ?>
      <a class="list-group-item list-group-item-action py-3" href="<?= h(url(['w' => $wid, 'c' => $c['file']])) ?>"><?= h($c['title'][$lang]) ?></a>
    <?php endforeach; ?>
  </div>

<?php elseif ($wid !== null): ?>
  <p><?= h($T['notfound']) ?> <a href="?"><?= h($T['home']) ?></a></p>

<?php else: ?>
  <p class="lead"><?= h($T['tag']) ?></p>
  <div class="row g-3">
    <?php foreach ($works as $w): ?>
      <div class="col-12 col-md-6 col-xl-4">
        <div class="card h-100">
          <div class="card-body">
            <h2 class="h5 card-title"><a class="stretched-link text-decoration-none" href="<?= h(url(['w' => $w['id']])) ?>"><?= h($w['title'][$lang]) ?></a></h2>
            <p class="card-subtitle small text-body-secondary mb-2"><?= h($w['orig']) ?> · <?= (int)$w['year'] ?></p>
            <p class="card-text small mb-0"><?= $w['chapters'] ? count($w['chapters']) . ' ' . h($T['chapters']) : h(empty($w['pdf_only']) ? $T['none'] : $T['pdfonly']) ?></p>
          </div>
        </div>
      </div>
    <?php endforeach; ?>
  </div>
  <p class="mt-4"><a href="?p=sources"><?= h($T['sources']) ?></a></p>
<?php endif; ?>
  <footer class="border-top mt-5 pt-3 small text-body-secondary"><?= h($T['note']) ?></footer>
</main>
</body>
</html>
