<?php
// Step 1: store a pending entry and ask the subscriber to confirm (double opt-in).
require __DIR__ . '/waitlist_lib.php';
$back = '/?joined=%d#start';
if ($_SERVER['REQUEST_METHOD'] !== 'POST') { header('Location: /#start'); exit; }
if (!empty($_POST['website'])) { header('Location: ' . sprintf($back, 1)); exit; }   // spam trap
$email = strtolower(trim((string)($_POST['email'] ?? '')));
$interest = (string)($_POST['interest'] ?? '');
$allowed = ['', 'Free', 'Pro', 'Enterprise', 'Pilot or integration'];
if (($_POST['consent'] ?? '') !== 'yes' || strlen($email) > 254 || !filter_var($email, FILTER_VALIDATE_EMAIL) || !in_array($interest, $allowed, true)) {
    header('Location: ' . sprintf($back, 0)); exit;
}
$token = bin2hex(random_bytes(16));
$send = wl_locked(function (array $rows) use ($email, $interest, $token) {
    $hourAgo = gmdate('Y-m-d\TH:i:s\Z', time() - 3600);
    $recent = 0;
    foreach ($rows as $r) {
        if ($r[1] === $email) { return [false, null]; }                 // already on the list: no second mail
        if ($r[4] === 'pending' && $r[0] >= $hourAgo) { $recent++; }
    }
    if ($recent >= 60 || count($rows) >= 100000) { return [false, null]; } // protect against mail abuse
    $rows[] = [gmdate('Y-m-d\TH:i:s\Z'), $email, $interest, 'consent:yes', 'pending', $token, '', ''];
    return [true, $rows];
});
if ($send) {
    $link = WL_SITE . '/confirm.php?t=' . $token;
    wl_mail($email, 'Confirm your email to get your Gravit Verifier API key', <<<TXT
Hello,

thank you for your interest in the Gravit Verifier.

Please confirm your email address with one click; your free API key follows right after:

$link

If you did not sign up, simply ignore this message. Without confirmation we delete your address within 30 days.

Warm regards,
The Gravit Verifier team
Gravit Open Network Foundation, Zurich
https://gravitverifier.space
TXT);
}
header('Location: ' . sprintf($back, 1));
