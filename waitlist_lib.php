<?php
// Shared helpers for the Gravit Verifier waitlist. Data lives outside the web root.
// CSV columns: created, email, interest, consent, status (pending|confirmed), token, confirmed_at, position
// Sender address lives outside the web root and the repository (~/.gv-wl-from)
define('WL_FROM', trim((string)@file_get_contents(dirname(__DIR__) . '/.gv-wl-from')));
const WL_SITE = 'https://gravitverifier.space';

function wl_file(): string {
    $dir = dirname(__DIR__) . '/waitlist';
    if (!is_dir($dir)) { mkdir($dir, 0700, true); }
    return $dir . '/gravitverifier.csv';
}

/** Run $fn(array $rows): ?array under an exclusive lock; a returned array is written back. */
function wl_locked(callable $fn) {
    $fh = fopen(wl_file(), 'c+');
    if ($fh === false || !flock($fh, LOCK_EX)) { return null; }
    $rows = [];
    while (($r = fgetcsv($fh, 0, ',', '"', '')) !== false) { if ($r !== [null]) { $rows[] = array_pad($r, 8, ''); } }
    [$result, $new] = $fn($rows);
    if ($new !== null) {
        ftruncate($fh, 0); rewind($fh);
        foreach ($new as $r) { fputcsv($fh, $r, ',', '"', ''); }
        fflush($fh);
    }
    flock($fh, LOCK_UN); fclose($fh);
    chmod(wl_file(), 0600);
    return $result;
}

function wl_mail(string $to, string $subject, string $body): void {
    $headers = "From: Gravit Verifier <" . WL_FROM . ">\r\nReply-To: " . WL_FROM .
               "\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: 8bit";
    @mail($to, '=?UTF-8?B?' . base64_encode($subject) . '?=', $body, $headers, '-f' . WL_FROM);
}

/** Issue a free API key for a confirmed address, once. Returns [account_public_id, key] or null if the
 *  address already has an account. The key is only ever sent by email, never shown on a page. */
function wl_issue_key(string $email): ?array {
    require_once dirname(__DIR__) . '/verifier-service/lib.php';
    $email = strtolower(trim($email));
    $st = gv_db()->prepare('SELECT 1 FROM accounts WHERE email = ? LIMIT 1');
    $st->execute([$email]);
    if ($st->fetchColumn()) { return null; }
    $a = gv_create_account($email, 'free', 'waitlist');
    return [$a['public_id'], gv_create_key((int)$a['id'])];
}

function wl_key_mail(string $email, string $account, string $key): void {
    wl_mail($email, 'Your Gravit Verifier API key', <<<TXT
Hello,

here is your free API key for the hosted Gravit Verifier:

    $key

Account: $account
Plan: free, 1,000 calls per month.

Keep the key private: only its hash is stored, so we cannot show it again. If you lose it, reply to
this email and we will issue a new one.

Start here: https://gravitverifier.space/docs/
Every answer comes with a signed receipt you can check offline with the SDK.

The registry bundled with the service uses public test keys; bring your own registry for real use.

Questions or ideas? Simply reply. A person reads every message.

Alex Konviser
Gravit Open Network Foundation, Zurich
TXT);
}
