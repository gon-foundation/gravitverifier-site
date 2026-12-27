<?php
// Free API key for addresses already confirmed on the waitlist. The answer is the same whatever the
// address, so the page reveals nothing; the key goes only to the confirmed inbox, and only once.
require __DIR__ . '/waitlist_lib.php';
if ($_SERVER['REQUEST_METHOD'] !== 'POST') { header('Location: /docs/#key'); exit; }
$email = strtolower(trim((string)($_POST['email'] ?? '')));
if (filter_var($email, FILTER_VALIDATE_EMAIL)) {
    $confirmed = wl_locked(function (array $rows) use ($email) {
        foreach ($rows as $r) { if (strtolower($r[1]) === $email && $r[4] === 'confirmed') { return [true, null]; } }
        return [false, null];
    });
    if ($confirmed) {
        try { if ($k = wl_issue_key($email)) { wl_key_mail($email, $k[0], $k[1]); } }
        catch (Throwable $e) { error_log('gravit key issue failed: ' . $e->getMessage()); }
    }
}
header('Location: /docs/?key=sent#key');
